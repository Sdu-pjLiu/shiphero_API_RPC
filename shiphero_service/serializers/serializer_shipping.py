from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
# region 按编号查询运输计划及明细、包裹、托盘和运单
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import LinkedWarehouseProductSerializer
from shiphero_service.serializers.serializer_order import (
    CatalogWarehouseSerializer,
    FulfillOrderKitComponentSerializer,
    FulfillOrderProduct184bf4b7Serializer,
    FulfillOrderWarehouse1ba27625Serializer,
    FulfillOrderWarehouse8cfcc986Serializer,
    FulfilledOrderBoundaryAssemblyComponentSerializer,
    FulfilledOrderBoundaryCaseSerializer,
    FulfilledOrderBoundaryDangerousGoodsCodeSerializer,
    FulfilledOrderBoundaryDimensionsSerializer,
    FulfilledOrderBoundaryFbaInventorySerializer,
    FulfilledOrderBoundaryPageInfoSerializer,
    FulfilledOrderBoundaryProductImageSerializer,
    FulfilledOrderBoundaryProductSerializer,
    FulfilledOrderBoundaryProductVendorSerializer,
    FulfilledOrderBoundaryWarehouseProductSerializer,
    Int64Field,
    PageInfoSerializer,
    ProductSerializer,
    WarehouseProductInboundConnectionSerializer,
    WarehouseProductSerializer,
    pb,
)
from shiphero_service.serializers.serializer_tote import GetToteItemLocationConnectionSerializer


class ShippingPlanLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    vendor_sku = serializers.CharField(required=False, allow_null=True)  # 供应商编码
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    variant_id = serializers.IntegerField(required=False, allow_null=True)  # 规格编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 商品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名
    expected_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 预计磅重
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    product = WarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class ShippingPlanLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingPlanLineItemSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingPlanLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingPlanLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShippingPlanPackageLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    product = ProductSerializer(required=False, allow_null=True)  # 商品


class ShippingPlanPackageLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingPlanPackageLineItemSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingPlanPackageLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingPlanPackageLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShippingPlanPackageSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    box_number = serializers.CharField(required=False, allow_null=True)  # 箱号
    line_items = ShippingPlanPackageLineItemConnectionSerializer(required=False, allow_null=True)  # 箱内明细


class ShippingPlanPackageEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingPlanPackageSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingPlanPackageConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingPlanPackageEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShippingPlanPalletSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    kind = serializers.CharField(required=False, allow_null=True)  # 种类
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    floor_loaded = serializers.BooleanField(required=False, allow_null=True)  # 地板装载
    page_size = serializers.CharField(required=False, allow_null=True)  # 页面尺寸


class ShippingPlanPalletEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingPlanPalletSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingPlanPalletConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingPlanPalletEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShippingPlanTrackingNumberSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购编号
    carrier_id = serializers.CharField(required=False, allow_null=True)  # 承运商编号
    carrier_value = serializers.CharField(required=False, allow_null=True)  # 承运商标识
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号


class ShippingPlanTrackingNumberEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingPlanTrackingNumberSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingPlanTrackingNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingPlanTrackingNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShippingPlanSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    warehouse_note = serializers.CharField(required=False, allow_null=True)  # 仓库备注
    vendor_po_number = serializers.CharField(required=False, allow_null=True)  # 供应商采购单号
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    shipping_price = serializers.CharField(required=False, allow_null=True)  # 运费
    total_price = serializers.CharField(required=False, allow_null=True)  # 合计
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库
    pdf_location = serializers.CharField(required=False, allow_null=True)  # 文档地址
    line_items = ShippingPlanLineItemConnectionSerializer(required=False, allow_null=True)  # 明细
    packages = ShippingPlanPackageConnectionSerializer(required=False, allow_null=True)  # 包裹
    pallets = ShippingPlanPalletConnectionSerializer(required=False, allow_null=True)  # 托盘
    origin_of_shipment = serializers.CharField(required=False, allow_null=True)  # 发货地
    tracking_numbers = ShippingPlanTrackingNumberConnectionSerializer(required=False, allow_null=True)  # 运单


class GetShippingPlanRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetShippingPlanRequest if pb else None


class PlanProductSerializer(ShippingPlanLineItemSerializer):
    product = LinkedWarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class PlanProductEdgeSerializer(ShippingPlanLineItemEdgeSerializer):
    node = PlanProductSerializer(required=False, allow_null=True)  # 记录


class PlanProductConnectionSerializer(ShippingPlanLineItemConnectionSerializer):
    edges = PlanProductEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class PlanWithProductsSerializer(ShippingPlanSerializer):
    line_items = PlanProductConnectionSerializer(required=False, allow_null=True)  # 明细


class GetShippingPlanResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PlanWithProductsSerializer(required=False, allow_null=True)  # 业务数据


class GetShippingPlanPayloadSerializer(GatewayPayloadSerializer):
    shipping_plan = GetShippingPlanResultSerializer(required=False, allow_null=True)  # 按编号查询运输计划及明细、包裹、托盘和运单


class GetShippingPlanResponseSerializer(GatewayResponseSerializer):
    data = GetShippingPlanPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetShippingPlanResponse if pb else None


# endregion


# region 创建运输计划

class LineItemInputSerializer(MutationInput):
    product_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 品名
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    mandatory = ('product_name', 'sku', 'quantity')


class PackageLineItemInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    mandatory = ('sku', 'quantity')


class PackageInputSerializer(MutationInput):
    line_items = PackageLineItemInputSerializer(many=True, required=False, allow_null=True)  # 采购明细
    mandatory = ('line_items',)


class PalletDataSerializer(MutationInput):
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    kind = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费率种类
    page_size = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 页面尺寸
    floor_loaded = serializers.BooleanField(required=False, allow_null=True)  # 地板装载
    mandatory = ('quantity',)

    def validate(self, attrs):
        """地板装载允许零托盘，其余场景为 1 至 1000，运输及纸型采用官方值。"""
        attrs = super().validate(attrs)
        lower = 0 if attrs.get('floor_loaded') is True else 1
        if not lower <= attrs['quantity'] <= 1000:
            raise serializers.ValidationError({'quantity': '托盘数量超出官方允许范围'})
        if attrs.get('kind') is not None and attrs['kind'] not in ('ftl', 'ltl', 'container'):
            raise serializers.ValidationError({'kind': '仅支持 ftl、ltl、container'})
        if attrs.get('page_size') is not None and attrs['page_size'] not in ('4x6', 'letter'):
            raise serializers.ValidationError({'page_size': '仅支持 4x6 或 letter'})
        return attrs


class CreateShippingPlanInputSerializer(MutationInput):
    subtotal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 小计
    shipping_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运费
    total_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 总价
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    warehouse_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库备注
    vendor_po_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商采购单号
    line_items = LineItemInputSerializer(many=True, required=False, allow_null=True)  # 采购明细
    packages = PackageInputSerializer(many=True, required=False, allow_null=True)  # 包裹
    pallet = PalletDataSerializer(required=False, allow_null=True)  # 托盘配置
    mandatory = ('warehouse_id', 'line_items')


class CreateShippingPlanRequestSerializer(MutationInput):
    data = CreateShippingPlanInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateShippingPlanRequest if pb else None


