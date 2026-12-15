"""回归检查 ShipHero Schema 已展开、容易在反向关联中遗漏的字段。"""
from unittest import TestCase

from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.services import service_shiphero


# 每组按官方响应路径列出关联对象需保留的字段和一个非空样本。
PRODUCT = (
    "dimensions dangerous_goods_code warehouse_products fba_inventory images vendors components kit_components assembly_components cases".split(),
    ("dimensions", "weight", "1.250"),
    {
        "data.purchase_orders.edges.node.warehouse.products.edges.node": (
            "inbound_shipment",
        ),
        "data.edges.node.warehouse_product.warehouse.products.edges.node": (
            "item_locations",
        ),
        "data.edges.node.warehouse_product.product": (
            "item_locations",
        ),
        "data.line_items.edges.node.product.product": (
            "purchase_order",
            "shipping_plan",
        ),
        "data.edges.node.line_items.edges.node.product.product": (
            "purchase_orders",
        ),
        "data.line_items.line_item.tote_picks.location.products.edges.node": (
            "return",
        ),
        "data.edges.node.locations.edges.node.product": (
            "warehouse_products",
        ),
        "inbound_shipment.purchase_orders.edges.node.warehouse.products.edges.node": (
            "inbound_shipment_create",
            "inbound_shipment_delete",
            "inbound_shipment_update",
        ),
        "lot.purchase_orders.edges.node.warehouse.products.edges.node": (
            "lot_create",
            "lot_delete",
            "lot_update",
        ),
        "warehouse_product.locations.edges.node.location.products.edges.node": (
            "product_add_to_warehouse",
            "warehouse_product_update",
        ),
        "warehouse_product.locations.edges.node.product": (
            "product_add_to_warehouse",
            "warehouse_product_update",
        ),
        "purchase_order.line_items.edges.node.product.product": (
            "purchase_order_cancel",
            "purchase_order_close",
            "purchase_order_create",
            "purchase_order_set_fulfillment_status",
            "purchase_order_update",
        ),
        "return.line_items.line_item.tote_picks.location.products.edges.node": (
            "return_add_attachment",
            "return_create",
            "return_receive_line_item",
            "return_update_status",
        ),
    },
)

LOCATION = (
    "type dimensions products expiration_lots".split(),
    ("dimensions", "height", "2.00"),
    {
        "data.edges.node.expiration_lot.locations.edges.node": (
            "item_locations",
        ),
        "data.line_items.edges.node.lot.locations.edges.node": (
            "shipment",
        ),
        "warehouse_product.locations.edges.node.expiration_lot.locations.edges.node": (
            "product_add_to_warehouse",
            "warehouse_product_update",
        ),
        "shipment.line_items.edges.node.lot.locations.edges.node": (
            "shipment_create",
        ),
        "shipping_label.shipment_line_items.edges.node.lot.locations.edges.node": (
            "shipment_create_shipping_label",
        ),
    },
)

PURCHASE = (
    "line_items attachments vendor warehouse tracking_numbers".split(),
    ("vendor", "legacy_id", 9007199254740993),
    {
        "data.edges.node.expiration_lot.purchase_orders.edges.node": (
            "item_locations",
        ),
        "data.line_items.edges.node.lot.purchase_orders.edges.node": (
            "shipment",
        ),
        "warehouse_product.locations.edges.node.expiration_lot.purchase_orders.edges.node": (
            "product_add_to_warehouse",
            "warehouse_product_update",
        ),
        "shipment.line_items.edges.node.lot.purchase_orders.edges.node": (
            "shipment_create",
        ),
        "shipping_label.shipment_line_items.edges.node.lot.purchase_orders.edges.node": (
            "shipment_create_shipping_label",
        ),
    },
)

ORDER = (
    "shipping_lines shipping_address billing_address line_items authorizations holds shipments returns rma_labels allocations third_party_shipper order_history merged_orders attachments wholesale_order".split(),
    ("shipping_address", "city", "Seattle"),
    {
        "data.edges.node.lpns.edges.node.order": (
            "item_locations",
        ),
        "data.edges.node.shipments.shipping_labels.order": (
            "mergeable_orders",
        ),
        "data.edges.node.shipments.order": (
            "mergeable_orders",
        ),
        "data.edges.node.returns.order": (
            "mergeable_orders",
        ),
        "data.edges.node.returns.exchanges.exchange_order": (
            "mergeable_orders",
        ),
        "data.edges.node.order_history.order": (
            "mergeable_orders",
        ),
        "data.edges.node.wholesale_order.order": (
            "mergeable_orders",
        ),
        "data.exchanges.exchange_order": (
            "return",
        ),
        "data.edges.node.exchanges.exchange_order": (
            "returns",
        ),
        "data.shipping_labels.order": (
            "shipment",
        ),
        "data.edges.node.shipping_labels.order": (
            "shipments",
        ),
        "warehouse_product.locations.edges.node.lpns.edges.node.order": (
            "product_add_to_warehouse",
            "warehouse_product_update",
        ),
        "return.exchanges.exchange_order": (
            "return_add_attachment",
            "return_create",
            "return_receive_line_item",
            "return_update_status",
        ),
        "shipment.shipping_labels.order": (
            "shipment_create",
        ),
    },
)


