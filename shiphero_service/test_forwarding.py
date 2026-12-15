"""验证四字段应答、总数语义、真实 gRPC 状态与上游取消边界。"""

import asyncio
import json
from dataclasses import replace
from time import monotonic
from types import SimpleNamespace
from unittest.mock import patch

import grpc
import httpx
from django.test import SimpleTestCase, override_settings
from google.protobuf.json_format import MessageToDict

from proj_utils import shiphero_transport as transport
from proj_utils.shiphero_client import ShipHeroClient
from proj_utils.shiphero_context import ForwardContext, forward_context
from proj_utils.shiphero_errors import ShipHeroError
from proj_utils.shiphero_response import COUNT_PATHS, failure_response, parse_response
from proj_utils.shiphero_timeouts import TimeoutPolicy, timeout_policy
from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.serializers.serializer_order import GetOrderResponseSerializer
from shiphero_service.services.service_shiphero import ShipHeroRpcService


def raw(payload, status=200):
    return {
        "status_code": status,
        "headers": [],
        "body": payload if isinstance(payload, bytes) else json.dumps(payload).encode(),
        "body_decoded": True,
        "body_complete": True,
        "http_version": "HTTP/1.1",
        "reason_phrase": "",
    }


class TimeoutPolicyTests(SimpleTestCase):
    def test_finite_configuration_and_deadline_budget(self):
        policy = TimeoutPolicy()
        self.assertEqual(policy.budget(None), 59.75)
        self.assertEqual(policy.budget(100), 59.75)
        self.assertEqual(policy.budget(10), 9.75)
        self.assertEqual(policy.budget(0.1), 0)
        self.assertEqual(policy.budget(-1), 0)
        self.assertEqual(
            policy.http_timeout(2).as_dict(),
            dict.fromkeys(("connect", "read", "write", "pool"), 2),
        )
        for field in ("total", "connect", "read", "write", "pool", "response_reserve"):
            for value in (0, -1, float("inf"), float("nan")):
                with self.subTest(field=field, value=value), self.assertRaises(
                    ValueError
                ):
                    replace(policy, **{field: value})
        with self.assertRaises(ValueError):
            TimeoutPolicy(total=0.1)

    def test_settings_use_seconds(self):
        policy = timeout_policy(
            SimpleNamespace(
                SHIPHERO_RPC_TIMEOUT_SECONDS="30",
                SHIPHERO_HTTP_CONNECT_TIMEOUT_SECONDS="2",
                SHIPHERO_HTTP_READ_TIMEOUT_SECONDS="8",
                SHIPHERO_HTTP_WRITE_TIMEOUT_SECONDS="9",
                SHIPHERO_HTTP_POOL_TIMEOUT_SECONDS="1",
                SHIPHERO_RESPONSE_RESERVE_SECONDS="0.1",
            )
        )
        self.assertEqual(policy, TimeoutPolicy(30, 2, 8, 9, 1, 0.1))


