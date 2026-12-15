"""验证四阶段日志关联、脱敏、取消及日志故障隔离。"""

import asyncio
import gzip
import json
import logging
from unittest.mock import patch

import httpx
from django.test import SimpleTestCase, override_settings

from proj_utils import shiphero_transport
from proj_utils.shiphero_context import ForwardContext, forward_context
from proj_utils.shiphero_logging import log_event
from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.services.service_shiphero import ShipHeroRpcService


@override_settings(SHIPHERO_ACCESS_TOKEN="secret-token", SHIPHERO_LOG_ENABLED=True)
class GatewayLoggingTests(SimpleTestCase):
    async def test_four_stages_compressed_body_and_response_unchanged(self) -> None:
        payload = {"data": {"account": {"request_id": "upstream", "complexity": 14}}}
        body = gzip.compress(json.dumps(payload).encode())
        async with httpx.AsyncClient(
            transport=httpx.MockTransport(
                lambda request: httpx.Response(
                    200,
                    headers={"content-encoding": "gzip", "set-cookie": "private"},
                    stream=httpx.ByteStream(body),
                )
            )
        ) as client:
            with (
                patch.object(shiphero_transport, "get_client", return_value=client),
                self.assertLogs("shiphero.gateway", level="INFO") as capture,
            ):
                response = await ShipHeroRpcService().GetAccount(
                    pb.GetAccountRequest(analyze=True), None
                )
        records = [json.loads(record.message) for record in capture.records]
        self.assertEqual(
            [r["event"] for r in records],
            [
                "rpc.request",
                "shiphero.request",
                "shiphero.response",
                "rpc.response",
            ],
        )
        self.assertEqual(len({r["trace_id"] for r in records}), 1)
        self.assertEqual(records[0]["details"]["payload"], {"analyze": True})
        self.assertEqual(records[2]["details"]["raw_response"]["body"], payload)
        self.assertNotIn("secret-token", "".join(capture.output))
        self.assertNotIn('"private"', "".join(capture.output))
        self.assertEqual(response.code, 0)
        self.assertEqual(response.data.meta.raw_response.body, body)
        self.assertIsNone(forward_context.get())

    async def test_validation_failure_is_logged(self) -> None:
        with self.assertLogs("shiphero.gateway", level="INFO") as capture:
            result = await ShipHeroRpcService().GetOrder(pb.GetOrderRequest(), None)
        records = [json.loads(r.message) for r in capture.records]
        self.assertEqual([r["event"] for r in records], ["rpc.request", "rpc.response"])
        self.assertEqual(result.code, 400)
        self.assertEqual(records[1]["details"]["payload"]["code"], 400)
        self.assertEqual(records[0]["trace_id"], records[1]["trace_id"])

    async def test_cancel_keeps_cancelled_error(self) -> None:
        with (
            patch(
                "proj_utils.shiphero_client.post_query",
                side_effect=asyncio.CancelledError,
            ),
            self.assertLogs("shiphero.gateway", level="INFO") as capture,
            self.assertRaises(asyncio.CancelledError),
        ):
            await ShipHeroRpcService().GetAccount(pb.GetAccountRequest(), None)
        self.assertEqual(
            json.loads(capture.records[-1].message)["details"]["outcome"], "cancelled"
        )
        self.assertIsNone(forward_context.get())

    def test_redaction_long_payload_and_unparseable_body(self) -> None:
        with self.assertLogs("shiphero.gateway", level="INFO") as capture:
            log_event(
                "probe",
                token="secret",
                nested={"password": "private", "email": "a@b.com"},
                text="Bearer secret-token",
                raw={
                    "status_code": 502,
                    "body": b"private",
                    "body_complete": False,
                    "headers": [],
                },
            )
        text = "".join(capture.output)
        self.assertNotIn("secret", text)
        self.assertNotIn("private", text)
        self.assertNotIn("a@b.com", text)
        content = "长" * 100000 + "END"
        with self.assertLogs("shiphero.gateway", level="INFO") as capture:
            log_event("probe", text=content, access_token="eyJabc.def.ghi")
        record = json.loads(capture.records[0].message)
        self.assertNotIn("truncated", record)
        self.assertEqual(record["details"]["text"], content)
        self.assertEqual(record["details"]["access_token"], "[REDACTED]")

    def test_decode_failure_unknown_types_and_hidden_header(self) -> None:
        with self.assertLogs("shiphero.gateway", level="INFO") as capture:
            log_event(
                "probe",
                number=1.25,
                unknown=object(),
                header={"name": "Authorization", "value": "private"},
                raw={
                    "status_code": 200,
                    "body": b"bad gzip",
                    "body_complete": True,
                    "headers": [{"name": "content-encoding", "value": "gzip"}],
                },
            )
        record = json.loads(capture.records[0].message)
        self.assertEqual(record["details"]["header"]["value"], "[REDACTED]")
        self.assertIn("无法解码", record["details"]["raw"]["body"])
        self.assertEqual(record["details"]["number"], 1.25)

    def test_disabled_and_broken_logging(self) -> None:
        with patch("proj_utils.shiphero_logging.logger") as logger:
            with override_settings(SHIPHERO_LOG_ENABLED=False):
                log_event("probe")
            logger.info.assert_not_called()
            logger.info.side_effect = RuntimeError("private")
            log_event("probe")
            logger.warning.assert_called_once()
            logger.warning.side_effect = RuntimeError("private")
            log_event("probe")

    async def test_concurrent_trace_ids(self) -> None:
        async def invoke() -> None:
            binding = forward_context.set(ForwardContext())
            try:
                log_event("start")
                await asyncio.sleep(0)
                log_event("end")
            finally:
                forward_context.reset(binding)

        with self.assertLogs("shiphero.gateway", level=logging.INFO) as capture:
            await asyncio.gather(invoke(), invoke())
        ids = [json.loads(r.message)["trace_id"] for r in capture.records]
        self.assertNotEqual(ids[0], ids[1])
        self.assertEqual(ids[:2], ids[2:])
