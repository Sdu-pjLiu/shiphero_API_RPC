# 启动本地 gRPC 服务，模拟 ShipHero 响应并验证订单查询。
import json
import re
from pathlib import Path
from unittest.mock import patch

from google.protobuf.json_format import MessageToDict, ParseDict
import grpc
from google.protobuf.empty_pb2 import Empty
from django_socio_grpc.services.app_handler_registry import RegistrySingleton
from django.test import SimpleTestCase, override_settings

from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.grpc.shiphero_service_pb2_grpc import (
    ShipHeroRpcControllerStub, add_ShipHeroRpcControllerServicer_to_server,
)
from shiphero_service.services.service_shiphero import ShipHeroRpcService
from shiphero_rpc_python.handlers import grpc_handlers


@override_settings(SHIPHERO_ACCESS_TOKEN="test-token")
class GetOrderTests(SimpleTestCase):
    @classmethod
    def setUpClass(cls):
        """每个测试类注册一次协议，各调用仍使用独立的异步服务器。"""
        super().setUpClass()
        RegistrySingleton.clean_all()
        grpc_handlers(None)
        cls.addClassCleanup(RegistrySingleton.clean_all)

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
        add_ShipHeroRpcControllerServicer_to_server(ShipHeroRpcService.as_servicer(), server)
        port = server.add_insecure_port("127.0.0.1:0")
        await server.start()
        try:
            async with grpc.aio.insecure_channel(f"127.0.0.1:{port}") as channel:
                with patch("proj_utils.shiphero_client.post_query") as send:
                    self.send = send
                    if isinstance(payload, tuple):
                        status, body = payload
                    else:
                        body = payload if isinstance(payload, bytes) else json.dumps(payload).encode()
                        status = 200
                    send.return_value = {"status_code": status, "headers": [], "body": body, "body_decoded": True, "body_complete": True, "http_version": "HTTP/1.1", "reason_phrase": ""}
                    stub = ShipHeroRpcControllerStub(channel)
                    request_type = Empty if method == "GetUserQuota" else getattr(pb, method + "Request")
                    message = ParseDict(params, request_type()) if method in ("UpdateOrderLineItems", "ImportWholesaleOrderPackingLayout") else request_type(**params)
                    result = await getattr(stub, method)(message, timeout=5)
                    if send.call_count == 0:
                        self.assertEqual(result.code, 400)
                        return result
                    if result.code == 0 and isinstance(payload, dict):
                        self.assert_payload(result.data, payload["data"])
                    send.assert_called_once()
                    endpoint, token, query, variables = send.call_args.args
                    self.assertEqual(token, "test-token")
                    self.assertEqual(endpoint, "https://public-api.shiphero.com/graphql")
                    self.body = {"query": query, "variables": variables}
                    # 每个接口只能发送自身文件中的完整查询。
                    filename = {
                        "ListInventorySyncItemsStatus": "inventory_sync_items_status.graphql",
                        "GetInventorySyncStatus": "inventory_sync_status.graphql",
                        "ListInventorySyncStatuses": "inventory_sync_statuses.graphql",
                        "GetUser": "user.graphql",
                        "ListUsers": "users.graphql",
                        "ListWholesaleStagingLocationCandidates": "wholesale_staging_location_candidates.graphql",
                        "AddAssemblyComponents": "assembly_add_components.graphql",
                        "ClearAssemblyComponents": "assembly_clear_components.graphql",
                        "RemoveAssemblyComponents": "assembly_remove_components.graphql",
                        "UpdateAssemblyComponents": "assembly_update_components.graphql",
                        "CreateItemsCycleCount": "cycle_count_items_create.graphql",
                        "CreateLocationsCycleCount": "cycle_count_locations_create.graphql",
                        "CreateRecountCycleCount": "cycle_count_recount_create.graphql",
                        "AddInventory": "inventory_add.graphql",
                        "RemoveInventory": "inventory_remove.graphql",
                        "ReplaceInventory": "inventory_replace.graphql",
                        "SubtractInventory": "inventory_subtract.graphql",
                        "SyncInventory": "inventory_sync.graphql",
                        "AbortInventorySync": "inventory_sync_abort.graphql",
                        "TransferInventory": "inventory_transfer.graphql",
                        "DeleteItemLocations": "item_location_delete.graphql",
                        "BuildKit": "kit_build.graphql",
                        "ClearKit": "kit_clear.graphql",
                        "RemoveKitComponents": "kit_remove_components.graphql",
                        "CreateLocation": "location_create.graphql",
                        "DeleteLocation": "location_delete.graphql",
                        "UpdateLocation": "location_update.graphql",
                        "AssignLotToLocation": "lot_assign_to_location.graphql",
                        "UpdateUser": "user_update.graphql",
                        "CreateWarehouse": "warehouse_create.graphql",
                        "DeleteWarehouseProduct": "warehouse_product_delete.graphql",
                        "CreateWarehouseProfile": "warehouse_profile_create.graphql",
                        "AutoAllocateWholesaleOrderForPicking": "wholesale_order_auto_allocate_for_picking.graphql",
                        "FulfillWholesaleOrder": "wholesale_order_fulfill.graphql",
                        "ImportWholesaleOrderPackingLayout": "wholesale_order_import_packing_layout.graphql",
                        "MarkWholesaleOrderAsPacked": "wholesale_order_mark_as_packed.graphql",
                        "PrintWholesaleOrderLabels": "wholesale_order_print_labels.graphql",
                        "PrintWholesaleOrderManualPickingSheet": "wholesale_order_print_manual_picking_sheet.graphql",
                        "TransferWholesaleOrderPicksToStaging": "wholesale_order_transfer_picks_to_staging.graphql",
                        "UpdateWholesaleOrderPickingFlow": "wholesale_order_update_picking_flow.graphql",
                        "UpdateWholesaleOrderStagingLocation": "wholesale_order_update_staging_location.graphql",
                        "SetWholesaleOrderReadyToPick": "wholesale_set_as_ready_to_pick.graphql",
                        "AddWorkOrderFees": "work_order_add_fees.graphql",
                        "GetOrder": "order.graphql", "ListOrders": "orders.graphql",
                        "GetAccount": "account.graphql", "ListAdHocCharges": "ad_hoc_charges.graphql",
                        "GetBill": "bill.graphql", "GetBillCharge": "bill_charge.graphql",
                        "ListBillCharges": "bill_charges.graphql",
                        "GetBillingProfile": "billing_profile.graphql",
                        "ListBillingProfiles": "billing_profiles.graphql",
                        "ListBills": "bills.graphql",
                        "ListExpirationLots": "expiration_lots.graphql",
                        "GetInboundShipment": "inbound_shipment.graphql",
                        "ListInboundShipmentImages": "inbound_shipment_images.graphql",
                        "GetInboundShipmentLocationSummary": "inbound_shipment_location_summary.graphql",
                        "GetInboundShipmentSummary": "inbound_shipment_summary.graphql",
                        "ListInboundShipments": "inbound_shipments.graphql",
                        "ListInventoryChanges": "inventory_changes.graphql",
                        "GetInventorySnapshot": "inventory_snapshot.graphql",
                        "ListInventorySnapshots": "inventory_snapshots.graphql",
                        "ListItemLocations": "item_locations.graphql",
                        "GetLocation": "location.graphql",
                        "ListLocations": "locations.graphql",
                        "GetMe": "me.graphql",
                        "ListMergeableOrders": "mergeable_orders.graphql",
                        "ListOrderHistory": "order_history.graphql",
                        "GetProduct": "product.graphql",
                        "ListProductProfiles": "product_profiles.graphql",
                        "ListProductStores": "product_stores.graphql",
                        "ListProducts": "products.graphql",
                        "GetPurchaseOrder": "purchase_order.graphql",
                        "ListPurchaseOrders": "purchase_orders.graphql",
                        "GetReturn": "return.graphql",
                        "GetReturnExchange": "return_exchange.graphql",
                        "ListReturns": "returns.graphql",
                        "GetShipment": "shipment.graphql",
                        "ListShipments": "shipments.graphql",
                        "GetShippingPlan": "shipping_plan.graphql",
                        "GetUserQuota": "user_quota.graphql",
                        "ListVendors": "vendors.graphql",
                        "ListWarehouseProducts": "warehouse_products.graphql",
                        "ListWebhooks": "webhooks.graphql",
                        "ListWebhooksCallLogs": "webhooks_call_logs.graphql",
                        "GetWholesaleOrder": "wholesale_order.graphql",
                        "ListWholesaleOrders": "wholesale_orders.graphql",
                        "GetWorkOrder": "work_order.graphql",
                        "ListWorkOrders": "work_orders.graphql",
                        "CreateInboundShipment": "inbound_shipment_create.graphql",
                        "DeleteInboundShipment": "inbound_shipment_delete.graphql",
                        "UpdateInboundShipment": "inbound_shipment_update.graphql",
                        "AbortInventorySnapshot": "inventory_abort_snapshot.graphql",
                        "GenerateInventorySnapshot": "inventory_generate_snapshot.graphql",
                        "CreateLot": "lot_create.graphql",
                        "DeleteLot": "lot_delete.graphql",
                        "UpdateLot": "lot_update.graphql",
                        "UpdateLots": "lots_update.graphql",
                        "AddOrderAttachment": "order_add_attachment.graphql",
                        "AddOrderHistoryEntry": "order_add_history_entry.graphql",
                        "AddOrderLineItems": "order_add_line_items.graphql",
                        "AddOrderTags": "order_add_tags.graphql",
                        "BulkAddOrderTags": "order_bulk_add_tags.graphql",
                        "BulkRemoveOrderTags": "order_bulk_remove_tags.graphql",
                        "CancelOrder": "order_cancel.graphql",
                        "ChangeOrderWarehouse": "order_change_warehouse.graphql",
                        "ClearOrderTags": "order_clear_tags.graphql",
                        "CreateOrder": "order_create.graphql",
                        "CreateOrderFulfillmentStatus": "order_fulfillment_status_create.graphql",
                        "MergeOrders": "order_merge.graphql",
                        "RemoveOrderLineItems": "order_remove_line_items.graphql",
                        "SetOrderLineItemSku": "order_set_line_item_sku.graphql",
                        "UnmergeOrders": "order_unmerge.graphql",
                        "UpdateOrder": "order_update.graphql",
                        "UpdateOrderFulfillmentStatus": "order_update_fulfillment_status.graphql",
                        "UpdateOrderHolds": "order_update_holds.graphql",
                        "UpdateOrderLineItems": "order_update_line_items.graphql",
                        "UpdateOrderTags": "order_update_tags.graphql",
                        "AddProductToWarehouse": "product_add_to_warehouse.graphql",
                        "CreateProduct": "product_create.graphql",
                        "DeleteProduct": "product_delete.graphql",
                        "DeleteProductImage": "product_delete_image.graphql",
                        "UpdateProduct": "product_update.graphql",
                        "AddPurchaseOrderAttachment": "purchase_order_add_attachment.graphql",
                        "CancelPurchaseOrder": "purchase_order_cancel.graphql",
                        "ClosePurchaseOrder": "purchase_order_close.graphql",
                        "CreatePurchaseOrder": "purchase_order_create.graphql",
                        "SetPurchaseOrderFulfillmentStatus": "purchase_order_set_fulfillment_status.graphql",
                        "UpdatePurchaseOrder": "purchase_order_update.graphql",
                        "AddReturnAttachment": "return_add_attachment.graphql",
                        "CreateReturn": "return_create.graphql",
                        "CreateReturnExchange": "return_create_exchange.graphql",
                        "ReceiveReturnLineItem": "return_receive_line_item.graphql",
                        "UpdateReturnStatus": "return_update_status.graphql",
                        "CreateShipment": "shipment_create.graphql",
                        "CreateShipmentShippingLabel": "shipment_create_shipping_label.graphql",
                        "AddVendorProduct": "vendor_add_product.graphql",
                        "CreateVendor": "vendor_create.graphql",
                        "DeleteVendor": "vendor_delete.graphql",
                        "RemoveVendorProduct": "vendor_remove_product.graphql",
                        "UpdateWarehouseProduct": "warehouse_product_update.graphql",
                        "CreateWebhook": "webhook_create.graphql",
                        "DeleteWebhook": "webhook_delete.graphql",
                        "DisableWebhook": "webhook_disable.graphql",
                        "EnableWebhook": "webhook_enable.graphql",
                        "UpdateWebhookUrl": "webhook_update_url.graphql",
                        "CreateWholesaleOrder": "wholesale_order_create.graphql",
                        "EditWholesaleOrderOutboundSchedule": "wholesale_order_edit_outbound_schedule.graphql",
                        "GenerateWholesaleOrderBolDocument": "wholesale_order_generate_bol_document.graphql",
                        "GenerateWholesaleOrderLabels": "wholesale_order_generate_labels.graphql",
                        "PrintWholesaleOrderPackingList": "wholesale_order_print_packing_list.graphql",
                        "PrintWholesaleOrderPackingSlip": "wholesale_order_print_packing_slip.graphql",
                        "UpdateWholesaleOrder": "wholesale_order_update.graphql",
                        "AutoAssignWorkOrderPickLocations": "work_order_auto_assign_pick_locations.graphql",
                        "CompleteWorkOrder": "work_order_complete.graphql",
                        "CreateWorkOrder": "work_order_create.graphql",
                        "RemoveWorkOrderFees": "work_order_remove_fees.graphql",
                        "UpdateWorkOrderFees": "work_order_update_fees.graphql",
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
        self.assertEqual(result.code, 0)

    async def test_invalid_id(self):
        _failed_reply = await self.call_rpc({}, id=" ")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_invalid_json(self):
        result = await self.call_rpc(b"not json", id="abc")
        self.assertEqual(result.code, 502)
        self.assertFalse(result.data.HasField("order"))
        self.assertEqual(result.data.meta.raw_response.body, b"not json")

    async def test_http_json_error(self):
        body = b'{"errors":[{"message":"denied","request_id":"r1"}]}'
        result = await self.call_rpc((403, body), id="abc")
        self.assertEqual((result.code, result.msg, result.data.request_id), (403, "denied", "r1"))

    async def test_http_non_json_error(self):
        result = await self.call_rpc((503, b"offline"), id="abc")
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
        self.assertTrue(result.HasField("count"))
        self.assertEqual(result.count, 5)

    async def test_list_empty(self):
        data = {"edges": [], "total_count": 0, "pageInfo": {"hasNextPage": False}}
        result = await self.call_rpc({"data": {"orders": {"data": data}}}, method="ListOrders")
        self.assertEqual(self.body["variables"], {})
        self.assertEqual(result.code, 0)
        self.assertTrue(result.HasField("data"))
        self.assertEqual(list(result.data.orders.data.edges), [])
        self.assertTrue(result.HasField("count"))
        self.assertEqual(result.count, 0)

    async def test_list_analyze(self):
        result = await self.call_rpc({"data": {"orders": {"complexity": 77}}},
                                     method="ListOrders", analyze=True)
        self.assert_payload(result.data.orders, {"complexity": 77})
        self.assertFalse(result.HasField("count"))

    async def test_list_invalid(self):
        for params in ({"updated_from": "bad"},
                       {"created_from": "2026-04-01T00:00:00Z", "created_to": "2026-03-01T00:00:00Z"},
                       {"fulfillment_status_not_in": ["a"] * 101}):
            with self.subTest(params=params):
                _failed_reply = await self.call_rpc({}, method="ListOrders", **params)
                self.assertEqual(_failed_reply.code, 400)
                self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
                self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()

    async def test_list_error(self):
        result = await self.call_rpc({"errors": [{"message": "failed"}]}, method="ListOrders")
        self.assertEqual(result.code, 502)
        self.assertFalse(result.data.HasField("orders"))
        self.assertEqual(result.data.meta.errors[0].message, "failed")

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
        for data, expected_code in (
            ({"total_count": 1}, 0), ({"edges": [{}]}, 0), ({"edges": {}}, 500),
            ({"edges": [], "pageInfo": {"hasNextPage": "false"}}, 500),
        ):
            result = await self.call_rpc({"data": {"orders": {"data": data}}}, method="ListOrders")
            self.assertEqual(result.code, expected_code)
            self.assertEqual(result.data.meta.raw_response.body, json.dumps({"data": {"orders": {"data": data}}}).encode())

    async def test_missing_id_not_sent(self):
        _failed_reply = await self.call_rpc({})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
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

    async def test_warehouse_catalog_in_orders(self):
        """单查和列查都保留发货、退货仓库商品的深层字段。"""
        product = {"sku": "S", "legacy_id": 9007199254740993,
                   "dimensions": {"width": "1.25"}, "cases": [{"case_quantity": 2}],
                   "warehouse_products": [{"on_hand": 0, "active": False}]}
        warehouse = {"products": {"edges": [{"node": product, "cursor": "next"}],
                                  "pageInfo": {"hasNextPage": True}}}
        order = {"shipments": [{"warehouse": warehouse}],
                 "returns": [{"line_items": [{"warehouse": warehouse}]}]}
        await self.call_rpc({"data": {"order": {"data": order}}}, id="A")
        await self.call_rpc({"data": {"orders": {"data": {"edges": [{"node": order}]}}}},
                            method="ListOrders", warehouse_id="W")

    async def test_lossless_large_id(self):
        data = {"order": {"data": {"legacy_id": 9007199254740993}}}
        result = await self.call_rpc({"data": data}, id="A")
        self.assertEqual(result.data.order.data.legacy_id, 9007199254740993)

    def test_query_fragments_match_proto(self):
        """逐个比对单查与列查模板的片段，防止新增字段在序列化时被丢弃。"""
        for filename in (Path(__file__).parent / "queries").glob("*.graphql"):
            query = (Path(__file__).parent / "queries" / filename).read_text("utf-8-sig")
            fragments = re.findall(r"fragment (\w+)Fields on \w+ \{(.*?)\n\}", query, re.S)
            if not fragments:
                # 只有顶层标量的操作无需对象片段，直接核对根消息字段。
                from graphql import parse
                root = parse(query).definitions[0].selection_set.selections[0]
                expected_root = "node" if filename.stem in {"query_node", "mutation_node"} else filename.stem
                self.assertEqual(root.name.value, expected_root)
                rpc = next(m for m in pb.DESCRIPTOR.services_by_name["ShipHeroRpcController"].methods
                           if (m.name == ("GetNode" if filename.stem == "query_node" else "GetMutationNode") if expected_root == "node"
                               else expected_root in m.output_type.fields_by_name["data"].message_type.fields_by_name))
                result = rpc.output_type.fields_by_name["data"].message_type.fields_by_name[expected_root]
                self.assertEqual(set(result.message_type.fields_by_name),
                                 {item.name.value for item in root.selection_set.selections})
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
                   "customers": page({"id": "U", "warehouse_relationship": {"pause_shipping": False},
                                      "lot_tracking_settings": {"is_active": True}}),
                   "warehouses": [{"address": {"city": "LA"}, "products": page({
                       "sku": "A", "dimensions": {"weight": "1.2"}, "images": [{"src": "test"}]})}]}
        bill = {"totals": page({"quantity": 0}), "bill_exports": page({"file_type": "CSV"}),
                "billing_period": {"start": "2026-01-01T00:00:00Z"}, "out_of_date": False}
        for method, key, params, value in (
            ("GetAccount", "account", {"analyze": False, "warehouse_id": "W"}, account),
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
                _failed_reply = await self.call_rpc({}, method=method, **params)
                self.assertEqual(_failed_reply.code, 400)
                self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
                self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
                self.send.assert_not_called()

    async def test_billing_errors(self):
        result = await self.call_rpc({"data": {"bill": {"data": None}}}, method="GetBill", id="B")
        self.assertEqual(result.code, 0)
        result = await self.call_rpc({"data": {"bill": {"data": {"totals": {}}}}}, method="GetBill", id="B")
        self.assertEqual(result.code, 0)
        result = await self.call_rpc({"errors": [{"message": "indexing", "request_id": "r"}]},
                                     method="ListBillCharges", bill_id="B")
        self.assertEqual((result.code, result.data.request_id), (502, "r"))

    async def test_billing_profile(self):
        """按公开编号查询费率卡和当前费率首页，核对实际 RPC 应答。"""
        params = {"id": "QmlsbGluZ1Byb2ZpbGU6MTIzNA==", "analyze": False}
        value = {"id": "P", "legacy_id": 9007199254740993, "archived": False, "name": None,
                 "customers": [{"account_id": "C"}], "rate_counts": [{"active": 0, "total": 2}],
                 "rates": {"edges": [{"node": {"rate": "1.000", "active": False}, "cursor": "A"}],
                           "pageInfo": {"hasNextPage": True}}}
        payload = {"data": {"billing_profile": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetBillingProfile", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"billing_profile": {"complexity": 4}}},
                                     method="GetBillingProfile", **{**params, "analyze": True})
        self.assertFalse(result.data.billing_profile.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetBillingProfile")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_billing_profiles(self):
        """按客户、名称和归档状态查询费率卡首页，核对实际 RPC 应答。"""
        params = {"name": "Standard", "include_archived": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "archived": False,
                  "customers": [{"name": None}], "rate_counts": [{"total": 0}]}}]}
        payload = {"data": {"billing_profiles": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListBillingProfiles", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"billing_profiles": {"complexity": 4}}},
                                     method="ListBillingProfiles", **{**params, "analyze": True})
        self.assertFalse(result.data.billing_profiles.HasField("data"))

    async def test_bills(self):
        """按日期、客户、状态及过期标志查询账单首页，核对实际 RPC 应答。"""
        params = {"from_date": "2026-01-01T00:00:00Z", "out_of_date": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"amount": "0.00", "out_of_date": False,
                  "totals": {"edges": [{"node": {"quantity": 0}}]}, "bill_exports": {"edges": []}}}]}
        payload = {"data": {"bills": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListBills", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"bills": {"complexity": 4}}},
                                     method="ListBills", **{**params, "analyze": True})
        self.assertFalse(result.data.bills.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="ListBills", from_date="bad")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_expiration_lots(self):
        """按SKU或采购单公开编号查询有效期批次首页，核对实际 RPC 应答。"""
        params = {"sku": "BLUE-TEE-M", "analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {
                    "legacy_id": 9007199254740993, "is_active": False, "expires_at": None,
                    "locations": {"edges": [{"node": {"products": {"edges": [{"node": {"sku": "A"}}]}}}]},
                    "purchase_orders": {"edges": [{"node": {"vendor": {"partner_vendor_id": 0},
                        "line_items": {"edges": [{"node": {"quantity_received": 0}}]},
                        "tracking_numbers": {"edges": [{"node": {"tracking_number": "T"}}]}}}]}}}]}
        payload = {"data": {"expiration_lots": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListExpirationLots", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"expiration_lots": {"complexity": 4}}},
                                     method="ListExpirationLots", **{**params, "analyze": True})
        self.assertFalse(result.data.expiration_lots.HasField("data"))

    async def test_inbound_shipment(self):
        """按公开编号查询入库货件及关联采购单，核对实际 RPC 应答。"""
        params = {"id": "UmVjb3JkOjEyMzQ=", "analyze": False}
        value = {"legacy_id": 9007199254740993, "people_for_unload": 0, "notes": None,
                 "warehouse": {"active": False}, "purchase_orders": {"edges": [{"node": {"po_number": "PO"}}]}}
        payload = {"data": {"inbound_shipment": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetInboundShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inbound_shipment": {"complexity": 4}}},
                                     method="GetInboundShipment", **{**params, "analyze": True})
        self.assertFalse(result.data.inbound_shipment.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetInboundShipment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inbound_shipment_images(self):
        """按入库货件编号查询图片列表，核对实际 RPC 应答。"""
        params = {"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ="}
        value = [{"filename": "a", "file_size_bytes": 0, "description": None}, {"url": "https://example.com/b"}]
        payload = {"data": {"inbound_shipment_images": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListInboundShipmentImages", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inbound_shipment_images": {"complexity": 4}}},
                                     method="ListInboundShipmentImages", **{**params, "analyze": True})
        self.assertEqual(len(result.data.inbound_shipment_images.data), 0)
        _failed_reply = await self.call_rpc({}, method="ListInboundShipmentImages")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        for bad in ({}, [1]):
            invalid = {"data": {"inbound_shipment_images": {"data": bad}}}
            response = await self.call_rpc(invalid, method="ListInboundShipmentImages", **params)
            self.assertEqual(response.code, 500)

    async def test_inbound_shipment_location_summary(self):
        """按货件和归属筛选查询库位汇总，核对实际 RPC 应答。"""
        params = {"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ=", "owned_by_user": False}
        value = {"locations": [{"location": {"id": 0}, "items_at_location": [
            {"is_unexpected": False, "lot": None, "product_info": {"sku": "A"},
             "inbound_shipment_line_item": {"id": 9007199254740993, "quantity_received": 0}}]}]}
        payload = {"data": {"inbound_shipment_location_summary": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetInboundShipmentLocationSummary", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inbound_shipment_location_summary": {"complexity": 4}}},
                                     method="GetInboundShipmentLocationSummary", **{**params, "analyze": True})
        self.assertFalse(result.data.inbound_shipment_location_summary.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetInboundShipmentLocationSummary")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inbound_shipment_summary(self):
        """按货件、容器及收货条件查询入库汇总，核对实际 RPC 应答。"""
        params = {"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ=", "sort_by": ["EXPECTED_DOCK_ASC"], "include_rejected": False}
        value = {"stats": {"pallets_count": 0}, "in_lpns": [{"lpn": {"id": 1}, "content": [
            {"is_unexpected": False, "receiving_workers": [{"first_name": "A"}],
             "containers": [{"lpn": {"barcode": "T"}}], "lot": None}]}]}
        payload = {"data": {"inbound_shipment_summary": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetInboundShipmentSummary", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inbound_shipment_summary": {"complexity": 4}}},
                                     method="GetInboundShipmentSummary", **{**params, "analyze": True})
        self.assertFalse(result.data.inbound_shipment_summary.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetInboundShipmentSummary")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inbound_shipments(self):
        """按客户、仓库、状态和时间区间查询入库货件首页，核对实际 RPC 应答。"""
        params = {"statuses": ["pending"], "warehouse_ids": ["W"], "require_fai": False}
        value = {"total_count": 1, "edges": [{"node": {"number_carton": 0, "legacy_id": 9007199254740993}}]}
        payload = {"data": {"inbound_shipments": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListInboundShipments", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inbound_shipments": {"complexity": 4}}},
                                     method="ListInboundShipments", **{**params, "analyze": True})
        self.assertFalse(result.data.inbound_shipments.HasField("data"))

    async def test_inventory_changes(self):
        """按商品、仓库、库位和时间范围查询库存变更首页，核对实际 RPC 应答。"""
        params = {"sku": "1122334888"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"change_in_on_hand": -1, "previous_on_hand": 0,
                "cycle_counted": False, "lot_id": None, "location": {"zone": "A"}, "product": {"sku": "S"}}}]}
        payload = {"data": {"inventory_changes": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListInventoryChanges", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inventory_changes": {"complexity": 4}}},
                                     method="ListInventoryChanges", **{**params, "analyze": True})
        self.assertFalse(result.data.inventory_changes.HasField("data"))

    async def test_inventory_snapshot(self):
        """按快照编号查询库存快照，核对实际 RPC 应答。"""
        params = {"snapshot_id": "SW52ZW50b3J5U25hcHNob3Q6MTIzNA=="}
        value = {"snapshot_id": "S", "new_format": False, "snapshot_url": None}
        payload = {"data": {"inventory_snapshot": {"request_id": "req", "complexity": 0, "data": value, "snapshot": {"status": "done"}}}}
        response = await self.call_rpc(payload, method="GetInventorySnapshot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inventory_snapshot": {"complexity": 4}}},
                                     method="GetInventorySnapshot", **{**params, "analyze": True})
        self.assertFalse(result.data.inventory_snapshot.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetInventorySnapshot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_snapshots(self):
        """按仓库、客户和状态查询库存快照首页，核对实际 RPC 应答。"""
        params = {"status": "pending,processing"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"snapshot_id": "S", "post_url_pre_check": False}}]}
        payload = {"data": {"inventory_snapshots": {"request_id": "req", "complexity": 0, "data": value, "snapshots": {"edges": []}}}}
        response = await self.call_rpc(payload, method="ListInventorySnapshots", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inventory_snapshots": {"complexity": 4}}},
                                     method="ListInventorySnapshots", **{**params, "analyze": True})
        self.assertFalse(result.data.inventory_snapshots.HasField("data"))

    async def test_item_locations(self):
        """根据商品和库位筛选库存关联记录首页，核对实际 RPC 应答。"""
        params = {"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "sku": ["MY-SKU-001"], "pickable": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "quantity": 0,
                  "location": {"is_hospital": False}, "product": {"sku": "MY-SKU-001"}, "expiration_lot": None}}]}
        payload = {"data": {"item_locations": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListItemLocations", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"item_locations": {"complexity": 4}}},
                                     method="ListItemLocations", **{**params, "analyze": True})
        self.assertFalse(result.data.item_locations.HasField("data"))

    async def test_location(self):
        """按公开编号或名称查询库位，核对实际 RPC 应答。"""
        params = {"name": "A01-01-01"}
        value = {"pickable": False, "name": "A01-01-01", "expiration_lots": {"edges": [{"node": {"sku": "A"}}]}}
        payload = {"data": {"location": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetLocation", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"location": {"complexity": 4}}},
                                     method="GetLocation", **{**params, "analyze": True})
        self.assertFalse(result.data.location.HasField("data"))

    async def test_locations(self):
        """按库位编号、仓库、商品、名称、类型及可用状态查询库位首页，核对实际 RPC 应答。"""
        params = {"ids": ["TG9jYXRpb246MTIzNA=="], "sellable": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"pickable": False, "type": {"name": "A"}, "legacy_id": 9007199254740993}}]}
        payload = {"data": {"locations": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListLocations", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"locations": {"complexity": 4}}},
                                     method="ListLocations", **{**params, "analyze": True})
        self.assertFalse(result.data.locations.HasField("data"))

    async def test_me(self):
        """查询当前认证用户及其账户和权限范围，核对实际 RPC 应答。"""
        params = {"analyze": False}
        value = {"legacy_id": 9007199254740993, "is_admin": False, "scopes": ["read"],
                 "account": {"email": None}, "stores": [{"shop_name": "S"}], "allowed_warehouses": [{"id": "W"}]}
        payload = {"data": {"me": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetMe", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"me": {"complexity": 4}}},
                                     method="GetMe", **{**params, "analyze": True})
        self.assertFalse(result.data.me.HasField("data"))

    async def test_mergeable_orders(self):
        """查询可合并订单首页及其候选订单，核对实际 RPC 应答。"""
        params = {"analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"id": "A", "potential_merges": [{"id": "B", "legacy_id": 9007199254740993, "ready_to_ship": False}]}}]}
        payload = {"data": {"mergeable_orders": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListMergeableOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"mergeable_orders": {"complexity": 4}}},
                                     method="ListMergeableOrders", **{**params, "analyze": True})
        self.assertFalse(result.data.mergeable_orders.HasField("data"))

    async def test_order_history(self):
        """按订单、用户和日期查询订单历史首页，核对实际 RPC 应答。"""
        params = {"order_id": "T3JkZXI6OTkxMzAxMjE="}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "order": {"shipping_address": {"company": "A"}, "profile": None}}}]}
        payload = {"data": {"order_history": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListOrderHistory", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"order_history": {"complexity": 4}}},
                                     method="ListOrderHistory", **{**params, "analyze": True})
        self.assertFalse(result.data.order_history.HasField("data"))

    async def test_product(self):
        """按商品编号、商品编码或条码查询商品，核对实际 RPC 应答。"""
        params = {"id": "UHJvZHVjdEluZm86MjY5NTg0MTAw"}
        value = {"sku": "S", "legacy_id": 9007199254740993, "kit": False, "price": "1.00",
                 "warehouse_products": [{"on_hand": 0}], "images": [{"src": "A"}]}
        payload = {"data": {"product": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"product": {"complexity": 4}}},
                                     method="GetProduct", **{**params, "analyze": True})
        self.assertFalse(result.data.product.HasField("data"))

    async def test_product_profiles(self):
        """查询商品计费分类首页，核对实际 RPC 应答。"""
        params = {"analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "archived": False, "name": None}}]}
        payload = {"data": {"product_profiles": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListProductProfiles", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"product_profiles": {"complexity": 4}}},
                                     method="ListProductProfiles", **{**params, "analyze": True})
        self.assertFalse(result.data.product_profiles.HasField("data"))

    async def test_product_stores(self):
        """按商品编码查询已关联店铺首页，核对实际 RPC 应答。"""
        params = {"sku": "BLUE-TEE-M"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"id": "S", "channel": "C", "shop_name": "A",
                    "eligible_for_inventory_management": False, "manage_inventory": None}}]}
        payload = {"data": {"product_stores": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListProductStores", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"product_stores": {"complexity": 4}}},
                                     method="ListProductStores", **{**params, "analyze": True})
        self.assertFalse(result.data.product_stores.HasField("data"))
        _failed_reply = await self.call_rpc({}, method="ListProductStores")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_products(self):
        """按商品、时间、客户和标签查询商品首页，核对实际 RPC 应答。"""
        params = {"tag": ["fragile", "oversized"], "tag_not_in": ["discontinued"], "has_kits": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"id": "A", "tags": ["fragile"], "kit": False, "price": "0.00"}}]}
        payload = {"data": {"products": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListProducts", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"products": {"complexity": 4}}},
                                     method="ListProducts", **{**params, "analyze": True})
        self.assertFalse(result.data.products.HasField("data"))

    async def test_purchase_order(self):
        """按公开编号或采购单号查询采购详情，核对实际 RPC 应答。"""
        params = {"po_number": "PO-100045"}
        value = {"po_number": "PO-100045", "vendor": {"partner_vendor_id": 0}, "warehouse": {"active": False},
                 "line_items": {"edges": [{"node": {"quantity_received": 0, "legacy_id": 9007199254740993}}]}}
        payload = {"data": {"purchase_order": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetPurchaseOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"purchase_order": {"complexity": 4}}},
                                     method="GetPurchaseOrder", **{**params, "analyze": True})
        self.assertFalse(result.data.purchase_order.HasField("data"))

    async def test_purchase_orders(self):
        """按采购单号、商品、仓库及时间范围查询采购单首页，核对实际 RPC 应答。"""
        params = {"warehouse_id": "V2FyZWhvdXNlOjExNzkw"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"po_number": "PO", "warehouse": {"active": False}, "subtotal": "0.00"}}]}
        payload = {"data": {"purchase_orders": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListPurchaseOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"purchase_orders": {"complexity": 4}}},
                                     method="ListPurchaseOrders", **{**params, "analyze": True})
        self.assertFalse(result.data.purchase_orders.HasField("data"))

    async def test_return(self):
        """按退货编号查询退货详情，核对实际 RPC 应答。"""
        params = {"id": "UmVjb3JkOjEyMzQ=", "analyze": False}
        value = {"id": "R", "legacy_id": 9007199254740993, "total_items_received": 0,
                 "display_issue_refund": False, "order": {"order_number": "O"}, "attachments": []}
        payload = {"data": {"return": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetReturn", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"return": {"complexity": 4}}},
                                     method="GetReturn", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "return").HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetReturn")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_exchange(self):
        """按换货编号查询换货订单及原退货单，核对实际 RPC 应答。"""
        params = {"id": "UmVjb3JkOjEyMzQ=", "analyze": False}
        value = {"legacy_id": 9007199254740993, "exchange_order": {"ready_to_ship": False},
                 "original_return": {"id": "R"}, "exchange_items": [{"sku": "X", "quantity": 0}]}
        payload = {"data": {"return_exchange": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetReturnExchange", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"return_exchange": {"complexity": 4}}},
                                     method="GetReturnExchange", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "return_exchange").HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetReturnExchange")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_returns(self):
        """按订单、仓库、客户、运单号和时间范围查询退货首页，核对实际 RPC 应答。"""
        params = {"order_id": "T3JkZXI6MTIzNA=="}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"id": "R", "total_items_received": 0, "line_items": [{"quantity": 1}]}}]}
        payload = {"data": {"returns": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListReturns", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"returns": {"complexity": 4}}},
                                     method="ListReturns", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "returns").HasField("data"))

    async def test_shipment(self):
        """按货件公开编号查询发货详情，核对实际 RPC 应答。"""
        params = {"id": "U2hpcG1lbnQ6ODAxOTAwMTc="}
        value = {"id": "S", "delivered": False, "total_packages": 0, "order": {"legacy_id": 9007199254740993}}
        payload = {"data": {"shipment": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"shipment": {"complexity": 4}}},
                                     method="GetShipment", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "shipment").HasField("data"))

    async def test_shipments(self):
        """根据订单、时间、运单和作废状态查询发货首页，核对实际 RPC 应答。"""
        params = {"order_id": "141683690", "voided": False}
        value = {"total_count": 1, "edges": [{"node": {"delivered": False, "shipping_labels": []}}]}
        payload = {"data": {"shipments": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListShipments", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"shipments": {"complexity": 4}}},
                                     method="ListShipments", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "shipments").HasField("data"))
        _failed_reply = await self.call_rpc({}, method="ListShipments", date_from="2026-04-03T00:00:00Z",
                            date_to="2026-04-02T00:00:00Z")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_shipping_plan(self):
        """按编号查询运输计划及明细、包裹、托盘和运单，核对实际 RPC 应答。"""
        params = {"id": "UmVjb3JkOjEyMzQ=", "analyze": False}
        value = {"legacy_id": 9007199254740993, "packages": {"edges": [{"node": {
            "line_items": {"edges": [{"node": {"quantity": 0, "product": {"sku": "A"}}}]}}}]},
            "pallets": {"edges": [{"node": {"floor_loaded": False}}]}}
        payload = {"data": {"shipping_plan": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetShippingPlan", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"shipping_plan": {"complexity": 4}}},
                                     method="GetShippingPlan", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "shipping_plan").HasField("data"))

    async def test_user_quota(self):
        quota = {"is_expired": False, "credits_remaining": 0, "increment_rate": 100,
                 "expiration_date": None, "max_available": 2, "time_remaining": "0"}
        result = await self.call_rpc({"data": {"user_quota": quota}}, method="GetUserQuota")
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], {})
        self.assertTrue(result.data.user_quota.HasField("credits_remaining"))

    async def test_vendors(self):
        """查询供应商首页及地址，核对实际 RPC 应答。"""
        params = {"analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "partner_vendor_id": 0, "address": {"city": "LA"}}}]}
        payload = {"data": {"vendors": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListVendors", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"vendors": {"complexity": 4}}},
                                     method="ListVendors", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "vendors").HasField("data"))

    async def test_warehouse_products(self):
        """按仓库、商品、客户及变更时间查询仓库商品首页，核对实际 RPC 应答。"""
        params = {"warehouse_id": "V2FyZWhvdXNlOjgwNzU=", "active": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"available": 0, "warehouse": {"active": False}, "product": {"sku": "A"}}}]}
        payload = {"data": {"warehouse_products": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListWarehouseProducts", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"warehouse_products": {"complexity": 4}}},
                                     method="ListWarehouseProducts", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "warehouse_products").HasField("data"))

    async def test_webhooks(self):
        """按客户查询回调订阅首页，核对实际 RPC 应答。"""
        params = {"customer_account_id": "QWNjb3VudDoxMjM0"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"enabled": False, "shared_signature_secret": "fixture", "legacy_id": 9007199254740993}}]}
        payload = {"data": {"webhooks": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListWebhooks", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"webhooks": {"complexity": 4}}},
                                     method="ListWebhooks", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "webhooks").HasField("data"))

    async def test_webhooks_call_logs(self):
        """按订阅和UTC时间范围查询回调日志，核对实际 RPC 应答。"""
        params = {"webhook_id": "V2ViaG9vazox", "first": 10, "after": "c"}
        value = {"edges": [{"node": {"response": {"ok": False, "items": [0]}, "status_code": 200}}],
                 "page_info": {"has_next_page": False, "end_cursor": "D"}}
        payload = {"data": {"webhooks_call_logs": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListWebhooksCallLogs", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"webhooks_call_logs": {"complexity": 4}}},
                                     method="ListWebhooksCallLogs", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "webhooks_call_logs").HasField("data"))
        _failed_reply = await self.call_rpc({}, method="ListWebhooksCallLogs")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        for bad in ({"first": 101}, {"date_from": "2026-02-01T00:00:00Z", "date_to": "2026-02-09T00:00:00Z"}):
            _failed_reply = await self.call_rpc({}, method="ListWebhooksCallLogs", webhook_id="W", **bad)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()

        response = await self.call_rpc(payload, method="ListWebhooksCallLogs", webhook_id="W")
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], {"webhook_id": "W"})

    async def test_wholesale_order(self):
        """按批发单编号或订单编号查询批发单，核对实际 RPC 应答。"""
        params = {"order_id": "T3JkZXI6MTIzNA=="}
        value = {"reference_fields": {"flag": False}, "packing_layout": [{"boxes": 0}],
                 "order": {"legacy_id": 9007199254740993}, "wholesale_line_items": {"edges": []}}
        payload = {"data": {"wholesale_order": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetWholesaleOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"wholesale_order": {"complexity": 4}}},
                                     method="GetWholesaleOrder", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "wholesale_order").HasField("data"))

    async def test_wholesale_orders(self):
        """按客户、外部订单号和时间范围查询批发单首页，核对实际 RPC 应答。"""
        params = {"partner_order_id": "SHOPIFY-100045"}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"staging_location_id": 0, "gs1_labels_required": False, "order": {"id": "O"}}}]}
        payload = {"data": {"wholesale_orders": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListWholesaleOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"wholesale_orders": {"complexity": 4}}},
                                     method="ListWholesaleOrders", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "wholesale_orders").HasField("data"))

    async def test_work_order(self):
        """根据整数编号查询工单及其组装信息和费用，核对实际 RPC 应答。"""
        params = {"id": 1234}
        value = {"legacy_id": 9007199254740993, "has_special_project": False,
                 "assembly_sku": {"components": [{"picked_quantity": 0}]}, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="GetWorkOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"work_order": {"complexity": 4}}},
                                     method="GetWorkOrder", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "work_order").HasField("data"))
        _failed_reply = await self.call_rpc({}, method="GetWorkOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_orders(self):
        """根据工单编号、状态、类型、客户和时间范围查询工单首页，核对实际 RPC 应答。"""
        params = {"wo_type": ["ASSEMBLY"], "customer_account_id": 1234}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "c"},
                 "edges": [{"cursor": "c", "node": {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"unit_rate": "0.00"}]}}]}
        payload = {"data": {"work_orders": {"request_id": "req", "complexity": 0, "data": value}}}
        response = await self.call_rpc(payload, method="ListWorkOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"work_orders": {"complexity": 4}}},
                                     method="ListWorkOrders", **{**params, "analyze": True})
        self.assertFalse(getattr(result.data, "work_orders").HasField("data"))

    async def test_inbound_shipment_create(self):
        """创建入库货件并返回关联采购单，核对实际 RPC 应答。"""
        params = {"data": {"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "notes": "", "number_carton": 0}}
        value = {"id": "S", "warehouse": {"active": False}, "legacy_id": 9007199254740993}
        payload = {"data": {"inbound_shipment_create": {"request_id": "req", "complexity": 0, "inbound_shipment": value}}}
        response = await self.call_rpc(payload, method="CreateInboundShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateInboundShipment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        for bad in ({"warehouse_id": ""}, {"warehouse_id": "W", "null_fields": ["warehouse_id"]}):
            _failed_reply = await self.call_rpc({}, method="CreateInboundShipment", data=bad)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()
        await self.call_rpc(payload, method="CreateInboundShipment", data={
            "warehouse_id": "W", "null_fields": ["notes"], "empty_lists": ["purchase_order_ids"]})
        self.assertEqual(self.body["variables"], {"data": {
            "warehouse_id": "W", "notes": None, "purchase_order_ids": []}})

    async def test_inbound_shipment_delete(self):
        """删除待到达或已到达的入库货件，核对实际 RPC 应答。"""
        params = {"data": {"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ="}}
        value = {"id": "S", "legacy_id": 9007199254740993, "warehouse": {"active": False}}
        payload = {"data": {"inbound_shipment_delete": {"request_id": "req", "complexity": 0, "inbound_shipment": value}}}
        response = await self.call_rpc(payload, method="DeleteInboundShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteInboundShipment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inbound_shipment_update(self):
        """更新入库货件的仓库、采购单和运输信息，核对实际 RPC 应答。"""
        params = {"data": {"inbound_shipment_id": "S", "warehouse_id": "W", "purchase_orders_ids": ["P"], "carrier": ""}}
        value = {"id": "S", "legacy_id": 9007199254740993, "warehouse": {"active": False}}
        payload = {"data": {"inbound_shipment_update": {"request_id": "req", "complexity": 0, "inbound_shipment": value}}}
        response = await self.call_rpc(payload, method="UpdateInboundShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateInboundShipment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_abort_snapshot(self):
        """取消生成中的库存快照，核对实际 RPC 应答。"""
        params = {"data": {"snapshot_id": "SW52ZW50b3J5U25hcHNob3Q6MTIzNA==", "reason": "cancel"}}
        value = {"snapshot_id": "S", "status": "aborted", "new_format": False}
        payload = {"data": {"inventory_abort_snapshot": {"request_id": "req", "complexity": 0, "snapshot": value}}}
        response = await self.call_rpc(payload, method="AbortInventorySnapshot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AbortInventorySnapshot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_generate_snapshot(self):
        """提交库存快照生成任务，核对实际 RPC 应答。"""
        params = {"data": {"notification_email": "customer@example.com", "has_inventory": False}}
        value = {"snapshot_id": "S", "status": "pending", "new_format": False}
        payload = {"data": {"inventory_generate_snapshot": {"request_id": "req", "complexity": 0, "snapshot": value}}}
        response = await self.call_rpc(payload, method="GenerateInventorySnapshot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="GenerateInventorySnapshot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_lot_create(self):
        """按商品编码创建批次，核对实际 RPC 应答。"""
        params = {"data": {"name": "Lot Nr.4", "sku": "1122334455", "is_active": False}}
        value = {"legacy_id": 9007199254740993, "is_active": False, "locations": {"edges": []}}
        payload = {"data": {"lot_create": {"request_id": "req", "complexity": 0, "lot": value}}}
        response = await self.call_rpc(payload, method="CreateLot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateLot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_lot_delete(self):
        """按公开编号删除批次，核对实际 RPC 应答。"""
        params = {"data": {"lot_id": "TG90OjEyMzQ="}}
        value = {"legacy_id": 9007199254740993, "is_active": False, "locations": {"edges": []}}
        payload = {"data": {"lot_delete": {"request_id": "req", "complexity": 0, "lot": value}}}
        response = await self.call_rpc(payload, method="DeleteLot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteLot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_lot_update(self):
        """按公开编号更新批次，核对实际 RPC 应答。"""
        params = {"data": {"lot_id": "TG90OjEyMzQ=", "is_active": False}}
        value = {"legacy_id": 9007199254740993, "is_active": False, "locations": {"edges": []}}
        payload = {"data": {"lot_update": {"request_id": "req", "complexity": 0, "lot": value}}}
        response = await self.call_rpc(payload, method="UpdateLot", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateLot")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_lots_update(self):
        """批量更新批次启用状态，核对实际 RPC 应答。"""
        params = {"data": {"lots_ids": ["TG90OjEyMzQ="], "is_active": False}}
        value = False
        payload = {"data": {"lots_update": {"request_id": "req", "complexity": 0, "ok": value}}}
        response = await self.call_rpc(payload, method="UpdateLots", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateLots")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_add_attachment(self):
        """为订单增加附件，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "url": "https://example.com/resource"}}
        value = {"file_size": 0, "legacy_id": 9007199254740993}
        payload = {"data": {"order_add_attachment": {"request_id": "req", "complexity": 0, "attachment": value}}}
        response = await self.call_rpc(payload, method="AddOrderAttachment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddOrderAttachment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_add_history_entry(self):
        """追加订单历史备注，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "history_entry": {"message": "Example"}}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_add_history_entry": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="AddOrderHistoryEntry", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddOrderHistoryEntry")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_add_line_items(self):
        """向订单追加商品明细，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "line_items": [{"sku": "S", "partner_line_item_id": "L", "quantity": 2, "price": "1.00", "eligible_for_return": False}]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_add_line_items": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="AddOrderLineItems", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddOrderLineItems")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="AddOrderLineItems", data={"order_id": "O", "line_items": [{"sku": "X"}]})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_add_tags(self):
        """追加订单标签并保留原标签，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "tags": ["priority", "vip"]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_add_tags": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="AddOrderTags", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddOrderTags")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_bulk_add_tags(self):
        """批量为最多50个订单追加标签，核对实际 RPC 应答。"""
        params = {"data": {"orders_ids": ["A", "B"], "tags": ["priority"]}}
        value = [{"code": 0, "error": "fixture"}]
        payload = {"data": {"order_bulk_add_tags": {"request_id": "req", "complexity": 0, "errors": value}}}
        response = await self.call_rpc(payload, method="BulkAddOrderTags", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="BulkAddOrderTags")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="BulkAddOrderTags", data={"orders_ids": ["O"] * 51})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_bulk_remove_tags(self):
        """批量移除最多50个订单的指定标签，核对实际 RPC 应答。"""
        params = {"data": {"orders_ids": ["A", "B"], "tags": ["priority"]}}
        value = [{"code": 0, "error": "fixture"}]
        payload = {"data": {"order_bulk_remove_tags": {"request_id": "req", "complexity": 0, "errors": value}}}
        response = await self.call_rpc(payload, method="BulkRemoveOrderTags", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="BulkRemoveOrderTags")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_cancel(self):
        """按订单编号取消订单，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "cancel_on_platform": False, "force": False}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_cancel": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="CancelOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CancelOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_change_warehouse(self):
        """更换订单全部明细的仓库并清除待发货记录，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "warehouse_id": "W"}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_change_warehouse": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="ChangeOrderWarehouse", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ChangeOrderWarehouse")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_clear_tags(self):
        """清空指定订单的全部标签，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O"}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_clear_tags": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="ClearOrderTags", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ClearOrderTags")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_create(self):
        """创建订单及商品明细，核对实际 RPC 应答。"""
        params = {"data": {"order_number": "11223344", "shipping_address": {"country": "US", "zip": "73008"}, "line_items": [{"sku": "testSKU12345", "partner_line_item_id": "L1", "quantity": 2, "price": "75.00"}], "tote_qa": False}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_create": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="CreateOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="CreateOrder",
                            data={"shipping_address": {"country": "US"}, "empty_lists": ["line_items"]})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_fulfillment_status_create(self):
        """创建自定义履约状态，核对实际 RPC 应答。"""
        params = {"data": {"name": "Priority"}}
        value = "Priority"
        payload = {"data": {"order_fulfillment_status_create": {"request_id": "req", "complexity": 0, "name": value}}}
        response = await self.call_rpc(payload, method="CreateOrderFulfillmentStatus", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateOrderFulfillmentStatus")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_merge(self):
        """将一个或多个子订单合并到主订单，核对实际 RPC 应答。"""
        params = {"data": {"master_order_id": "M", "sub_order_ids": ["S"]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_merge": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="MergeOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="MergeOrders")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_remove_line_items(self):
        """按明细编号移除订单商品，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "line_item_ids": ["L"]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_remove_line_items": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="RemoveOrderLineItems", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveOrderLineItems")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_set_line_item_sku(self):
        """替换订单明细的商品编码，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "old_sku": "BLUE-TEE-M", "new_sku": "BLUE-TEE-L"}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_set_line_item_sku": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="SetOrderLineItemSku", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="SetOrderLineItemSku")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_unmerge(self):
        """解除订单合并关系，核对实际 RPC 应答。"""
        params = {"data": {"order_ids": ["S"]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_unmerge": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UnmergeOrders", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UnmergeOrders")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_update(self):
        """更新订单信息及地址，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "shipping_address": {"city": "LA"}, "packing_note": "", "allocation_priority": 0}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_update": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UpdateOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_update_fulfillment_status(self):
        """更新订单履约状态，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "fulfillment_status": "pending", "remove_inventory": False}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_update_fulfillment_status": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UpdateOrderFulfillmentStatus", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateOrderFulfillmentStatus")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="UpdateOrderFulfillmentStatus",
                            data={"order_id": "O", "fulfillment_status": "pending", "void_on_platform": True})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_update_holds(self):
        """设置或解除订单暂停标志，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "operator_hold": False}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_update_holds": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UpdateOrderHolds", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateOrderHolds")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_update_line_items(self):
        """按明细编号更新订单中的商品，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "line_items": [{"id": "L", "quantity": 2, "custom_options": {"gift": False}}]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_update_line_items": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UpdateOrderLineItems", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateOrderLineItems")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_order_update_tags(self):
        """替换订单全部标签，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "tags": ["vip"]}}
        value = {"id": "O", "legacy_id": 9007199254740993, "ready_to_ship": False}
        payload = {"data": {"order_update_tags": {"request_id": "req", "complexity": 0, "order": value}}}
        response = await self.call_rpc(payload, method="UpdateOrderTags", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateOrderTags")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_product_add_to_warehouse(self):
        """为已有商品关联仓库，核对实际 RPC 应答。"""
        params = {"data": {"sku": "S", "warehouse_id": "W", "on_hand": 0}}
        value = {"sku": "S", "active": False, "on_hand": 0, "product": {"legacy_id": 9007199254740993}}
        payload = {"data": {"product_add_to_warehouse": {"request_id": "req", "complexity": 0, "warehouse_product": value}}}
        response = await self.call_rpc(payload, method="AddProductToWarehouse", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddProductToWarehouse")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_product_create(self):
        """创建商品并关联仓库，核对实际 RPC 应答。"""
        params = {"data": {"name": "wood chair", "sku": "123woodchair", "warehouse_products": [{"warehouse_id": "W", "on_hand": 0}]}}
        value = {"legacy_id": 9007199254740993, "sku": "S", "warehouse_products": [{"on_hand": 0}]}
        payload = {"data": {"product_create": {"request_id": "req", "complexity": 0, "product": value}}}
        response = await self.call_rpc(payload, method="CreateProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_product_delete(self):
        """删除商品并从所有仓库移除，核对实际 RPC 应答。"""
        params = {"data": {"sku": "BLUE-TEE-M"}}
        payload = {"data": {"product_delete": {"request_id": "req", "complexity": 0}}}
        response = await self.call_rpc(payload, method="DeleteProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_product_delete_image(self):
        """按商品编码和图片路径删除单张图片，核对实际 RPC 应答。"""
        params = {"data": {"sku": "123woodchair", "src": "https://example.com/images/wood-chair-side.jpg"}}
        value = False
        payload = {"data": {"product_delete_image": {"request_id": "req", "complexity": 0, "removed": value}}}
        response = await self.call_rpc(payload, method="DeleteProductImage", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteProductImage")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_product_update(self):
        """按商品编码更新商品资料，核对实际 RPC 应答。"""
        params = {"data": {"sku": "1122334457", "dimensions": {"weight": "1.00"}}}
        value = {"legacy_id": 9007199254740993, "sku": "S", "warehouse_products": [{"on_hand": 0}]}
        payload = {"data": {"product_update": {"request_id": "req", "complexity": 0, "product": value}}}
        response = await self.call_rpc(payload, method="UpdateProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        for marker in ({}, {"empty_lists": ["manage_inventory_stores"]}):
            await self.call_rpc(payload, method="UpdateProduct", data={"sku": "A", "manage_inventory": False, **marker})
            expected = {"sku": "A", "manage_inventory": False}
            if marker:
                expected["manage_inventory_stores"] = []
            self.assertEqual(self.body["variables"], {"data": expected})

    async def test_purchase_order_add_attachment(self):
        """上传采购单附件，核对实际 RPC 应答。"""
        params = {"data": {"po_id": "P", "url": "https://example.com/resource"}}
        value = {"file_size": 0, "legacy_id": 9007199254740993}
        payload = {"data": {"purchase_order_add_attachment": {"request_id": "req", "complexity": 0, "attachment": value}}}
        response = await self.call_rpc(payload, method="AddPurchaseOrderAttachment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddPurchaseOrderAttachment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_purchase_order_cancel(self):
        """取消采购单，核对实际 RPC 应答。"""
        params = {"data": {"po_id": "P"}}
        value = {"legacy_id": 9007199254740993, "po_number": "PO", "warehouse": {"active": False}}
        payload = {"data": {"purchase_order_cancel": {"request_id": "req", "complexity": 0, "purchase_order": value}}}
        response = await self.call_rpc(payload, method="CancelPurchaseOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CancelPurchaseOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_purchase_order_close(self):
        """关闭采购单，核对实际 RPC 应答。"""
        params = {"data": {"po_id": "P"}}
        value = {"legacy_id": 9007199254740993, "po_number": "PO", "warehouse": {"active": False}}
        payload = {"data": {"purchase_order_close": {"request_id": "req", "complexity": 0, "purchase_order": value}}}
        response = await self.call_rpc(payload, method="ClosePurchaseOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ClosePurchaseOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_purchase_order_create(self):
        """创建采购单及采购明细，核对实际 RPC 应答。"""
        params = {"data": {"po_number": "PO", "subtotal": "5", "shipping_price": "0", "total_price": "5", "warehouse_id": "W", "line_items": [{"sku": "S", "quantity": 5, "expected_weight_in_lbs": "1", "price": "1"}]}}
        value = {"legacy_id": 9007199254740993, "po_number": "PO", "warehouse": {"active": False}}
        payload = {"data": {"purchase_order_create": {"request_id": "req", "complexity": 0, "purchase_order": value}}}
        response = await self.call_rpc(payload, method="CreatePurchaseOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreatePurchaseOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_purchase_order_set_fulfillment_status(self):
        """设置采购单履约状态，核对实际 RPC 应答。"""
        params = {"data": {"po_id": "P", "status": "pending"}}
        value = {"legacy_id": 9007199254740993, "po_number": "PO", "warehouse": {"active": False}}
        payload = {"data": {"purchase_order_set_fulfillment_status": {"request_id": "req", "complexity": 0, "purchase_order": value}}}
        response = await self.call_rpc(payload, method="SetPurchaseOrderFulfillmentStatus", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="SetPurchaseOrderFulfillmentStatus")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_purchase_order_update(self):
        """更新采购单和明细，核对实际 RPC 应答。"""
        params = {"data": {"po_id": "P", "clear_ship_date": False, "line_items": [{"sku": "S", "quantity_received": 0}]}}
        value = {"legacy_id": 9007199254740993, "po_number": "PO", "warehouse": {"active": False}}
        payload = {"data": {"purchase_order_update": {"request_id": "req", "complexity": 0, "purchase_order": value}}}
        response = await self.call_rpc(payload, method="UpdatePurchaseOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdatePurchaseOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_add_attachment(self):
        """为退货单或退货明细添加附件，核对实际 RPC 应答。"""
        params = {"data": {"return_id": "R", "url": "https://example.com/resource"}}
        value = {"id": "R", "legacy_id": 9007199254740993, "display_issue_refund": False}
        payload = {"data": {"return_add_attachment": {"request_id": "req", "complexity": 0, "return": value}}}
        response = await self.call_rpc(payload, method="AddReturnAttachment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddReturnAttachment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_create(self):
        """创建退货单及明细，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "warehouse_id": "W", "return_reason": "size", "label_type": "FREE", "label_cost": "0", "address": {"country": "US"}, "dimensions": {"weight": "1"}, "shipping_carrier": "ups", "shipping_method": "Ground", "line_items": [{"sku": "A", "quantity": 1, "return_reason": "size"}], "create_label": False, "email_customer_return_label": False}}
        value = {"id": "R", "legacy_id": 9007199254740993, "display_issue_refund": False}
        payload = {"data": {"return_create": {"request_id": "req", "complexity": 0, "return": value}}}
        response = await self.call_rpc(payload, method="CreateReturn", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateReturn")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_create_exchange(self):
        """为退货单创建换货订单，核对实际 RPC 应答。"""
        params = {"data": {"return_id": "R", "exchange_items": [{"return_item_id": "L", "exchange_product_sku": "X", "quantity": 1}]}}
        value = {"id": "E", "exchange_order": {"id": "O"}, "original_return": {"display_issue_refund": False}}
        payload = {"data": {"return_create_exchange": {"request_id": "req", "complexity": 0, "return_exchange": value}}}
        response = await self.call_rpc(payload, method="CreateReturnExchange", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateReturnExchange")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_receive_line_item(self):
        """接收指定退货明细并按参数回补库存，核对实际 RPC 应答。"""
        params = {"data": {"return_id": "R", "return_line_item_id": "L", "quantity_received": 2, "warehouse_id": "W", "restock_quantity": 0}}
        value = {"id": "R", "legacy_id": 9007199254740993, "display_issue_refund": False}
        payload = {"data": {"return_receive_line_item": {"request_id": "req", "complexity": 0, "return": value}}}
        response = await self.call_rpc(payload, method="ReceiveReturnLineItem", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ReceiveReturnLineItem")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="ReceiveReturnLineItem", data={**params["data"], "quantity_received": 0})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_return_update_status(self):
        """更新退货单状态，核对实际 RPC 应答。"""
        params = {"data": {"return_id": "R", "status": "pending"}}
        value = {"id": "R", "legacy_id": 9007199254740993, "display_issue_refund": False}
        payload = {"data": {"return_update_status": {"request_id": "req", "complexity": 0, "return": value}}}
        response = await self.call_rpc(payload, method="UpdateReturnStatus", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateReturnStatus")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_shipment_create(self):
        """创建货件及可选配送面单，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "warehouse_id": "W", "address": {"country": "US"}, "line_items": [{"line_item_id": "L", "quantity": 1}], "notify_customer_via_store": False, "notify_customer_via_shiphero": False}}
        value = {"id": "S", "legacy_id": 9007199254740993, "delivered": False}
        payload = {"data": {"shipment_create": {"request_id": "req", "complexity": 0, "shipment": value}}}
        response = await self.call_rpc(payload, method="CreateShipment", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateShipment")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        from shiphero_service.serializers.serializer_shipment import CreateLabelResourceInputSerializer
        for url in ("", "https://example.com/a%20b", '["https://example.com/a"]'):
            self.assertTrue(CreateLabelResourceInputSerializer(data={"image_location": url}).is_valid())
        for url in ("example.com", "https://user:pass@example.com/a", "https://example.com/a b"):
            self.assertFalse(CreateLabelResourceInputSerializer(data={"pdf_location": url}).is_valid())

    async def test_shipment_create_shipping_label(self):
        """为指定货件创建配送面单，核对实际 RPC 应答。"""
        params = {"data": {"carrier": "ups", "shipping_name": "UPS Ground", "shipping_method": "Ground", "cost": "0.00", "address": {"country": "US"}, "dimensions": {"weight": "1"}, "label": {"pdf_location": "https://example.com/a.pdf"}, "line_item_ids": ["L"], "shipment_id": "S"}}
        value = {"tracking_number": "T", "order": {"ready_to_ship": False}, "package_number": 1}
        payload = {"data": {"shipment_create_shipping_label": {"request_id": "req", "complexity": 0, "shipping_label": value}}}
        response = await self.call_rpc(payload, method="CreateShipmentShippingLabel", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateShipmentShippingLabel")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_vendor_add_product(self):
        """为供应商关联商品，核对实际 RPC 应答。"""
        params = {"data": {"vendor_id": "VmVuZG9yOjMxOTcxOA==", "sku": "45933041"}}
        payload = {"data": {"vendor_add_product": {"request_id": "req", "complexity": 0}}}
        response = await self.call_rpc(payload, method="AddVendorProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddVendorProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_vendor_create(self):
        """创建供应商，核对实际 RPC 应答。"""
        params = {"data": {"name": "Acme", "email": "customer@example.com", "partner_vendor_id": 0}}
        value = {"name": "Acme", "partner_vendor_id": 0, "address": {"country": "US"}}
        payload = {"data": {"vendor_create": {"request_id": "req", "complexity": 0, "vendor": value}}}
        response = await self.call_rpc(payload, method="CreateVendor", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateVendor")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_vendor_delete(self):
        """按编号删除供应商，核对实际 RPC 应答。"""
        params = {"data": {"vendor_id": "V"}}
        payload = {"data": {"vendor_delete": {"request_id": "req", "complexity": 0}}}
        response = await self.call_rpc(payload, method="DeleteVendor", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteVendor")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_vendor_remove_product(self):
        """解除供应商和商品关联，核对实际 RPC 应答。"""
        params = {"data": {"vendor_id": "V", "sku": "S"}}
        payload = {"data": {"vendor_remove_product": {"request_id": "req", "complexity": 0}}}
        response = await self.call_rpc(payload, method="RemoveVendorProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveVendorProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_warehouse_product_update(self):
        """更新单个仓库中的商品配置，核对实际 RPC 应答。"""
        params = {"data": {"sku": "S", "warehouse_id": "W", "price": "19.9900", "on_hand": 0, "active": False}}
        value = {"sku": "S", "active": False, "on_hand": 0, "product": {"legacy_id": 9007199254740993}}
        payload = {"data": {"warehouse_product_update": {"request_id": "req", "complexity": 0, "warehouse_product": value}}}
        response = await self.call_rpc(payload, method="UpdateWarehouseProduct", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWarehouseProduct")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_webhook_create(self):
        """注册回调订阅，核对实际 RPC 应答。"""
        params = {"data": {"name": "Order Shipped Webhook", "url": "https://example.com/resource", "enabled": False}}
        value = {"id": "W", "enabled": False, "shared_signature_secret": "fixture"}
        payload = {"data": {"webhook_create": {"request_id": "req", "complexity": 0, "webhook": value}}}
        response = await self.call_rpc(payload, method="CreateWebhook", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateWebhook")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_webhook_delete(self):
        """按名称删除回调订阅，核对实际 RPC 应答。"""
        params = {"data": {"name": "Order Shipped Webhook", "shop_name": "ExampleShop"}}
        payload = {"data": {"webhook_delete": {"request_id": "req", "complexity": 0}}}
        response = await self.call_rpc(payload, method="DeleteWebhook", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteWebhook")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_webhook_disable(self):
        """按编号停用回调订阅，核对实际 RPC 应答。"""
        params = {"data": {"webhook_id": "V2ViaG9vazoxMjM0"}}
        value = {"id": "W", "enabled": False, "shared_signature_secret": "fixture"}
        payload = {"data": {"webhook_disable": {"request_id": "req", "complexity": 0, "webhook": value}}}
        response = await self.call_rpc(payload, method="DisableWebhook", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DisableWebhook")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_webhook_enable(self):
        """按编号启用回调订阅，核对实际 RPC 应答。"""
        params = {"data": {"webhook_id": "V2ViaG9vazoxMjM0"}}
        value = {"enabled": True, "id": "W"}
        payload = {"data": {"webhook_enable": {"request_id": "req", "complexity": 0, "webhook": value}}}
        response = await self.call_rpc(payload, method="EnableWebhook", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="EnableWebhook")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_webhook_update_url(self):
        """更新订阅回调地址，核对实际 RPC 应答。"""
        params = {"data": {"webhook_id": "V2ViaG9vazoxMjM0", "new_url": "https://example.com/resource"}}
        value = {"id": "W", "enabled": False, "shared_signature_secret": "fixture"}
        payload = {"data": {"webhook_update_url": {"request_id": "req", "complexity": 0, "webhook": value}}}
        response = await self.call_rpc(payload, method="UpdateWebhookUrl", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWebhookUrl")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_create(self):
        """创建批发订单，核对实际 RPC 应答。"""
        params = {"data": {"order_number": "11223344", "shipping_address": {"country": "US", "zip": "73008"}, "line_items": [{"sku": "testSKU12345", "partner_line_item_id": "L1", "unit_of_measure": "EA", "quantity": 2, "price": "75.00"}], "tote_qa": False}}
        params["data"]["wholesale_shipping_details"] = {"cost": 1.2345678901234567}
        value = {"id": "W", "legacy_id": 9007199254740993, "order": {"ready_to_ship": False}}
        payload = {"data": {"wholesale_order_create": {"request_id": "req", "complexity": 0, "wholesale_order": value}}}
        response = await self.call_rpc(payload, method="CreateWholesaleOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateWholesaleOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_edit_outbound_schedule(self):
        """修改批发订单出库进度与提货日期，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "outbound_progress": "READY_TO_PICKUP", "pickup_date": "2026-07-09"}}
        value = False
        payload = {"data": {"wholesale_order_edit_outbound_schedule": {"request_id": "req", "complexity": 0, "ok": value}}}
        response = await self.call_rpc(payload, method="EditWholesaleOrderOutboundSchedule", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="EditWholesaleOrderOutboundSchedule")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        _failed_reply = await self.call_rpc({}, method="EditWholesaleOrderOutboundSchedule",
                            data={"order_id": "O", "outbound_progress": "NOT_STARTED"})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_generate_bol_document(self):
        """生成批发订单提单并返回PDF地址，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O"}}
        value = "https://example.com/labels/test.pdf"
        payload = {"data": {"wholesale_order_generate_bol_document": {"request_id": "req", "complexity": 0, "pdf_url": value}}}
        response = await self.call_rpc(payload, method="GenerateWholesaleOrderBolDocument", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="GenerateWholesaleOrderBolDocument")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_generate_labels(self):
        """异步生成批发订单配送及箱标签，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "T3JkZXI6Njg2MzAwMDEz", "generate_carton_labels": False}}
        value = {"id": "W", "legacy_id": 9007199254740993, "order": {"ready_to_ship": False}}
        payload = {"data": {"wholesale_order_generate_labels": {"request_id": "req", "complexity": 0, "wholesale_order": value}}}
        response = await self.call_rpc(payload, method="GenerateWholesaleOrderLabels", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="GenerateWholesaleOrderLabels")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_print_packing_list(self):
        """生成批发订单装箱清单，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "skip_printing": True}}
        value = "https://example.com/labels/test.pdf"
        payload = {"data": {"wholesale_order_print_packing_list": {"request_id": "req", "complexity": 0, "packing_list_url": value}}}
        response = await self.call_rpc(payload, method="PrintWholesaleOrderPackingList", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="PrintWholesaleOrderPackingList")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_print_packing_slip(self):
        """生成批发订单装箱单PDF，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O"}}
        value = "https://example.com/labels/test.pdf"
        payload = {"data": {"wholesale_order_print_packing_slip": {"request_id": "req", "complexity": 0, "pdf_url": value}}}
        response = await self.call_rpc(payload, method="PrintWholesaleOrderPackingSlip", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="PrintWholesaleOrderPackingSlip")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_update(self):
        """更新批发订单和明细计量单位，核对实际 RPC 应答。"""
        params = {"data": {"order_id": "O", "wholesale_line_items": [{"wholesale_line_item_id": "L", "unit_of_measure": "EA"}]}}
        params["data"]["wholesale_shipping_details"] = {"cost": 1.2345678901234567}
        value = {"id": "W", "legacy_id": 9007199254740993, "order": {"ready_to_ship": False}}
        payload = {"data": {"wholesale_order_update": {"request_id": "req", "complexity": 0, "wholesale_order": value}}}
        response = await self.call_rpc(payload, method="UpdateWholesaleOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWholesaleOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_auto_assign_pick_locations(self):
        """自动分配工单拣货库位，核对实际 RPC 应答。"""
        params = {"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ="}}
        value = {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order_auto_assign_pick_locations": {"request_id": "req", "complexity": 0, "work_order": value, "assigned_component_skus": ["A"], "unassigned_component_skus": ["B"]}}}
        response = await self.call_rpc(payload, method="AutoAssignWorkOrderPickLocations", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AutoAssignWorkOrderPickLocations")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_complete(self):
        """完成工单，核对实际 RPC 应答。"""
        params = {"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ=", "update_special_project": False}}
        value = {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order_complete": {"request_id": "req", "complexity": 0, "work_order": value}}}
        response = await self.call_rpc(payload, method="CompleteWorkOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CompleteWorkOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_create(self):
        """创建工单，核对实际 RPC 应答。"""
        params = {"data": {"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "requested_date": "2026-07-09T15:30:00Z", "type": "ASSEMBLY", "assembly_sku": {"sku": "BLUE-TEE-M", "quantity": 2}}}
        value = {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order_create": {"request_id": "req", "complexity": 0, "work_order": value}}}
        response = await self.call_rpc(payload, method="CreateWorkOrder", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateWorkOrder")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_remove_fees(self):
        """移除工单费用，核对实际 RPC 应答。"""
        params = {"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ=", "fees": ["UmVjb3JkOjEyMzQ="]}}
        value = {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order_remove_fees": {"request_id": "req", "complexity": 0, "work_order": value}}}
        response = await self.call_rpc(payload, method="RemoveWorkOrderFees", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveWorkOrderFees")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_update_fees(self):
        """更新工单费用，核对实际 RPC 应答。"""
        params = {"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ1", "fees": [{"id": "V29ya09yZGVyRmVlOjEyMw==", "unit_rate": "25.00"}]}}
        value = {"legacy_id": 9007199254740993, "has_special_project": False, "fees": [{"quantity": "1.50"}]}
        payload = {"data": {"work_order_update_fees": {"request_id": "req", "complexity": 0, "work_order": value}}}
        response = await self.call_rpc(payload, method="UpdateWorkOrderFees", **params)
        self.assertEqual(response.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWorkOrderFees")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_sync_items_status(self):
        """同步明细保留零数量、空错误、游标和缺省元数据。"""
        params = {"id": "SYNC", "status": "pending,!error_not_found", "analyze": False}
        node = {"id": "ROW", "row": 0, "sku": "SKU", "quantity": 0, "action": "add", "reason": None, "location": "A", "status": "pending", "error": "", "created_at": None, "updated_at": None}
        payload = {"data": {"inventory_sync_items_status": {"request_id": "req", "complexity": 0, "data": {"pageInfo": {"hasNextPage": False, "endCursor": "end"}, "edges": [{"node": node, "cursor": "row"}]}}}}
        result = await self.call_rpc(payload, method="ListInventorySyncItemsStatus", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inventory_sync_items_status": {"request_id": "req", "complexity": 0}}}, method="ListInventorySyncItemsStatus", id="SYNC", analyze=True)
        self.assertFalse(result.data.inventory_sync_items_status.HasField("data"))
        result = await self.call_rpc({"errors": [{"message": "unavailable", "request_id": "err"}]}, method="ListInventorySyncItemsStatus", id="SYNC")
        self.assertEqual(result.data.request_id, "err")
        _failed_reply = await self.call_rpc({}, method="ListInventorySyncItemsStatus")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_sync_status(self):
        """任务状态允许省略编号，保留零计数及空错误。"""
        value = {"id": "SYNC", "total_count": 0, "success_count": 0, "error_count": 0, "finished_count": 0, "error": "", "status": "success"}
        result = await self.call_rpc({"data": {"inventory_sync_status": {"request_id": "req", "complexity": 0, "data": value}}}, method="GetInventorySyncStatus", analyze=False)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], {"analyze": False})
        result = await self.call_rpc({"data": {"inventory_sync_status": {"data": None}}}, method="GetInventorySyncStatus", id="missing")
        self.assertEqual(result.code, 0)
        result = await self.call_rpc({"data": {"inventory_sync_status": {"complexity": 0}}}, method="GetInventorySyncStatus", analyze=True)
        self.assertEqual(result.code, 0)

    async def test_inventory_sync_statuses(self):
        """任务列表保留分页、空列表与零计数。"""
        params = {"warehouse_id": "W", "customer_account_id": "C", "status": "!error_all", "analyze": False}
        payload = {"data": {"inventory_sync_statuses": {"request_id": "req", "complexity": 0, "data": {"pageInfo": {"hasNextPage": True, "endCursor": "next"}, "edges": [{"node": {"id": "SYNC", "finished_count": 0, "error": None}, "cursor": "cur"}]}}}}
        result = await self.call_rpc(payload, method="ListInventorySyncStatuses", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"inventory_sync_statuses": {"data": {"edges": []}}}}, method="ListInventorySyncStatuses")
        self.assertEqual(result.code, 0)
        result = await self.call_rpc({"data": {"inventory_sync_statuses": {"complexity": 0}}}, method="ListInventorySyncStatuses", analyze=True)
        self.assertEqual(result.code, 0)

    async def test_user(self):
        """按邮箱查用户并保留深层数组、大整数和 false，拒绝旧账户 PIN。"""
        params = {"email": "user@example.com", "customer_account_id": "C", "analyze": False}
        value = {"id": "U", "legacy_id": 9007199254740993, "is_active": False, "is_admin": False, "account": {"warehouses": [{"products": {"edges": [{"node": {"id": "P", "legacy_id": 9007199254740994}, "cursor": "cur"}]}}]}, "stores": []}
        result = await self.call_rpc({"data": {"user": {"request_id": "req", "complexity": 0, "data": value}}}, method="GetUser", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        for pin in ("", "1234"):
            _failed_reply = await self.call_rpc({}, method="GetUser", account_pin=pin)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()
        result = await self.call_rpc({"data": {"user": {"complexity": 0}}}, method="GetUser", analyze=True)
        self.assertEqual(result.code, 0)

    async def test_users(self):
        """用户列表保留 false 筛选、分页游标及嵌套仓库数组。"""
        params = {"customer_account_id": "C", "search": "user", "default_warehouse_id": "W", "is_active": False, "is_developer": False, "analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "last"}, "edges": [{"node": {"id": "U", "legacy_id": 9007199254740993, "allowed_warehouses": [{"id": "W", "products": {"edges": []}}], "is_active": False}, "cursor": "cur"}]}
        result = await self.call_rpc({"data": {"users": {"request_id": "req", "complexity": 0, "data": value}}}, method="ListUsers", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        result = await self.call_rpc({"data": {"users": {"data": {"edges": []}}}}, method="ListUsers")
        self.assertEqual(result.code, 0)
        result = await self.call_rpc({"data": {"users": {"complexity": 0}}}, method="ListUsers", analyze=True)
        self.assertEqual(result.code, 0)

    async def test_wholesale_staging_location_candidates(self):
        """候选库位完整保留嵌套商品、批次及大整数。"""
        params = {"warehouse_id": "W", "search": "stage", "analyze": False}
        value = {"pageInfo": {"hasNextPage": False, "endCursor": "last"}, "edges": [{"node": {"id": "L", "legacy_id": 9007199254740993, "staging": False, "products": {"edges": [{"node": {"sku": "S"}, "cursor": "P"}]}, "expiration_lots": {"edges": []}}, "cursor": "cur"}]}
        result = await self.call_rpc({"data": {"wholesale_staging_location_candidates": {"request_id": "req", "complexity": 0, "data": value}}}, method="ListWholesaleStagingLocationCandidates", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ListWholesaleStagingLocationCandidates")
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()
        result = await self.call_rpc({"data": {"wholesale_staging_location_candidates": {"complexity": 0}}}, method="ListWholesaleStagingLocationCandidates", warehouse_id="W", analyze=True)
        self.assertEqual(result.code, 0)

    async def test_assembly_add_components(self):
        """组件数组强类型转发，保留零数量和商品关联，校验每层必填项。"""
        params = {"data": {"assembly_sku": "ASSEMBLY", "components": [{"sku": "PART", "quantity": 0}], "customer_account_id": "C"}}
        value = {"id": "P", "legacy_id": 9007199254740993, "is_assembly": False, "warehouse_products": [{"locations": {"edges": [{"node": {"quantity": 0}, "cursor": "L"}]}}]}
        result = await self.call_rpc({"data": {"assembly_add_components": {"request_id": "req", "complexity": 0, "product": value}}}, method="AddAssemblyComponents", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        for data in ({}, {"assembly_sku": "A", "components": [{"sku": "S"}]}, {"assembly_sku": "A", "null_fields": ["components"]}):
            _failed_reply = await self.call_rpc({}, method="AddAssemblyComponents", data=data)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()

    async def test_assembly_clear_components(self):
        """清空组装商品组件，保留嵌套数据和有效默认值，校验必填参数。"""
        params = {"data": {'assembly_sku': 'ASSEMBLY', 'customer_account_id': 'C'}}
        payload = {"data": {"assembly_clear_components": {"request_id": "req", "complexity": 0, "product": {"id": "P", "legacy_id": 9007199254740993, "is_assembly": False, "dimensions": {"weight": "1.250"}, "assembly_components": [{"sku": "PART", "quantity": 0}]}}}}
        result = await self.call_rpc(payload, method="ClearAssemblyComponents", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ClearAssemblyComponents", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_assembly_remove_components(self):
        """移除指定组装组件，保留嵌套数据和有效默认值，校验必填参数。"""
        params = {"data": {'assembly_sku': 'ASSEMBLY', 'components': [{'sku': 'PART'}]}}
        payload = {"data": {"assembly_remove_components": {"request_id": "req", "complexity": 0, "product": {"id": "P", "legacy_id": 9007199254740993, "is_assembly": False, "dimensions": {"weight": "1.250"}, "assembly_components": [{"sku": "PART", "quantity": 0}]}}}}
        result = await self.call_rpc(payload, method="RemoveAssemblyComponents", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveAssemblyComponents", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_assembly_update_components(self):
        """更新组装组件数量，保留嵌套数据和有效默认值，校验必填参数。"""
        params = {"data": {'assembly_sku': 'ASSEMBLY', 'components': [{'sku': 'PART', 'quantity': 0}]}}
        payload = {"data": {"assembly_update_components": {"request_id": "req", "complexity": 0, "product": {"id": "P", "legacy_id": 9007199254740993, "is_assembly": False, "dimensions": {"weight": "1.250"}, "assembly_components": [{"sku": "PART", "quantity": 0}]}}}}
        result = await self.call_rpc(payload, method="UpdateAssemblyComponents", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateAssemblyComponents", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_cycle_count_items_create(self):
        """盘点强类型嵌套数组，零进度及筛选互斥校验。"""
        params = {"data": {"name": "SKU count", "warehouse_id": "W", "item_filters": [{"sku": "S", "location": "A"}], "exclusion_filters": {"last_n_days": 0}, "empty_lists": ["tags"]}}
        value = {"id": "CC", "legacy_id": 9007199254740993, "count_type": "PRODUCTS", "queue_status": "QUEUED", "progress": 0, "locations": {"total": 0, "counted": 0}, "skus": {"total": 0, "counted": 0}}
        result = await self.call_rpc({"data": {"cycle_count_items_create": {"request_id": "req", "complexity": 0, "cycle_count": value}}}, method="CreateItemsCycleCount", **params)
        self.assertEqual(result.code, 0)
        expected = {"data": {**params["data"], "tags": []}}
        del expected["data"]["empty_lists"]
        self.assertEqual(self.body["variables"], expected)
        for data in ({}, {"name": "n", "warehouse_id": "W", "skus": ["S"], "item_filters": [{"sku": "S", "location": "A"}]}, {"name": "n", "warehouse_id": "W", "item_filters": [{"sku": "S"}]}):
            _failed_reply = await self.call_rpc({}, method="CreateItemsCycleCount", data=data)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()

    async def test_cycle_count_locations_create(self):
        """按库位前缀和类型异步创建盘点任务，保留数组、零进度和大整数。"""
        params = {"data": {'name': 'Location count', 'warehouse_id': 'W', 'prefixes': ['A-', 'B-'], 'exclusion_filters': {'last_n_days': 0}}}
        value = {"id": "CC", "legacy_id": 9007199254740993, "progress": 0, "locations": {"total": 0, "counted": 0}, "skus": {"total": 0, "counted": 0}}
        result = await self.call_rpc({"data": {"cycle_count_locations_create": {"request_id": "req", "complexity": 0, "cycle_count": value}}}, method="CreateLocationsCycleCount", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateLocationsCycleCount", data={"name": "n"})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_cycle_count_recount_create(self):
        """为之前盘点存在差异的商品异步创建复盘任务，保留数组、零进度和大整数。"""
        params = {"data": {'name': 'Recount', 'warehouse_id': 'W', 'skus': ['S'], 'exclude_location_type_ids': ['T']}}
        value = {"id": "CC", "legacy_id": 9007199254740993, "progress": 0, "locations": {"total": 0, "counted": 0}, "skus": {"total": 0, "counted": 0}}
        result = await self.call_rpc({"data": {"cycle_count_recount_create": {"request_id": "req", "complexity": 0, "cycle_count": value}}}, method="CreateRecountCycleCount", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateRecountCycleCount", data={"name": "n"})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_add(self):
        """向库位或物流容器增加库存，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}
        result = await self.call_rpc({'data': {'inventory_add': {'request_id': 'req', 'complexity': 0, 'warehouse_product': {'id': 'WP', 'legacy_id': 9007199254740993, 'on_hand': 0, 'active': False, 'locations': {'edges': [{'node': {'quantity': 0, 'product': {'dimensions': {'weight': '1.25'}}}, 'cursor': 'L'}]}}}}}, method="AddInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AddInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_remove(self):
        """从库位或物流容器移除库存，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}
        result = await self.call_rpc({'data': {'inventory_remove': {'request_id': 'req', 'complexity': 0, 'warehouse_product': {'id': 'WP', 'legacy_id': 9007199254740993, 'on_hand': 0, 'active': False, 'locations': {'edges': [{'node': {'quantity': 0, 'product': {'dimensions': {'weight': '1.25'}}}, 'cursor': 'L'}]}}}}}, method="RemoveInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_replace(self):
        """替换库位或物流容器的库存数量，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': '', 'includes_non_sellable': False}}
        result = await self.call_rpc({'data': {'inventory_replace': {'request_id': 'req', 'complexity': 0, 'warehouse_product': {'id': 'WP', 'legacy_id': 9007199254740993, 'on_hand': 0, 'active': False, 'locations': {'edges': [{'node': {'quantity': 0, 'product': {'dimensions': {'weight': '1.25'}}}, 'cursor': 'L'}]}}}}}, method="ReplaceInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ReplaceInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_subtract(self):
        """扣减库位或物流容器库存，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}
        result = await self.call_rpc({'data': {'inventory_subtract': {'request_id': 'req', 'complexity': 0, 'warehouse_product': {'id': 'WP', 'legacy_id': 9007199254740993, 'on_hand': 0, 'active': False, 'locations': {'edges': [{'node': {'quantity': 0, 'product': {'dimensions': {'weight': '1.25'}}}, 'cursor': 'L'}]}}}}}, method="SubtractInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="SubtractInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_sync(self):
        """从文件地址启动后台库存同步，核对强类型响应、零值和必填校验。"""
        params = {"data": {'url': 'https://example.com/inventory.csv', 'warehouse_id': 'W'}}
        result = await self.call_rpc({'data': {'inventory_sync': {'request_id': 'req', 'complexity': 0, 'sync_id': 'SYNC'}}}, method="SyncInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="SyncInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_sync_abort(self):
        """中止待处理或执行中的库存同步，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sync_id': 'SYNC', 'reason': ''}}
        result = await self.call_rpc({'data': {'inventory_sync_abort': {'request_id': 'req', 'complexity': 0, 'sync': {'id': 'SYNC', 'finished_count': 0, 'error': ''}}}}, method="AbortInventorySync", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AbortInventorySync", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_inventory_transfer(self):
        """在同一仓库的库位或物流容器间转移库存，核对强类型响应、零值和必填校验。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_from_id': 'A', 'lpn_to_id': 'LPN'}}
        result = await self.call_rpc({'data': {'inventory_transfer': {'request_id': 'req', 'complexity': 0, 'ok': False}}}, method="TransferInventory", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="TransferInventory", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_item_location_delete(self):
        """删除库存数量为零的商品库位关联，核对强类型响应、零值和必填校验。"""
        params = {"data": {'ids': ['IL1', 'IL2']}}
        result = await self.call_rpc({'data': {'item_location_delete': {'request_id': 'req', 'complexity': 0, 'ok': False, 'deleted_ids': ['IL1', 'IL2']}}}, method="DeleteItemLocations", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteItemLocations", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_kit_build(self):
        """为已有商品添加组合商品组件，核对数组、默认值和必填项。"""
        params = {"data": {'sku': 'KIT', 'components': [{'sku': 'PART', 'quantity': 0}], 'kit_build': False}}
        result = await self.call_rpc({'data': {'kit_build': {'request_id': 'req', 'complexity': 0, 'product': {'id': 'P', 'legacy_id': 9007199254740993, 'kit': False, 'kit_components': [{'sku': 'PART', 'quantity': 0}]}}}}, method="BuildKit", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="BuildKit", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_kit_clear(self):
        """清空组合商品在所有仓库中的组件，核对数组、默认值和必填项。"""
        params = {"data": {'sku': 'KIT'}}
        result = await self.call_rpc({'data': {'kit_clear': {'request_id': 'req', 'complexity': 0}}}, method="ClearKit", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ClearKit", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_kit_remove_components(self):
        """移除组合商品的指定组件，核对数组、默认值和必填项。"""
        params = {"data": {'sku': 'KIT', 'components': [{'sku': 'PART', 'customer_account_id': 'C'}]}}
        result = await self.call_rpc({'data': {'kit_remove_components': {'request_id': 'req', 'complexity': 0, 'product': {'id': 'P', 'legacy_id': 9007199254740993, 'components': []}}}}, method="RemoveKitComponents", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="RemoveKitComponents", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_location_create(self):
        """创建仓库库位，保留默认值、尺寸字符串及对象数组。"""
        params = {"data": {'warehouse_id': 'W', 'name': 'A-1', 'zone': 'A', 'pickable': False, 'sellable': False, 'staging': False, 'is_cart': False, 'pick_priority': 0, 'dimensions': {'weight': '1.2345678901234567'}}}
        result = await self.call_rpc({'data': {'location_create': {'request_id': 'req', 'complexity': 0, 'location': {'id': 'L', 'legacy_id': 9007199254740993, 'pickable': False, 'pick_priority': 0, 'products': {'edges': []}}}}}, method="CreateLocation", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateLocation", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_location_delete(self):
        """删除未存放商品的库位，保留默认值、尺寸字符串及对象数组。"""
        params = {"data": {'location_id': 'L'}}
        result = await self.call_rpc({'data': {'location_delete': {'request_id': 'req', 'complexity': 0}}}, method="DeleteLocation", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteLocation", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_location_update(self):
        """更新库位属性与尺寸，保留默认值、尺寸字符串及对象数组。"""
        params = {"data": {'location_id': 'L', 'zone': '', 'pickable': False, 'sellable': False, 'is_cart': False, 'pick_priority': 0, 'dimensions': {'weight': '1.2345678901234567'}}}
        result = await self.call_rpc({'data': {'location_update': {'request_id': 'req', 'complexity': 0, 'location': {'id': 'L', 'pickable': False, 'zone': '', 'dimensions': {'weight': '1.2345678901234567'}, 'expiration_lots': {'edges': []}}}}}, method="UpdateLocation", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateLocation", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_lot_assign_to_location(self):
        """将批次分配给库位，保留默认值、尺寸字符串及对象数组。"""
        params = {"data": {'lot_id': 'LOT', 'location_id': 'L'}}
        result = await self.call_rpc({'data': {'lot_assign_to_location': {'request_id': 'req', 'complexity': 0, 'warehouse_product': {'id': 'WP', 'legacy_id': 9007199254740993, 'on_hand': 0, 'locations': {'edges': []}}}}}, method="AssignLotToLocation", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AssignLotToLocation", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_user_update(self):
        """用户更新保留空字符串及精确十进制，并拒绝旧示例中的无效拣货值。"""
        params = {"data": {"user_id": "U", "first_name": "", "hourly_rate": "1.2345678901234567", "default_picking_option": "mib"}}
        value = {"id": "U", "legacy_id": 9007199254740993, "first_name": "", "hourly_rate": "1.2345678901234567", "is_admin": False, "stores": []}
        result = await self.call_rpc({"data": {"user_update": {"request_id": "req", "complexity": 0, "user": value}}}, method="UpdateUser", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        for data in ({}, {"user_id": "U", "default_picking_option": "batch"}):
            _failed_reply = await self.call_rpc({}, method="UpdateUser", data=data)
            self.assertEqual(_failed_reply.code, 400)
            self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
            self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()

    async def test_warehouse_create(self):
        """创建实体仓库并配置发票面单地址，保留 false 与地址，校验必填项。"""
        params = {"data": {'invoice_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'label_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'language': 'EN', 'timezone': 'America/New_York', 'show_phone_on_invoice': False, 'exclude_stock_from_available_to_sell': False}}
        result = await self.call_rpc({'data': {'warehouse_create': {'request_id': 'req', 'complexity': 0, 'warehouse': {'id': 'W', 'legacy_id': 9007199254740993, 'active': False, 'products': {'edges': []}}}}}, method="CreateWarehouse", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateWarehouse", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_warehouse_product_delete(self):
        """移除单个仓库的商品关联，保留 false 与地址，校验必填项。"""
        params = {"data": {'sku': 'SKU', 'warehouse_id': 'W'}}
        result = await self.call_rpc({'data': {'warehouse_product_delete': {'request_id': 'req', 'complexity': 0}}}, method="DeleteWarehouseProduct", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="DeleteWarehouseProduct", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_warehouse_profile_create(self):
        """为实体仓库创建非默认配置档案，保留 false 与地址，校验必填项。"""
        params = {"data": {'warehouse_id': 'W', 'profile': 'Retail', 'invoice_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'label_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'show_phone_on_invoice': False}}
        result = await self.call_rpc({'data': {'warehouse_profile_create': {'request_id': 'req', 'complexity': 0, 'warehouse_profile': {'id': 'PROFILE', 'warehouse_id': 'W', 'legacy_id': 9007199254740993, 'show_phone_on_invoice': False, 'products': {'edges': []}}}}}, method="CreateWarehouseProfile", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="CreateWarehouseProfile", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_auto_allocate_for_picking(self):
        """按库位批次及库存排序自动分配批发订单拣货库存，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O', 'prioritized_location_ids': ['L'], 'sort_lots': 'RECEIVING_FIFO', 'location_type': 'NON_PICKABLE', 'sort_stock': 'LEAST', 'prioritize_largest_uom': False, 'lot_expires_in_days': 0}}
        result = await self.call_rpc({'data': {'wholesale_order_auto_allocate_for_picking': {'request_id': 'req', 'complexity': 0, 'line_items': [{'id': 'A', 'legacy_id': 9007199254740993, 'line_item_id': 'LI', 'quantity': 0, 'product': {'id': 'P', 'dimensions': {'weight': '1.25'}}, 'allocations': [{'typename': 'AllocatedAllocationType', 'quantity': 0, 'status': 'ALLOCATED', 'location': {'id': 'L', 'pickable': False}}, {'typename': 'HospitalAllocationType', 'quantity': 0, 'status': 'HOSPITAL'}, {'typename': 'MissingAllocationType', 'quantity': 0, 'status': 'MISSING', 'message': ''}, {'typename': 'AllocationErrorType', 'quantity': 0, 'message': 'error'}]}]}}}, method="AutoAllocateWholesaleOrderForPicking", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="AutoAllocateWholesaleOrderForPicking", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_fulfill(self):
        """履约批发订单的待处理发货单，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O', 'is_packed_externally': False}}
        result = await self.call_rpc({'data': {'wholesale_order_fulfill': {'request_id': 'req', 'complexity': 0, 'wholesale_order': {'id': 'WO', 'legacy_id': 9007199254740993, 'is_packed_externally': False, 'order': {'ready_to_ship': False}}}}}, method="FulfillWholesaleOrder", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="FulfillWholesaleOrder", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_import_packing_layout(self):
        """导入批发订单托盘包裹和装箱明细结构，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O', 'packing_data': {'containers': [{'type': 'Box', 'details': {'container_number': 1, 'line_items': [{'line_item_id': 'LI', 'quantity': 0}]}}], 'notes': None, 'ready': False}}}
        result = await self.call_rpc({'data': {'wholesale_order_import_packing_layout': {'request_id': 'req', 'complexity': 0, 'wholesale_order': {'id': 'WO', 'packing_layout': {'containers': [{'type': 'Box', 'details': {'container_number': 1, 'line_items': [{'line_item_id': 'LI', 'quantity': 0}]}}], 'notes': None, 'ready': False}}}}}, method="ImportWholesaleOrderPackingLayout", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="ImportWholesaleOrderPackingLayout", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_mark_as_packed(self):
        """标记批发订单已装箱，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O'}}
        result = await self.call_rpc({'data': {'wholesale_order_mark_as_packed': {'request_id': 'req', 'complexity': 0, 'ok': False}}}, method="MarkWholesaleOrderAsPacked", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="MarkWholesaleOrderAsPacked", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_print_labels(self):
        """获取批发订单标签文件地址，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O'}}
        result = await self.call_rpc({'data': {'wholesale_order_print_labels': {'request_id': 'req', 'complexity': 0, 'labels_url': ''}}}, method="PrintWholesaleOrderLabels", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="PrintWholesaleOrderLabels", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_print_manual_picking_sheet(self):
        """生成批发订单手工拣货单，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O'}}
        result = await self.call_rpc({'data': {'wholesale_order_print_manual_picking_sheet': {'request_id': 'req', 'complexity': 0, 'picking_sheet_url': ''}}}, method="PrintWholesaleOrderManualPickingSheet", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="PrintWholesaleOrderManualPickingSheet", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_transfer_picks_to_staging(self):
        """将批发订单已拣商品移入暂存区，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O'}}
        result = await self.call_rpc({'data': {'wholesale_order_transfer_picks_to_staging': {'request_id': 'req', 'complexity': 0, 'wholesale_order': {'id': 'WO', 'legacy_id': 9007199254740993, 'is_packed_externally': False, 'order': {'ready_to_ship': False}}}}}, method="TransferWholesaleOrderPicksToStaging", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="TransferWholesaleOrderPicksToStaging", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_update_picking_flow(self):
        """更新批发订单拣货流程，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O', 'picking_flow': 'MOBILE'}}
        result = await self.call_rpc({'data': {'wholesale_order_update_picking_flow': {'request_id': 'req', 'complexity': 0, 'wholesale_order': {'id': 'WO', 'legacy_id': 9007199254740993, 'is_packed_externally': False, 'order': {'ready_to_ship': False}}}}}, method="UpdateWholesaleOrderPickingFlow", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWholesaleOrderPickingFlow", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_order_update_staging_location(self):
        """设置批发订单暂存库位，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O', 'staging_location_id': 'L'}}
        result = await self.call_rpc({'data': {'wholesale_order_update_staging_location': {'request_id': 'req', 'complexity': 0, 'wholesale_order': {'id': 'WO', 'legacy_id': 9007199254740993, 'is_packed_externally': False, 'order': {'ready_to_ship': False}}}}}, method="UpdateWholesaleOrderStagingLocation", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="UpdateWholesaleOrderStagingLocation", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_wholesale_set_as_ready_to_pick(self):
        """设置批发订单待拣货状态，保留默认值、联合结果与嵌套结构。"""
        params = {"data": {'order_id': 'O'}}
        result = await self.call_rpc({'data': {'wholesale_set_as_ready_to_pick': {'request_id': 'req', 'complexity': 0, 'ok': False}}}, method="SetWholesaleOrderReadyToPick", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], params)
        _failed_reply = await self.call_rpc({}, method="SetWholesaleOrderReadyToPick", data={})
        self.assertEqual(_failed_reply.code, 400)
        self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
        self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
        self.send.assert_not_called()

    async def test_work_order_add_fees(self):
        """新增费用保留高精度 Decimal、零数量和空说明，拒绝缺失及非法费率。"""
        params = {'data': {'customer_account_id': None, 'work_order_id': 'W', 'fees': [{'labor_unit': 'HOURS', 'unit_rate': '1.234567890123456789', 'quantity': '0', 'description': ''}]}}
        # null_fields 明确区分未传客户与显式清空。
        params["data"]["null_fields"] = ["customer_account_id"]
        del params["data"]["customer_account_id"]
        result = await self.call_rpc({'data': {'work_order_add_fees': {'request_id': 'req', 'complexity': 0, 'work_order': {'id': 'W', 'legacy_id': 9007199254740993, 'has_special_project': False, 'fees': [{'id': 'F', 'unit_rate': '1.234567890123456789', 'quantity': '0', 'description': ''}], 'notes': []}}}}, method="AddWorkOrderFees", **params)
        self.assertEqual(result.code, 0)
        self.assertEqual(self.body["variables"], {'data': {'customer_account_id': None, 'work_order_id': 'W', 'fees': [{'labor_unit': 'HOURS', 'unit_rate': '1.234567890123456789', 'quantity': '0', 'description': ''}]}})
        for fees in ([{"unit_rate":"1", "quantity":"0"}], [{"labor_unit":"INVALID", "unit_rate":"1", "quantity":"0"}], [{"labor_unit":"HOURS", "unit_rate":"NaN", "quantity":"0"}]):
            with self.subTest(fees=fees):
                _failed_reply = await self.call_rpc({}, method="AddWorkOrderFees", data={"work_order_id":"W", "fees":fees})
                self.assertEqual(_failed_reply.code, 400)
                self.assertEqual(_failed_reply.data.meta.attempt_count, 0)
                self.assertEqual(_failed_reply.data.meta.errors[0].kind, "VALIDATION_ERROR")
            self.send.assert_not_called()