class ResponseMappingTests(SimpleTestCase):
    def test_success_preserves_business_tree_and_request_ids(self):
        original = {
            "request_id": "upstream-1",
            "complexity": 0,
            "data": {"id": "O", "ready_to_ship": False},
        }
        result = parse_response(
            raw({"data": {"order": original}}), ForwardContext(operation="order")
        )
        self.assertEqual(set(result), {"code", "msg", "data"})
        self.assertEqual(result["data"]["order"], original)
        self.assertEqual(result["data"]["request_id"], "upstream-1")
        message = GetOrderResponseSerializer(instance=result).message
        self.assertEqual(
            set(message.DESCRIPTOR.fields_by_name), {"code", "msg", "data", "count"}
        )
        self.assertTrue(message.HasField("code"))
        self.assertFalse(message.HasField("count"))
        self.assertEqual(
            MessageToDict(message, preserving_proto_field_name=True)["code"], 0
        )

    def test_count_is_primary_collection_total_not_page_size(self):
        for operation in COUNT_PATHS:
            for count in (0, 123):
                with self.subTest(operation=operation, count=count):
                    result = parse_response(
                        raw(
                            {
                                "data": {
                                    operation: {
                                        "data": {"total_count": count, "edges": []}
                                    }
                                }
                            }
                        ),
                        ForwardContext(operation=operation),
                    )
                    self.assertEqual(result["count"], count)
        for operation, node, analyze in (
            ("orders", {"data": {"edges": [{"node": {"id": "O"}}]}}, False),
            ("orders", {"data": {"total_count": None}}, False),
            ("orders", {"data": {"total_count": 123}}, True),
            ("order", {"data": {"line_items": {"total_count": 99}}}, False),
            ("inventory_sync_status", {"data": {"total_count": 99}}, False),
        ):
            with self.subTest(operation=operation, analyze=analyze):
                result = parse_response(
                    raw({"data": {operation: node}}),
                    ForwardContext(operation=operation),
                    analyze=analyze,
                )
                self.assertNotIn("count", result)

    def test_partial_keeps_all_errors_data_and_original_codes(self):
        errors = [
            {"code": 7, "message": "scope", "request_id": "r1"},
            {"code": 5, "message": "missing", "request_id": "r2"},
        ]
        result = parse_response(
            raw({"errors": errors, "data": {"order": {"data": {"id": "O"}}}}),
            ForwardContext(operation="order"),
        )
        self.assertEqual(result["code"], 206)
        self.assertEqual(result["data"]["order"]["data"]["id"], "O")
        self.assertEqual(
            [e["upstream_code"] for e in result["data"]["meta"]["errors"]], [7, 5]
        )
        self.assertEqual(result["data"]["meta"]["upstream_request_ids"], ["r1", "r2"])

    def test_failure_and_encoding_fallback_preserve_raw_response(self):
        context = ForwardContext(operation="order")
        entity = raw(
            {
                "errors": [{"code": 5, "message": "missing", "request_id": "r"}],
                "data": {"order": None},
            }
        )
        context.raw_response = entity
        first = parse_response(entity, context)
        self.assertEqual(first["code"], 404)
        fallback = failure_response(context, phase="ENCODE")
        self.assertEqual(set(fallback), {"code", "msg", "data"})
        self.assertEqual(fallback["data"]["request_id"], "r")
        self.assertEqual(fallback["data"]["meta"]["raw_response"], entity)
        self.assertEqual(len(fallback["data"]["meta"]["errors"]), 2)


class SlowBody(httpx.AsyncByteStream):
    def __init__(self):
        self.started = asyncio.Event()
        self.closed = asyncio.Event()

    async def __aiter__(self):
        yield b'{"data":'
        self.started.set()
        await asyncio.Event().wait()

    async def aclose(self):
        self.closed.set()