# 灰色待开发接口验收：复用实际选择的关联结构，覆盖新增写入和联合分配结果。
PRODUCT[2].update({
    "product": ("assembly_add_components", "assembly_clear_components", "assembly_remove_components",
                "assembly_update_components", "kit_build", "kit_remove_components"),
    "warehouse_product.locations.edges.node.product": (
        *PRODUCT[2]["warehouse_product.locations.edges.node.product"],
        "inventory_add", "inventory_remove", "inventory_replace", "inventory_subtract", "lot_assign_to_location"),
    "warehouse.products.edges.node": ("warehouse_create",),
    "warehouse_profile.products.edges.node": ("warehouse_profile_create",),
    "line_items.product": ("wholesale_order_auto_allocate_for_picking",),
    "line_items.allocations.location.products.edges.node": ("wholesale_order_auto_allocate_for_picking",),
})
LOCATION[2].update({
    "location": ("location_create", "location_update"),
    "data.edges.node": ("wholesale_staging_location_candidates",),
    "line_items.allocations.location": ("wholesale_order_auto_allocate_for_picking",),
})


# 2026-12-16 新增 55 项：维护关联字段清单，本轮按用户要求不运行测试。
PRODUCT[2]['data.edges.node.line_item.product'] = (*PRODUCT[2].get('data.edges.node.line_item.product', ()), *('picks_per_day',))
PRODUCT[2]['data.edges.node.order.returns.line_items.product'] = (*PRODUCT[2].get('data.edges.node.order.returns.line_items.product', ()), *('packs_per_day',))
PRODUCT[2]['data.edges.node.picks.line_item.product'] = (*PRODUCT[2].get('data.edges.node.picks.line_item.product', ()), *('totes',))
PRODUCT[2]['data.edges.node.warehouse.products.edges.node'] = (*PRODUCT[2].get('data.edges.node.warehouse.products.edges.node', ()), *('license_plate_numbers',))
PRODUCT[2]['data.picks.line_item.product'] = (*PRODUCT[2].get('data.picks.line_item.product', ()), *('tote',))
PRODUCT[2]['data.shipping_labels.edges.node.order.returns.line_items.product'] = (*PRODUCT[2].get('data.shipping_labels.edges.node.order.returns.line_items.product', ()), *('shipping_container',))
PRODUCT[2]['license_plate_numbers.warehouse.products.edges.node'] = (*PRODUCT[2].get('license_plate_numbers.warehouse.products.edges.node', ()), *('license_plate_numbers_create', 'license_plate_numbers_move'))
PRODUCT[2]['shipment.warehouse.products.edges.node'] = (*PRODUCT[2].get('shipment.warehouse.products.edges.node', ()), *('order_fulfill',))
PRODUCT[2]['shipping_container.shipping_labels.edges.node.order.returns.line_items.product'] = (*PRODUCT[2].get('shipping_container.shipping_labels.edges.node.order.returns.line_items.product', ()), *('shipping_container_add_shipping_label',))
PRODUCT[2]['shipping_containers.shipping_labels.edges.node.order.returns.line_items.product'] = (*PRODUCT[2].get('shipping_containers.shipping_labels.edges.node.order.returns.line_items.product', ()), *('shipping_container_create',))
PRODUCT[2]['shipping_plan.warehouse.products.edges.node'] = (*PRODUCT[2].get('shipping_plan.warehouse.products.edges.node', ()), *('shipping_plan_create',))
PRODUCT[2]['tote.picks.line_item.product'] = (*PRODUCT[2].get('tote.picks.line_item.product', ()), *('tote_create', 'tote_update'))
LOCATION[2]['data.edges.node.line_item.tote_picks.location'] = (*LOCATION[2].get('data.edges.node.line_item.tote_picks.location', ()), *('picks_per_day',))
LOCATION[2]['data.edges.node.location'] = (*LOCATION[2].get('data.edges.node.location', ()), *('license_plate_numbers',))
LOCATION[2]['data.edges.node.picks.location'] = (*LOCATION[2].get('data.edges.node.picks.location', ()), *('totes',))
LOCATION[2]['data.picks.location'] = (*LOCATION[2].get('data.picks.location', ()), *('tote',))
LOCATION[2]['license_plate_numbers.location'] = (*LOCATION[2].get('license_plate_numbers.location', ()), *('license_plate_numbers_create', 'license_plate_numbers_move'))
LOCATION[2]['shipment.line_items.edges.node.line_item.tote_picks.location'] = (*LOCATION[2].get('shipment.line_items.edges.node.line_item.tote_picks.location', ()), *('order_fulfill',))
LOCATION[2]['tote.picks.location'] = (*LOCATION[2].get('tote.picks.location', ()), *('tote_create', 'tote_update'))
PURCHASE[2]['license_plate_numbers.location.expiration_lots.edges.node.purchase_orders.edges.node'] = (*PURCHASE[2].get('license_plate_numbers.location.expiration_lots.edges.node.purchase_orders.edges.node', ()), *('license_plate_numbers_create', 'license_plate_numbers_move'))
PURCHASE[2]['shipment.line_items.edges.node.lot.purchase_orders.edges.node'] = (*PURCHASE[2].get('shipment.line_items.edges.node.lot.purchase_orders.edges.node', ()), *('order_fulfill',))
ORDER[2]['data.edges.node.order'] = (*ORDER[2].get('data.edges.node.order', ()), *('packs_per_day', 'picks_per_day'))
ORDER[2]['data.edges.node.orders'] = (*ORDER[2].get('data.edges.node.orders', ()), *('totes',))
ORDER[2]['data.edges.node.orders.edges.node'] = (*ORDER[2].get('data.edges.node.orders.edges.node', ()), *('license_plate_numbers',))
ORDER[2]['data.edges.node.shipping_labels.edges.node.order'] = (*ORDER[2].get('data.edges.node.shipping_labels.edges.node.order', ()), *('shipping_containers',))
ORDER[2]['data.orders'] = (*ORDER[2].get('data.orders', ()), *('tote',))
ORDER[2]['data.shipping_labels.edges.node.order'] = (*ORDER[2].get('data.shipping_labels.edges.node.order', ()), *('shipping_container',))
ORDER[2]['license_plate_numbers.orders.edges.node'] = (*ORDER[2].get('license_plate_numbers.orders.edges.node', ()), *('license_plate_numbers_create', 'license_plate_numbers_move'))
ORDER[2]['shipment.order'] = (*ORDER[2].get('shipment.order', ()), *('order_fulfill',))
ORDER[2]['shipping_container.shipping_labels.edges.node.order'] = (*ORDER[2].get('shipping_container.shipping_labels.edges.node.order', ()), *('shipping_container_add_shipping_label',))
ORDER[2]['shipping_containers.shipping_labels.edges.node.order'] = (*ORDER[2].get('shipping_containers.shipping_labels.edges.node.order', ()), *('shipping_container_create',))
ORDER[2]['tote.orders'] = (*ORDER[2].get('tote.orders', ()), *('tote_create', 'tote_update'))