class CreatedPlanBoundaryWarehouseProductSerializer(FulfilledOrderBoundaryWarehouseProductSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductSerializer 的同构字段。"""


class CreatedPlanBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class CreateShippingPlanProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(required=False, allow_null=True)  # 生产国
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = FulfilledOrderBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    final_sale = serializers.BooleanField(required=False, allow_null=True)  # 最终销售
    product_profile_id = serializers.CharField(required=False, allow_null=True)  # 商品配置ID
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    customs_description = serializers.CharField(required=False, allow_null=True)  # 报关描述
    not_owned = serializers.BooleanField(required=False, allow_null=True)  # 是否非自有
    dropship = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    needs_serial_number = serializers.BooleanField(required=False, allow_null=True)  # 是否需要序列号
    thumbnail = serializers.CharField(required=False, allow_null=True)  # 缩略图
    large_thumbnail = serializers.CharField(required=False, allow_null=True)  # 大缩略图
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    product_note = serializers.CharField(required=False, allow_null=True)  # 商品备注
    virtual = serializers.BooleanField(required=False, allow_null=True)  # 是否虚拟商品
    ignore_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票中忽略
    ignore_on_customs = serializers.BooleanField(required=False, allow_null=True)  # 报关时忽略
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    needs_lot_tracking = serializers.BooleanField(required=False, allow_null=True)  # 是否跟踪批次
    is_assembly = serializers.BooleanField(required=False, allow_null=True)  # 是否组装品
    packer_note = serializers.CharField(required=False, allow_null=True)  # 打包员备注
    size = serializers.CharField(required=False, allow_null=True)  # 尺码
    style = serializers.CharField(required=False, allow_null=True)  # 款式
    merchant_product_id = serializers.CharField(required=False, allow_null=True)  # 商家商品ID
    non_standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 非标准制造商商品ID
    standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 标准制造商商品ID
    vendor_part_number = serializers.CharField(required=False, allow_null=True)  # 供应商零件号
    consumer_package_code = serializers.CharField(required=False, allow_null=True)  # 消费包装代码
    buyer_part_number = serializers.CharField(required=False, allow_null=True)  # 买方零件号
    buyer_style_number = serializers.CharField(required=False, allow_null=True)  # 买方款号
    auto_pack = serializers.BooleanField(required=False, allow_null=True)  # 自动打包
    must_ship_alone = serializers.BooleanField(required=False, allow_null=True)  # 必须单独发货
    warehouse_products = CreatedPlanBoundaryWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FulfilledOrderBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = FulfilledOrderBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = FulfilledOrderBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = CreatedPlanBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = FulfillOrderKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = FulfilledOrderBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = FulfilledOrderBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class CreateShippingPlanWarehouseProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    warehouse_identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    inventory_overstock_bin = serializers.CharField(required=False, allow_null=True)  # 溢出库存货位
    reserve_inventory = serializers.IntegerField(required=False, allow_null=True)  # 预留库存
    replenishment_level = serializers.IntegerField(required=False, allow_null=True)  # 补货水位
    replenishment_max_level = serializers.IntegerField(required=False, allow_null=True)  # 补货上限
    replenishment_increment = serializers.IntegerField(required=False, allow_null=True)  # 补货增量
    reorder_amount = serializers.IntegerField(required=False, allow_null=True)  # 再订购数量
    reorder_level = serializers.IntegerField(required=False, allow_null=True)  # 再订购水位
    backorder = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补量
    allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配量
    available = serializers.IntegerField(required=False, allow_null=True)  # 可用量
    non_sellable_quantity = serializers.IntegerField(required=False, allow_null=True)  # 不可售数量
    in_tote = serializers.IntegerField(required=False, allow_null=True)  # 周转箱内数量
    custom = serializers.BooleanField(required=False, allow_null=True)  # 是否自定义
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    warehouse = FulfillOrderWarehouse1ba27625Serializer(required=False, allow_null=True)  # 仓库
    product = CreateShippingPlanProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = WarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = GetToteItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class CreateShippingPlanShippingPlanLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    vendor_sku = serializers.CharField(required=False, allow_null=True)  # 供应商编码
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    variant_id = serializers.IntegerField(required=False, allow_null=True)  # 规格编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    expected_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 预计磅重
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    product = CreateShippingPlanWarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class CreateShippingPlanShippingPlanLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateShippingPlanShippingPlanLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateShippingPlanShippingPlanLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateShippingPlanShippingPlanLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateShippingPlanShippingPlanPackageLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    product = FulfillOrderProduct184bf4b7Serializer(required=False, allow_null=True)  # 仓库商品


class CreateShippingPlanShippingPlanPackageLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateShippingPlanShippingPlanPackageLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateShippingPlanShippingPlanPackageLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateShippingPlanShippingPlanPackageLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateShippingPlanShippingPlanPackageSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    box_number = serializers.CharField(required=False, allow_null=True)  # 箱号
    line_items = CreateShippingPlanShippingPlanPackageLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细


class CreateShippingPlanShippingPlanPackageEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateShippingPlanShippingPlanPackageSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateShippingPlanShippingPlanPackageConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateShippingPlanShippingPlanPackageEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateShippingPlanShippingPlanSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    warehouse_note = serializers.CharField(required=False, allow_null=True)  # 仓库备注
    vendor_po_number = serializers.CharField(required=False, allow_null=True)  # 供应商采购单号
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    shipping_price = serializers.CharField(required=False, allow_null=True)  # 运费
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    warehouse = FulfillOrderWarehouse8cfcc986Serializer(required=False, allow_null=True)  # 仓库
    pdf_location = serializers.CharField(required=False, allow_null=True)  # PDF地址
    line_items = CreateShippingPlanShippingPlanLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    packages = CreateShippingPlanShippingPlanPackageConnectionSerializer(required=False, allow_null=True)  # 包裹
    pallets = ShippingPlanPalletConnectionSerializer(required=False, allow_null=True)  # 托盘
    origin_of_shipment = serializers.CharField(required=False, allow_null=True)  # 发货地
    tracking_numbers = ShippingPlanTrackingNumberConnectionSerializer(required=False, allow_null=True)  # 运单


class CreateShippingPlanResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipping_plan = CreateShippingPlanShippingPlanSerializer(required=False, allow_null=True)  # 按编号查询运输计划及明细、包裹、托盘和运单


class CreateShippingPlanPayloadSerializer(GatewayPayloadSerializer):
    shipping_plan_create = CreateShippingPlanResultSerializer(required=False, allow_null=True)  # 创建运输计划


class CreateShippingPlanResponseSerializer(GatewayResponseSerializer):
    data = CreateShippingPlanPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateShippingPlanResponse if pb else None

# endregion