@override_settings(SHIPHERO_ACCESS_TOKEN="test-token")
class AsyncForwardingTests(SimpleTestCase):
    async def test_total_budget_cancels_read_and_keeps_partial_entity(self):
        stream = SlowBody()
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(200, stream=stream)
            )
        ) as client:
            with patch.object(
                transport, "get_client", return_value=client
            ), override_settings(
                SHIPHERO_RPC_TIMEOUT_SECONDS=0.05,
                SHIPHERO_RESPONSE_RESERVE_SECONDS=0.005,
            ):
                result = await ShipHeroRpcService().GetOrder(
                    pb.GetOrderRequest(id="O"), None
                )
        self.assertEqual(result.code, 504)
        self.assertTrue(stream.closed.is_set())
        self.assertEqual(result.data.meta.raw_response.body, b'{"data":')
        self.assertFalse(result.data.meta.raw_response.body_complete)
        self.assertEqual(result.data.meta.attempt_count, 1)
        self.assertEqual(result.data.meta.errors[-1].kind, "RPC_TIMEOUT")

    async def test_explicit_cancellation_propagates_and_closes_stream(self):
        stream = SlowBody()
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(200, stream=stream)
            )
        ) as client:
            with patch.object(transport, "get_client", return_value=client):
                task = asyncio.create_task(
                    ShipHeroClient("token").execute("{ order }", {})
                )
                await asyncio.wait_for(stream.started.wait(), 1)
                task.cancel()
                with self.assertRaises(asyncio.CancelledError):
                    await task
        self.assertTrue(stream.closed.is_set())

    async def test_short_deadline_rejects_before_sending(self):
        context = SimpleNamespace(time_remaining=lambda: 0.1)
        with patch("proj_utils.shiphero_client.post_query") as send:
            result = await ShipHeroRpcService().GetOrder(
                pb.GetOrderRequest(id="O"), context
            )
        send.assert_not_called()
        self.assertEqual(result.code, 504)
        self.assertEqual(result.data.meta.attempt_count, 0)
        self.assertFalse(result.HasField("count"))

    async def test_remaining_deadline_limits_every_http_phase(self):
        seen = []

        def respond(request):
            seen.append(request.extensions["timeout"])
            return httpx.Response(
                200, stream=httpx.ByteStream(b'{"data":{"order":{"data":{"id":"O"}}}}')
            )

        async with httpx.AsyncClient(transport=httpx.MockTransport(respond)) as client:
            with patch.object(transport, "get_client", return_value=client):
                reply = await ShipHeroRpcService().GetOrder(
                    pb.GetOrderRequest(id="O"),
                    SimpleNamespace(time_remaining=lambda: 1),
                )
        self.assertEqual(reply.code, 0)
        self.assertTrue(all(0 < value <= 0.75 for value in seen[0].values()))

    async def test_transport_error_classes_and_mutation_uncertainty(self):
        for error, code, phase, outcome in (
            (httpx.PoolTimeout, 503, "ADMISSION", "NOT_SENT"),
            (httpx.ConnectTimeout, 504, "CONNECT", "NOT_SENT"),
            (httpx.ReadTimeout, 504, "READ", "UNKNOWN"),
            (httpx.WriteTimeout, 504, "WRITE", "UNKNOWN"),
            (httpx.ConnectError, 502, "CONNECT", "NOT_SENT"),
            (httpx.WriteError, 502, "WRITE", "UNKNOWN"),
            (httpx.ReadError, 502, "READ", "UNKNOWN"),
        ):
            with self.subTest(error=error.__name__):

                def reject(request, error=error):
                    raise error("offline")

                async with httpx.AsyncClient(
                    transport=httpx.MockTransport(reject)
                ) as client:
                    with patch.object(transport, "get_client", return_value=client):
                        result = await ShipHeroClient("token").execute(
                            "mutation { change }", {}
                        )
                self.assertEqual(result["code"], code)
                self.assertEqual(result["data"]["meta"]["failure_phase"], phase)
                self.assertEqual(result["data"]["meta"]["mutation_outcome"], outcome)
                self.assertNotIn("raw_response", result["data"]["meta"])

    async def test_expired_budget_and_missing_token_do_not_send(self):
        context = ForwardContext(deadline=monotonic() - 1)
        binding = forward_context.set(context)
        try:
            with patch.object(transport, "get_client") as client:
                with self.assertRaises(ShipHeroError):
                    await transport.post(
                        "https://example.invalid", "token", "{ order }", {}
                    )
                result = await ShipHeroClient("token").execute("{ order }", {})
                self.assertEqual(result["code"], 504)
                client.assert_not_called()
        finally:
            forward_context.reset(binding)
        reply = await ShipHeroClient("").execute("{ order }", {})
        self.assertEqual(reply["code"], 500)
        self.assertEqual(reply["data"]["meta"]["attempt_count"], 0)

    async def test_standalone_client_total_budget_closes_http(self):
        stream = SlowBody()
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(200, stream=stream)
            )
        ) as client:
            with patch.object(
                transport, "get_client", return_value=client
            ), override_settings(
                SHIPHERO_RPC_TIMEOUT_SECONDS=0.05,
                SHIPHERO_RESPONSE_RESERVE_SECONDS=0.005,
            ):
                result = await ShipHeroClient("token").execute(
                    "mutation { change }", {}
                )
        self.assertEqual(result["code"], 504)
        self.assertEqual(result["data"]["meta"]["mutation_outcome"], "UNKNOWN")
        self.assertTrue(stream.closed.is_set())

    async def test_parser_failure_keeps_entity_and_local_failure_has_no_entity(self):
        entity = raw({"data": {"order": {}}})
        with patch("proj_utils.shiphero_client.post_query", return_value=entity), patch(
            "proj_utils.shiphero_client.parse_response",
            side_effect=ValueError("unsupported"),
        ):
            result = await ShipHeroClient("token").execute("{ order }", {})
        self.assertEqual(result["code"], 502)
        self.assertEqual(result["data"]["meta"]["raw_response"], entity)
        with patch(
            "proj_utils.shiphero_client.post_query",
            side_effect=ValueError("private internal detail"),
        ):
            reply = await ShipHeroRpcService().GetOrder(
                pb.GetOrderRequest(id="O"), None
            )
        self.assertEqual(reply.code, 500)
        self.assertNotIn("private internal detail", reply.msg)
        self.assertFalse(reply.data.meta.HasField("raw_response"))

    async def test_proxy_error_preserves_typed_failure(self):
        with patch(
            "shiphero_service.services.service_shiphero.OrderProcess.get_order",
            side_effect=ShipHeroError(502, "invalid upstream structure"),
        ):
            reply = await ShipHeroRpcService().GetOrder(
                pb.GetOrderRequest(id="O"), None
            )
        self.assertEqual(reply.code, 502)
        self.assertEqual(
            reply.data.meta.errors[0].message, "invalid upstream structure"
        )

    async def test_indexed_validation_errors_are_structured(self):
        reply = await ShipHeroRpcService().AddOrderLineItems(
            pb.AddOrderLineItemsRequest(
                data={"order_id": "O", "line_items": [{"sku": "S"}]}
            ),
            None,
        )
        self.assertEqual(reply.code, 400)
        details = MessageToDict(reply.data.meta.errors[0].validation_errors)
        self.assertIn("0", details["data"]["line_items"])
        self.assertEqual(reply.data.meta.attempt_count, 0)

    async def test_grpc_ok_for_business_failure_and_cancel_stops_upstream(self):
        service = ShipHeroRpcService()

        async def handle(request, context):
            return await service.GetOrder(request, context)

        server = grpc.aio.server()
        server.add_generic_rpc_handlers(
            (
                grpc.method_handlers_generic_handler(
                    "probe",
                    {
                        "GetOrder": grpc.unary_unary_rpc_method_handler(
                            handle,
                            request_deserializer=pb.GetOrderRequest.FromString,
                            response_serializer=pb.GetOrderResponse.SerializeToString,
                        ),
                    },
                ),
            )
        )
        port = server.add_insecure_port("127.0.0.1:0")
        await server.start()
        try:
            async with grpc.aio.insecure_channel(f"127.0.0.1:{port}") as channel:
                invoke = channel.unary_unary(
                    "/probe/GetOrder",
                    request_serializer=pb.GetOrderRequest.SerializeToString,
                    response_deserializer=pb.GetOrderResponse.FromString,
                )
                failure = raw(
                    {
                        "errors": [
                            {"code": 5, "message": "missing", "request_id": "r"}
                        ],
                        "data": {"order": None},
                    }
                )
                with patch(
                    "proj_utils.shiphero_client.post_query", return_value=failure
                ):
                    call = invoke(pb.GetOrderRequest(id="O"), timeout=2)
                    result = await call
                    self.assertEqual(await call.code(), grpc.StatusCode.OK)
                    self.assertEqual((result.code, result.data.request_id), (404, "r"))
                stream = SlowBody()
                async with httpx.AsyncClient(
                    transport=httpx.MockTransport(
                        lambda request: httpx.Response(200, stream=stream)
                    )
                ) as client:
                    with patch.object(transport, "get_client", return_value=client):
                        call = invoke(pb.GetOrderRequest(id="O"), timeout=2)
                        await asyncio.wait_for(stream.started.wait(), 1)
                        call.cancel()
                        with self.assertRaises(asyncio.CancelledError):
                            await call
                        await asyncio.wait_for(stream.closed.wait(), 1)
        finally:
            await server.stop(0)