class RelatedFieldTests(TestCase):
    def test_all_rpc_forwarding_metadata_contract(self):
        """每个 RPC 都保留完整失败信息与 bytes 原始响应，不能漏掉个别方法。"""
        for method in pb.DESCRIPTOR.services_by_name["ShipHeroRpcController"].methods:
            with self.subTest(method=method.name):
                root = method.output_type.fields_by_name
                self.assertEqual(set(root), {"code", "msg", "data", "count"})
                self.assertEqual(root["count"].number, 6)
                self.assertEqual(root["count"].type, 3)
                self.assertTrue(root["count"].has_presence)
                meta = root["data"].message_type.fields_by_name["meta"]
                self.assertEqual(meta.message_type.name, "ForwardMetaResponse")
                fields = meta.message_type.fields_by_name
                self.assertTrue({"errors", "warnings", "throttling", "null_paths", "raw_response", "mutation_outcome", "retry"} <= set(fields))
                errors = fields["errors"].message_type.fields_by_name
                self.assertTrue({"upstream_code", "details", "path", "locations", "validation_errors"} <= set(errors))
                raw = fields["raw_response"].message_type.fields_by_name
                self.assertEqual(raw["body"].type, 12)
                self.assertTrue(raw["body"].has_presence)
                self.assertTrue(raw["headers"].is_repeated)
                self.assertTrue(raw["body_complete"].has_presence)

    def test_selected_fields_survive_rpc_conversion(self):
        """沿每条关联路径检查完整字段集合，并验证有值的应答经过序列化后仍能读取。"""
        service = pb.DESCRIPTOR.services_by_name["ShipHeroRpcController"]
        methods = {m.output_type.fields_by_name["data"].message_type.fields[0].name: m
                   for m in service.methods}
        for required, (child, leaf, value), routes in (PRODUCT, LOCATION, PURCHASE, ORDER):
            for path, operations in routes.items():
                for operation in operations:
                    with self.subTest(operation=operation, path=path):
                        method = methods[operation]
                        descriptor = method.output_type
                        route = []
                        for key in ("data", operation, *path.split(".")):
                            field = descriptor.fields_by_name[key]
                            route.append(field)
                            descriptor = field.message_type
                        self.assertFalse(set(required) - set(descriptor.fields_by_name))
                        payload = {child: {leaf: value}}
                        for field in reversed(route):
                            payload = {field.name: [payload] if field.is_repeated else payload}
                        serializer = getattr(service_shiphero, method.name + "ResponseSerializer")
                        result = serializer(instance=payload).message
                        for field in route:
                            result = getattr(result, field.name)
                            if field.is_repeated:
                                result = result[0]
                        self.assertEqual(getattr(getattr(result, child), leaf), value)
