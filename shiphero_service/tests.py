# 启动本地 gRPC 服务，模拟 ShipHero 响应并验证订单查询。
import json
import re
from io import BytesIO
from pathlib import Path
from urllib.error import HTTPError
from unittest.mock import patch

from google.protobuf.json_format import MessageToDict
import grpc
from django_socio_grpc.services.app_handler_registry import RegistrySingleton
from django.test import SimpleTestCase, override_settings

from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.grpc.shiphero_service_pb2_grpc import ShipHeroRpcControllerStub
from shiphero_service_api.handlers import grpc_handlers


@override_settings(SHIPHERO_ACCESS_TOKEN="test-token")
class GetOrderTests(SimpleTestCase):
    def assert_payload(self, message, expected):
        """逐层比较上游选中字段，区分字段缺省与显式 0、false。"""
        for name, value in expected.items():
            field = message.DESCRIPTOR.fields_by_name[name]
            actual = getattr(message, name)
            if field.is_repeated:
                self.assertEqual(len(actual), len(value or []), name)
                for item, source in zip(actual, value or []):
                    if field.message_type:
                        self.assert_payload(item, source)
                    else:
                        self.assertEqual(item, source)
                continue
            self.assertEqual(message.HasField(name), value is not None, name)
            if value is None:
                continue
            if field.message_type and field.message_type.full_name == "google.protobuf.Value":
                self.assertEqual(MessageToDict(actual), value)
            elif field.message_type:
                self.assert_payload(actual, value)
            else:
                self.assertEqual(actual, value, name)

    async def call_rpc(self, payload, *, method="GetOrder", **params):
        server = grpc.aio.server()
        RegistrySingleton.clean_all()
        grpc_handlers(server)
        port = server.add_insecure_port("127.0.0.1:0")
        await server.start()
        try:
            async with grpc.aio.insecure_channel(f"127.0.0.1:{port}") as channel:
                with patch("proj_utils.shiphero_client.urlopen") as send:
                    self.send = send
                    if isinstance(payload, HTTPError):
                        send.side_effect = payload
                    else:
                        body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
                        send.return_value.read.return_value = body
                    stub = ShipHeroRpcControllerStub(channel)
                    request_type = getattr(pb, method + "Request")
                    result = await getattr(stub, method)(request_type(**params), timeout=5)
                    if result.code == 0 and isinstance(payload, dict):
                        self.assert_payload(result.data, payload["data"])
                    send.assert_called_once()
                    request = send.call_args.args[0]
                    self.assertEqual(request.get_header("Authorization"), "Bearer test-token")
                    self.body = json.loads(request.data)
                    # 每个接口只能发送自身文件中的完整查询。
                    filename = {
                        "GetOrder": "order.graphql", "ListOrders": "orders.graphql",
                        "GetAccount": "account.graphql", "ListAdHocCharges": "ad_hoc_charges.graphql",
                        "GetBill": "bill.graphql", "GetBillCharge": "bill_charge.graphql",
                        "ListBillCharges": "bill_charges.graphql",
                    }[method]
                    template = Path(__file__).parent / "queries" / filename
                    self.assertEqual(self.body["query"], template.read_text("utf-8-sig"))
                    if method == "GetOrder":
                        expected = {"analyze": False, **params}
                        self.assertEqual(self.body["variables"], expected)
                    return result
        finally:
            await server.stop(0)
            RegistrySingleton.clean_all()

    async def test_order(self):
        order = {
            "id": "abc", "total_price": "12.30", "shipping_address": {"city": "HK"},
            "line_items": {
                "edges": [{"node": {"sku": "A", "quantity": 2}}],
                "pageInfo": {"hasNextPage": True, "endCursor": "next"},
            },
        }
        result = await self.call_rpc({"data": {"order": {"data": order}}}, id="abc")
        self.assertEqual(result.code, 0)
        self.assert_payload(result.data.order.data, order)

    async def test_analyze(self):
        result = await self.call_rpc({"data": {"order": {"complexity": 17}}}, id="abc", analyze=True)
        self.assert_payload(result.data.order, {"complexity": 17})

    async def test_graphql_error(self):
        result = await self.call_rpc({"errors": [{"message": "failed"}]}, id="abc")
        self.assertEqual(result.code, 502)
        self.assertEqual(result.msg, "failed")

    async def test_missing_order(self):
        result = await self.call_rpc({"data": {"order": {"data": None}}}, id="abc")
        self.assertEqual(result.code, 404)

    async def test_invalid_id(self):
        with self.assertRaises(grpc.aio.AioRpcError) as error:
            await self.call_rpc({}, id=" ")
        self.assertEqual(error.exception.code(), grpc.StatusCode.INVALID_ARGUMENT)
        self.send.assert_not_called()

    async def test_invalid_json(self):
        result = await self.call_rpc(b"not json", id="abc")
        self.assertEqual(result.code, 502)
        self.assertFalse(result.HasField("data"))

    async def test_http_json_error(self):
        body = BytesIO(b'{"errors":[{"message":"denied","request_id":"r1"}]}')
        result = await self.call_rpc(HTTPError("", 403, "Forbidden", {}, body), id="abc")
        self.assertEqual((result.code, result.msg, result.request_id), (403, "denied", "r1"))

    async def test_http_non_json_error(self):
        result = await self.call_rpc(HTTPError("", 503, "", {}, BytesIO(b"offline")), id="abc")
        self.assertEqual((result.code, result.msg), (503, "ShipHero HTTP 503"))



    async def test_list_orders(self):
        node = {"id": "abc", "line_items": {
            "edges": [{"node": {"sku": "A", "quantity": 2}}],
            "pageInfo": {"hasNextPage": True, "endCursor": "item2"},
        }}
        data = {"edges": [{"node": node}], "total_count": 5,
                "pageInfo": {"hasNextPage": True, "endCursor": "page2"}}
        params = dict(ids=["abc", "def"], ready_to_ship=False,
                      fulfillment_status_not_in=["canceled"], updated_from="2026-01-01T00:00:00Z")
        result = await self.call_rpc({"data": {"orders": {"data": data}}}, method="ListOrders", **params)
        self.assertEqual(self.body["variables"], params)
        self.assertIn("orders(", self.body["query"])
        self.assertEqual(result.code, 0)
        self.assertEqual(result.data.orders.data.total_count, 5)

    async def test_list_empty(self):
        data = {"edges": [], "total_count": 0, "pageInfo": {"hasNextPage": False}}
        result = await self.call_rpc({"data": {"orders": {"data": data}}}, method="ListOrders")
        self.assertEqual(self.body["variables"], {})
        self.assertEqual(result.code, 0)
        self.assertTrue(result.HasField("data"))
        self.assertEqual(list(result.data.orders.data.edges), [])

    async def test_list_analyze(self):
        result = await self.call_rpc({"data": {"orders": {"complexity": 77}}},
                                     method="ListOrders", analyze=True)
        self.assert_payload(result.data.orders, {"complexity": 77})

    async def test_list_invalid(self):
        for params in ({"updated_from": "bad"},
                       {"created_from": "2026-04-01T00:00:00Z", "created_to": "2026-03-01T00:00:00Z"},
                       {"fulfillment_status_not_in": ["a"] * 101}):
            with self.subTest(params=params), self.assertRaises(grpc.aio.AioRpcError) as error:
                await self.call_rpc({}, method="ListOrders", **params)
            self.assertEqual(error.exception.code(), grpc.StatusCode.INVALID_ARGUMENT)
            self.send.assert_not_called()

    async def test_list_error(self):
        result = await self.call_rpc({"errors": [{"message": "failed"}]}, method="ListOrders")
        self.assertEqual(result.code, 502)
        self.assertFalse(result.HasField("data"))

    async def test_expanded_orders(self):
        """同一组多层明细必须同时通过单笔和列表两条真实 gRPC 链路。"""
        def connection(node, *, counted=True):
            return {
                "edges": [{"node": node, "cursor": "edge1"}],
                "pageInfo": {"hasNextPage": True, "endCursor": "next",
                             "hasPreviousPage": False, "startCursor": "start"},
                **({"total_count": 3} if counted else {}),
            }

        node = {
            "id": "ord", "legacy_id": 9007199254740993, "tags": ["vip", "test"],
            "currency": "USD", "billing_address": {"company": "样例", "state_code": "CA"},
            "holds": {"payment_hold": False}, "authorizations": [{"authorized_amount": "9.90"}],
            "line_items": connection({
                "quantity": 2, "custom_options": {"颜色": ["蓝"]},
                "shipped_line_item_lots": [{"lot_name": "batch"}],
                "serial_numbers": [{"serial_number": "sn"}],
                "product": {"warehouse_products": [{"locations": connection({"quantity": 5}, counted=False)}]},
            }),
            "shipments": [{"shipping_labels": [{"tracking_number": "trk"}],
                           "line_items": connection({"quantity": 2}, counted=False)}],
            "returns": [{"line_items": [{"quantity_received": 1}],
                         "exchanges": [{"exchange_order": {"id": "other"}}]}],
            "rma_labels": [{"tracking_number": "rma"}],
            "allocations": [{"line_items": [{"quantity_allocated": 2}]}],
            "order_history": [{"information": "created", "order": {"id": "ord"}}],
            "attachments": connection({"filename": "invoice.pdf"}),
            "wholesale_order": {"reference_fields": {"ref": "B"},
                                "wholesale_line_items": connection({
                                    "staged_inventory": [{"sku": "S"}]})},
        }
        for method, field in (("GetOrder", "order"), ("ListOrders", "orders")):
            with self.subTest(method=method):
                single = method == "GetOrder"
                params = {"id": "ord"} if single else {"shop_name": "ITO"}
                data = node if single else connection(node)
                response = await self.call_rpc({"data": {field: {"data": data}}},
                                               method=method, **params)
                self.assertEqual(response.code, 0)
                self.assertIn("fragment OrderFields on Order", self.body["query"])
                self.assert_payload(getattr(response.data, field).data, data)

    def test_official_request_fields(self):
        """RPC 和查询变量只能包含官方根查询的参数。"""
        expected = {
            "GetOrder": {"id", "analyze"},
            "ListOrders": set("""
                ids shop_name partner_order_id order_number warehouse_id allocated_warehouse_id
                fulfillment_status fulfillment_status_not_in sku email updated_from updated_to
                order_date_from order_date_to created_from created_to required_ship_date_from
                required_ship_date_to allocated_from allocated_to customer_account_id has_hold
                operator_hold address_hold payment_hold fraud_hold ready_to_ship profile tag
                has_backorder is_wholesale_order pause_shipping analyze
            """.split()),
        }
        for method, name in (("GetOrder", "order"), ("ListOrders", "orders")):
            request = getattr(pb, method + "Request")
            query = (Path(__file__).parent / "queries" / (name + ".graphql")).read_text("utf-8-sig")
            self.assertEqual(set(request.DESCRIPTOR.fields_by_name), expected[method])
            self.assertEqual(set(re.findall(r"\$(\w+):", query)), expected[method])
            self.assertEqual(set(re.findall(r": \$(\w+)", query)), expected[method])
            with self.assertRaises(ValueError):
                request(after="invalid")

    async def test_order_example_without_page_info(self):
        """按官方 Order 示例组织脱敏样本，明细有边游标但没有分页信息。"""
        order = {
            "id": "ord", "legacy_id": 123, "shipping_lines": {"price": None},
            "shipping_address": {"state_code": None}, "tags": [],
            "line_items": {"edges": [
                {"cursor": "a", "node": {"quantity": 1, "dangerous_goods_code": None}},
                {"cursor": "b", "node": {"quantity": 2, "dangerous_goods_code": {"name": "sample"}}},
            ]},
            "allocations": [{"line_items": [{"quantity_allocated": 1}]}],
            "shipments": [], "returns": [],
        }
        result = await self.call_rpc({"data": {"order": {"data": order}}}, id="ord")
        self.assertEqual(result.code, 0)
        self.assert_payload(result.data.order.data, order)

    async def test_list_optional_metadata(self):
        """列表筛选示例可只选 edges，也可单独查询 total_count。"""
        for metadata in ({}, {"total_count": 50}, {"total_count": None, "pageInfo": None}):
            data = {"edges": [{"node": {"id": "ord"}}], **metadata}
            result = await self.call_rpc({"data": {"orders": {"data": data}}},
                                         method="ListOrders", pause_shipping=False)
            self.assertEqual(result.code, 0)
            self.assert_payload(result.data.orders.data, data)
            self.assertEqual(self.body["variables"], {"pause_shipping": False})

    async def test_explicit_last_page(self):
        items = {"edges": [], "total_count": 0, "pageInfo": {"hasNextPage": False, "endCursor": None}}
        result = await self.call_rpc({"data": {"order": {"data": {"line_items": items}}}}, id="ord")
        self.assertEqual(result.code, 0)
        self.assert_payload(result.data.order.data.line_items, items)

    async def test_list_invalid_connection(self):
        for data in (
            {"total_count": 1}, {"edges": [{}]}, {"edges": {}},
            {"edges": [], "pageInfo": {"hasNextPage": "false"}},
        ):
            result = await self.call_rpc({"data": {"orders": {"data": data}}}, method="ListOrders")
            self.assertEqual(result.code, 502)
            self.assertFalse(result.HasField("data"))

    async def test_missing_id_not_sent(self):
        with self.assertRaises(grpc.aio.AioRpcError) as error:
            await self.call_rpc({})
        self.assertEqual(error.exception.code(), grpc.StatusCode.INVALID_ARGUMENT)
        self.send.assert_not_called()

    async def test_nullable_order(self):
        order = {"id": "A", "line_items": None, "tags": None, "shipments": None,
                 "shipping_address": None, "flagged": False}
        result = await self.call_rpc({"data": {"order": {"data": order, "request_id": "r"}}}, id="A")
        self.assert_payload(result.data.order, {"request_id": "r", "data": order})

    def test_nullable_serializers(self):
        from shiphero_service.serializers import serializer_order as module

        for name, cls in vars(module).items():
            if not name.endswith("Serializer"):
                continue
            with self.subTest(serializer=name):
                for key, field in cls._declared_fields.items():
                    self.assertTrue(field.allow_null, key)
                    self.assertFalse(field.required, key)
        for cls in (module.GetOrderRequestSerializer, module.ListOrdersRequestSerializer):
            serializer = cls(data=dict.fromkeys(cls._declared_fields))
            self.assertTrue(serializer.is_valid(), serializer.errors)

    def test_order_proto_bindings(self):
        """验证每个 RPC 的请求、响应均能构建对应的协议消息。"""
        from shiphero_service.serializers import serializer_order as module

        cases = (
            (module.GetOrderRequestSerializer, pb.GetOrderRequest, {"id": "A", "analyze": False}),
            (module.ListOrdersRequestSerializer, pb.ListOrdersRequest, {"ids": ["A"], "has_hold": False}),
            (module.GetOrderResponseSerializer, pb.GetOrderResponse,
             {"code": 0, "data": {"order": {"data": {"id": "A"}}}}),
            (module.ListOrdersResponseSerializer, pb.ListOrdersResponse,
             {"code": 0, "data": {"orders": {"data": {"edges": [{"node": {"id": "A"}}]}}}}),
        )
        for serializer, message_type, payload in cases:
            with self.subTest(message=message_type.__name__):
                self.assertIs(serializer.Meta.proto_class, message_type)
                message = serializer(instance=payload).message
                self.assertIsInstance(message, message_type)
                if "data" in payload:
                    self.assert_payload(message.data, payload["data"])
                else:
                    self.assertEqual(message, message_type(**payload))

    async def test_shiphero_data_round_trip(self):
        """两种查询均保留空值、布尔值、数字、空列表和分页键名。"""
        node = {"legacy_id": 100574235, "tags": [], "shipping_address": None,
                "tote_qa": False,
                "line_items": {"edges": [], "pageInfo": {"hasNextPage": False, "endCursor": None}}}
        for method, field, params in (("GetOrder", "order", {"id": "A"}),
                                      ("ListOrders", "orders", {"pause_shipping": False})):
            body = node if field == "order" else {"edges": [{"node": node}], "total_count": 1}
            data = {field: {"request_id": "r", "complexity": 2, "data": body}}
            result = await self.call_rpc({"data": data}, method=method, **params)
            value = result.data.order.data if field == "order" else result.data.orders.data.edges[0].node
            self.assertFalse(value.HasField("shipping_address"))
            self.assertTrue(value.HasField("tote_qa"))
            self.assertFalse(value.line_items.pageInfo.hasNextPage)
            self.assertEqual(value.legacy_id, 100574235)

    async def test_lossless_large_id(self):
        data = {"order": {"data": {"legacy_id": 9007199254740993}}}
        result = await self.call_rpc({"data": data}, id="A")
        self.assertEqual(result.data.order.data.legacy_id, 9007199254740993)

    def test_query_fragments_match_proto(self):
        """逐个比对单查与列查模板的片段，防止新增字段在序列化时被丢弃。"""
        for filename in (Path(__file__).parent / "queries").glob("*.graphql"):
            query = (Path(__file__).parent / "queries" / filename).read_text("utf-8-sig")
            fragments = re.findall(r"fragment (\w+)Fields on \w+ \{(.*?)\n\}", query, re.S)
            self.assertTrue(fragments)
            for name, body in fragments:
                with self.subTest(query=filename, fragment=name):
                    fields = getattr(pb, name + "Response").DESCRIPTOR.fields_by_name
                    self.assertEqual(set(fields), set(re.findall(r"^  (\w+)", body, re.M)))
                    for key, target in re.findall(r"^  (\w+).*?\.\.\.(\w+)Fields", body, re.M):
                        self.assertEqual(fields[key].message_type.name, target + "Response")

    async def test_account_and_billing_queries(self):
        def page(node):
            return {"edges": [{"node": node, "cursor": "c"}],
                    "pageInfo": {"hasNextPage": False, "endCursor": "c"}}

        charge = {"id": "C", "amount": "0.0000", "charged_for": {"record_id": "R"}}
        account = {"legacy_id": 9007199254740993, "is_3pl": False, "email": None,
                   "customers": page({"id": "U"}), "warehouses": [{"address": {"city": "LA"}}]}
        bill = {"totals": page({"quantity": 0}), "bill_exports": page({"file_type": "CSV"}),
                "billing_period": {"start": "2026-01-01T00:00:00Z"}, "out_of_date": False}
        for method, key, params, value in (
            ("GetAccount", "account", {"analyze": False}, account),
            ("ListAdHocCharges", "ad_hoc_charges", {"ids": ["A"], "first": 2}, page({"rate": "1.25"})),
            ("GetBill", "bill", {"id": "B"}, bill),
            ("GetBillCharge", "bill_charge", {"id": "C"}, charge),
            ("ListBillCharges", "bill_charges", {"bill_id": "B", "after": "c", "first": 1}, page(charge)),
        ):
            with self.subTest(method=method):
                payload = {"data": {key: {"request_id": "req", "complexity": 0, "data": value}}}
                result = await self.call_rpc(payload, method=method, **params)
                self.assertEqual(result.code, 0)
                self.assertEqual(self.body["variables"], params)
                if method.startswith("List"):
                    self.assertIn("data(sort: $sort", self.body["query"])
                result = await self.call_rpc({"data": {key: {"complexity": 4}}},
                                             method=method, **{**params, "analyze": True})
                self.assertEqual(result.code, 0)
                self.assertFalse(getattr(result.data, key).HasField("data"))

    async def test_billing_validation(self):
        for method, params in (
            ("GetBill", {}), ("GetBillCharge", {"id": " "}), ("ListBillCharges", {}),
            ("ListBillCharges", {"bill_id": "B", "first": 101}),
            ("ListAdHocCharges", {}), ("ListAdHocCharges", {"date_from": "2026-02-01"}),
            ("ListAdHocCharges", {"date_from": "2026-02-01", "date_to": "2026-01-01"}),
            ("ListAdHocCharges", {"bill_id": "B", "first": 1, "last": 2}),
        ):
            with self.subTest(method=method, params=params):
                with self.assertRaises(grpc.aio.AioRpcError) as error:
                    await self.call_rpc({}, method=method, **params)
                self.assertEqual(error.exception.code(), grpc.StatusCode.INVALID_ARGUMENT)
                self.send.assert_not_called()

    async def test_billing_errors(self):
        result = await self.call_rpc({"data": {"bill": {"data": None}}}, method="GetBill", id="B")
        self.assertEqual(result.code, 404)
        result = await self.call_rpc({"data": {"bill": {"data": {"totals": {}}}}}, method="GetBill", id="B")
        self.assertEqual(result.code, 502)
        result = await self.call_rpc({"errors": [{"message": "indexing", "request_id": "r"}]},
                                     method="ListBillCharges", bill_id="B")
        self.assertEqual((result.code, result.request_id), (502, "r"))
