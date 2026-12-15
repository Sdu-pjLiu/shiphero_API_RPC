"""剩余灰色接口中官方非空、默认值和条件输入约束的回归检查。"""
from unittest import TestCase

from google.protobuf.json_format import ParseDict

from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.serializers.mutation_input import request_values
from shiphero_service.serializers.serializer_cycle_count import CreateItemsCycleCountInputSerializer
from shiphero_service.serializers.serializer_inventory import TransferInventoryInputSerializer, UpdateInventoryInputSerializer
from shiphero_service.serializers.serializer_product import AddAssemblyComponentsInputSerializer
from shiphero_service.serializers.serializer_warehouse import CreateWarehouseInputSerializer, WarehouseProfileCreateInputSerializer
from shiphero_service.serializers.serializer_wholesale import (
    FulfillWholesaleOrderInputSerializer,
    WholesaleOrderAutoAllocateInputSerializer,
    WholesaleOrderImportPackingLayoutInputSerializer,
)


class GrayApiInputTests(TestCase):
    def test_empty_list_marker_respects_required_components(self):
        """空数组控制标记不能绕过官方至少一个组件的列表校验。"""
        for extra in ({"components": []}, {"empty_lists": ["components"]}):
            serializer = AddAssemblyComponentsInputSerializer(data={"assembly_sku": "SKU", **extra})
            self.assertFalse(serializer.is_valid())

    def test_inventory_requires_source_and_destination(self):
        """Schema 外的官方条件约束不能通过缺失库位绕过，零数量仍是有效输入。"""
        common = {"sku": "SKU", "warehouse_id": "W", "quantity": 0}
        for extra in ({}, {"location_from_id": "A"}, {"lpn_to_id": "B"}):
            serializer = TransferInventoryInputSerializer(data={**common, **extra})
            self.assertFalse(serializer.is_valid())
        serializer = TransferInventoryInputSerializer(data={**common, "lpn_from_id": "A", "location_to_id": "B"})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.validated_data["quantity"], 0)
        for extra, expected in (({}, False), ({"location_id": "L"}, True), ({"lpn_id": "P"}, True)):
            serializer = UpdateInventoryInputSerializer(data={**common, **extra})
            self.assertEqual(serializer.is_valid(), expected)

    def test_cycle_count_filter_shape_and_exclusivity(self):
        """按 Schema 接收一层对象数组，拒绝示例中的双层数组及互斥条件。"""
        common = {"name": "Count", "warehouse_id": "W"}
        for extra in ({"item_filters": [[{"sku": "SKU", "location": "L"}]]},
                      {"skus": ["SKU"], "item_filters": [{"sku": "SKU", "location": "L"}]},
                      {"item_filters": [{"sku": "SKU"}]}):
            serializer = CreateItemsCycleCountInputSerializer(data={**common, **extra})
            self.assertFalse(serializer.is_valid())
        serializer = CreateItemsCycleCountInputSerializer(data={**common, "item_filters": [{"sku": "SKU", "location": "L"}]})
        self.assertTrue(serializer.is_valid(), serializer.errors)

    def test_warehouse_default_does_not_permit_explicit_null(self):
        """String! 有默认值时允许省略，不能把显式 null 也视作省略。"""
        address = {"name": "Company", "address1": "Street", "city": "City", "state": "NY", "zip": "10001", "country": "US"}
        common = {"invoice_address": address, "label_address": address}
        serializer = CreateWarehouseInputSerializer(data=common)
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertNotIn("identifier", serializer.validated_data)
        for extra in ({"null_fields": ["identifier"]}, {"language": "INVALID"}, {"timezone": "Invalid/Timezone"}):
            serializer = CreateWarehouseInputSerializer(data={**common, **extra})
            self.assertFalse(serializer.is_valid())
        serializer = CreateWarehouseInputSerializer(data={**common, "identifier": "Primary", "show_phone_on_invoice": False})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertIs(serializer.validated_data["show_phone_on_invoice"], False)

    def test_profile_name_and_logo_constraints(self):
        """非默认配置名需去除空白，图片 URL 必须使用 HTTPS。"""
        address = {"name": "Company", "address1": "Street", "city": "City", "state": "NY", "zip": "10001", "country": "US"}
        common = {"warehouse_id": "W", "invoice_address": address, "label_address": address}
        for extra in ({"profile": " DEFAULT "}, {"profile": " "}, {"profile": "x" * 41},
                      {"profile": "Retail", "invoice_logo_url": "http://example.com/logo.png"}):
            serializer = WarehouseProfileCreateInputSerializer(data={**common, **extra})
            self.assertFalse(serializer.is_valid())
        serializer = WarehouseProfileCreateInputSerializer(data={**common, "profile": " Retail ", "invoice_logo_url": "https://example.com/logo.png"})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.validated_data["profile"], "Retail")

    def test_wholesale_false_and_zero_and_required_boolean(self):
        """非空布尔支持 false，默认 true 的分配标志也可显式设为 false。"""
        serializer = FulfillWholesaleOrderInputSerializer(data={"order_id": "O", "is_packed_externally": False})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertIs(serializer.validated_data["is_packed_externally"], False)
        self.assertFalse(FulfillWholesaleOrderInputSerializer(data={"order_id": "O"}).is_valid())
        serializer = WholesaleOrderAutoAllocateInputSerializer(data={"order_id": "O", "prioritize_largest_uom": False, "lot_expires_in_days": 0})
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.validated_data, {"order_id": "O", "prioritize_largest_uom": False, "lot_expires_in_days": 0})
        for field in ("sort_lots", "location_type", "sort_stock"):
            self.assertFalse(WholesaleOrderAutoAllocateInputSerializer(data={"order_id": "O", field: "INVALID"}).is_valid())

    def test_packing_layout_json_object_presence(self):
        """protobuf.Value 保留 JSON 中的 null、空数组、false 和 0，拒绝非对象根。"""
        packing = {"containers": [], "notes": None, "ready": False, "quantity": 0}
        message = ParseDict({"data": {"order_id": "O", "packing_data": packing}}, pb.ImportWholesaleOrderPackingLayoutRequest())
        serializer = WholesaleOrderImportPackingLayoutInputSerializer(data=request_values(message)["data"])
        self.assertTrue(serializer.is_valid(), serializer.errors)
        self.assertEqual(serializer.validated_data["packing_data"], packing)
        for value in ([], "{}", False, 0, None):
            self.assertFalse(WholesaleOrderImportPackingLayoutInputSerializer(data={"order_id": "O", "packing_data": value}).is_valid())
