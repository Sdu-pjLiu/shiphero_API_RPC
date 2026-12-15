from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""LPN接口的强类型请求及返回。"""
import re

from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import PurchaseOrderTrackingNumberEdgeSerializer
from shiphero_service.serializers.serializer_order import (
    AddressSerializer,
    AssemblyComponentSerializer,
    AuthorizationSerializer,
    CaseSerializer,
    DangerousGoodsCodeSerializer,
    DimensionsSerializer,
    DynamicValueField,
    FbaInventorySerializer,
    FulfillOrderItemLocationSerializer,
    FulfillOrderLotSerializer,
    FulfillOrderProducta42d3204Serializer,
    FulfillOrderPurchaseOrderAttachmentSerializer,
    FulfillOrderPurchaseOrderLineItemSerializer,
    FulfillOrderWarehouseProductInboundSerializer,
    FulfilledOrderBoundaryItemLocationSerializer,
    FulfilledOrderBoundaryKitComponentSerializer,
    FulfilledOrderBoundaryLineItemSerializer,
    FulfilledOrderBoundaryLocationSerializer,
    FulfilledOrderBoundaryLotSerializer,
    FulfilledOrderBoundaryOrderSerializer,
    FulfilledOrderBoundaryProductSerializer,
    FulfilledOrderBoundaryReturnSerializer,
    FulfilledOrderBoundaryVendorSerializer,
    FulfilledOrderBoundaryWarehouseProductInboundSerializer,
    FulfilledOrderBoundaryWarehouseProductSerializer,
    FulfilledOrderBoundaryWarehouseSerializer,
    Int64Field,
    LabelResourceSerializer,
    LastMileLabelSerializer,
    LineItemSerialNumberSerializer,
    LocationTypeSerializer,
    MergedOrderSerializer,
    OrderAddressSerializer,
    OrderAttachmentQuerySpecConnectionSerializer,
    OrderAttachmentQuerySpecEdgeSerializer,
    OrderHoldsSerializer,
    OrderLineItemAllocationSerializer,
    OrderThirdPartyShipperSerializer,
    OrderWarehouseAllocationSerializer,
    PageInfoSerializer,
    ProductImageSerializer,
    ProductVendorSerializer,
    RMALabelSerializer,
    RMALabelTypeSerializer,
    ReturnAttachmentSerializer,
    ReturnExchangeItemSerializer,
    ReturnHistorySerializer,
    ShippedLineItemLotSerializer,
    ShippingLinesSerializer,
    StagedInventoryItemTypeSerializer,
    WholesaleShippingDetailsSerializer,
    pb,
)


# region 查询物流容器编号及关联信息


class ListLicensePlateNumbersRequestSerializer(MutationInput):
    ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # LPN 公开编号列表
    order_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 订单编号
    barcodes = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 条码列表
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    location_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 库位公开编号列表
    parent_lpn_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 父级 LPN 公开编号列表
    status = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 状态
    container_types = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 容器类型筛选列表
    skus = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 商品编码列表
    lot_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 批次公开编号列表
    item_bin_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 库存记录编号列表
    customer_account_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 客户账户编号列表
    created_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 创建起始时间
    created_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 创建结束时间
    updated_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 更新结束时间
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'created_from': 'ISODateTime', 'created_to': 'ISODateTime', 'updated_from': 'ISODateTime', 'updated_to': 'ISODateTime'}
    choices = {'status': ['UNUSED', 'INUSE', 'USED', 'DELETED'], 'container_types': ['BOX', 'PALLET', 'STAGING']}

    class Meta:
        proto_class = pb.ListLicensePlateNumbersRequest if pb else None


class ListLicensePlateNumbersAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class LpnBoundaryWarehouseSerializer(FulfilledOrderBoundaryWarehouseSerializer):
    """复用 FulfilledOrderBoundaryWarehouseSerializer 的同构字段。"""


class LpnBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class LpnBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class ListLicensePlateNumbersWarehouseProductInboundSerializer(FulfillOrderWarehouseProductInboundSerializer):
    """复用 FulfillOrderWarehouseProductInboundSerializer 的同构字段。"""


class ListLicensePlateNumbersWarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersWarehouseProductInboundSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LpnBoundaryWarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersWarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersItemLocationSerializer(FulfillOrderItemLocationSerializer):
    """复用 FulfillOrderItemLocationSerializer 的同构字段。"""


class ListLicensePlateNumbersItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LpnBoundaryItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersWarehouseProductSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = LpnBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = LpnBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = LpnBoundaryWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = LpnBoundaryItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class ListLicensePlateNumbersKitComponentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    product = LpnBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品


class ListLicensePlateNumbersProductSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = DangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = ListLicensePlateNumbersWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = ProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = ProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = LpnBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = AssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = CaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class ListLicensePlateNumbersProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersProductEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersWarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = ListLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = ListLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = ListLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = ListLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = ListLicensePlateNumbersProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class ListLicensePlateNumbersLocation3ff5773eSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称


class LpnBoundaryLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersLocation3ff5773eSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersPurchaseOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号


class LpnBoundaryPurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersPurchaseOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    locations = ListLicensePlateNumbersLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = ListLicensePlateNumbersPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class ListLicensePlateNumbersLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = LocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = ListLicensePlateNumbersProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = ListLicensePlateNumbersLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class LpnBoundaryLineItemSerializer(FulfilledOrderBoundaryLineItemSerializer):
    """复用 FulfilledOrderBoundaryLineItemSerializer 的同构字段。"""


class ListLicensePlateNumbersLineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LpnBoundaryLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListLicensePlateNumbersShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class LpnBoundaryShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class LpnBoundaryDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class LpnBoundaryLabelResourceSerializer(LabelResourceSerializer):
    """复用 LabelResourceSerializer 的同构字段。"""


class LpnBoundaryAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class LpnBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class LpnBoundaryShipmentLineItemConnectionSerializer(ListLicensePlateNumbersShipmentLineItemConnectionSerializer):
    """复用 ListLicensePlateNumbersShipmentLineItemConnectionSerializer 的同构字段。"""


class LpnBoundaryLastMileLabelSerializer(LastMileLabelSerializer):
    """复用 LastMileLabelSerializer 的同构字段。"""


class LpnBoundaryLineItemSerialNumberSerializer(LineItemSerialNumberSerializer):
    """复用 LineItemSerialNumberSerializer 的同构字段。"""


class ListLicensePlateNumbersShippingLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    box_id = serializers.CharField(required=False, allow_null=True)  # 箱ID
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    alternate_tracking_id = serializers.CharField(required=False, allow_null=True)  # 备用物流追踪ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    order_account_id = serializers.CharField(required=False, allow_null=True)  # 订单账号ID
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    device_id = serializers.CharField(required=False, allow_null=True)  # 设备ID
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    packing_slip = serializers.CharField(required=False, allow_null=True)  # 装箱单
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    carrier_account_id = serializers.CharField(required=False, allow_null=True)  # 承运商账号ID
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    dimensions = LpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = LpnBoundaryShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LpnBoundaryLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = LpnBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class ListLicensePlateNumbersProducta42d3204Serializer(FulfillOrderProducta42d3204Serializer):
    """复用 FulfillOrderProducta42d3204Serializer 的同构字段。"""


class ListLicensePlateNumbersProductEdgeb994eed9Serializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersProducta42d3204Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LpnBoundaryProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersProductEdgeb994eed9Serializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersWarehouse4526029bSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = LpnBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class ListLicensePlateNumbersShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = ListLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = ListLicensePlateNumbersShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ListLicensePlateNumbersShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库
    order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class ListLicensePlateNumbersReturnLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    restock = serializers.IntegerField(required=False, allow_null=True)  # 重新入库数量
    condition = serializers.CharField(required=False, allow_null=True)  # 商品状况
    is_component = serializers.BooleanField(required=False, allow_null=True)  # 是否组件
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    line_item = LpnBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = LpnBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = LpnBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库


class LpnBoundaryReturnExchangeItemSerializer(ReturnExchangeItemSerializer):
    """复用 ReturnExchangeItemSerializer 的同构字段。"""


class LpnBoundaryReturnSerializer(FulfilledOrderBoundaryReturnSerializer):
    """复用 FulfilledOrderBoundaryReturnSerializer 的同构字段。"""


class ListLicensePlateNumbersReturnExchangeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    exchange_order_id = serializers.CharField(required=False, allow_null=True)  # 换货订单ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    exchange_order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 换货订单
    exchange_items = LpnBoundaryReturnExchangeItemSerializer(many=True, required=False, allow_null=True)  # 换货明细
    original_return = LpnBoundaryReturnSerializer(required=False, allow_null=True)  # 原退货单


class ListLicensePlateNumbersReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    labels = RMALabelTypeSerializer(many=True, required=False, allow_null=True)  # 面单列表
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    dimensions = LpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = ListLicensePlateNumbersReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ListLicensePlateNumbersReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class ListLicensePlateNumbersOrderHistorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    information = serializers.CharField(required=False, allow_null=True)  # 操作信息
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单


class ListLicensePlateNumbersWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号


class LpnBoundaryWholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersWholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryWholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListLicensePlateNumbersWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    version = serializers.CharField(required=False, allow_null=True)  # 版本
    fulfillment_flow = serializers.CharField(required=False, allow_null=True)  # 履约流程
    shipping_option = serializers.CharField(required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位ID
    picking_flow = serializers.CharField(required=False, allow_null=True)  # 拣货流程
    outbound_progress = serializers.CharField(required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(required=False, allow_null=True)  # 提货日期
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    status_message = serializers.CharField(required=False, allow_null=True)  # 状态说明
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    preparation_date = serializers.CharField(required=False, allow_null=True)  # 备货日期
    is_packed_externally = serializers.BooleanField(required=False, allow_null=True)  # 是否外部打包
    packing_layout = DynamicValueField(required=False, allow_null=True)  # 装箱布局
    order_type = serializers.CharField(required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 是否需要GS1标签
    trading_partner_id = serializers.CharField(required=False, allow_null=True)  # 交易伙伴ID
    trading_partner_name = serializers.CharField(required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(required=False, allow_null=True)  # 门店编号
    store_address1 = serializers.CharField(required=False, allow_null=True)  # 门店地址
    store_city = serializers.CharField(required=False, allow_null=True)  # 门店城市
    store_country = serializers.CharField(required=False, allow_null=True)  # 门店国家
    store_state = serializers.CharField(required=False, allow_null=True)  # 门店州省
    store_zip = serializers.CharField(required=False, allow_null=True)  # 门店邮编
    distribution_center = serializers.CharField(required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(required=False, allow_null=True)  # 最早发货日期
    ship_no_later_than_date = serializers.CharField(required=False, allow_null=True)  # 最晚发货日期
    depositor_order_number = serializers.CharField(required=False, allow_null=True)  # 货主订单号
    department = serializers.CharField(required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(required=False, allow_null=True)  # 事业部
    service_level = serializers.CharField(required=False, allow_null=True)  # 服务等级
    internal_supplier_number = serializers.CharField(required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(required=False, allow_null=True)  # 报价单号
    sales_requirement_code = serializers.CharField(required=False, allow_null=True)  # 销售要求代码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考字段
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order = LpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = ListLicensePlateNumbersWholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class ListLicensePlateNumbersOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(required=False, allow_null=True)  # 下单时间
    total_tax = serializers.CharField(required=False, allow_null=True)  # 税额合计
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(required=False, allow_null=True)  # 折扣合计
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货面单
    custom_invoice_url = serializers.CharField(required=False, allow_null=True)  # 自定义发票地址
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = ShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = OrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = OrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = ListLicensePlateNumbersLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = ListLicensePlateNumbersShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListLicensePlateNumbersReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = OrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = OrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 要求签收
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 要求成人签收
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 是否含酒精
    expected_weight_in_oz = serializers.CharField(required=False, allow_null=True)  # 预计重量（盎司）
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 是否投保
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    has_dry_ice = serializers.BooleanField(required=False, allow_null=True)  # 是否含干冰
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆单
    hold_until_date = serializers.CharField(required=False, allow_null=True)  # 暂停截止日期
    incoterms = serializers.CharField(required=False, allow_null=True)  # 国际贸易术语
    tax_id = serializers.CharField(required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(required=False, allow_null=True)  # 税种
    dry_ice_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 干冰重量（磅）
    ftr_exemption = serializers.CharField(required=False, allow_null=True)  # 外贸申报豁免
    ftr_exemption_value = serializers.CharField(required=False, allow_null=True)  # 豁免值
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 是否商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(required=False, allow_null=True)  # 服务点ID
    partner_source_name = serializers.CharField(required=False, allow_null=True)  # 合作方来源名称
    order_history = ListLicensePlateNumbersOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = MergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = OrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = ListLicensePlateNumbersWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class OrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class OrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class LicensePlateNumberContainerTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    reusable = serializers.BooleanField(required=False, allow_null=True)  # 是否可重复使用
    can_be_parent = serializers.BooleanField(required=False, allow_null=True)  # 是否可作为父级容器
    can_be_child = serializers.BooleanField(required=False, allow_null=True)  # 是否可作为子级容器


class LpnBoundaryLicensePlateNumberV2Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    license_plate_number = serializers.CharField(required=False, allow_null=True)  # LPN 编码
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    parent_lpn_id = serializers.CharField(required=False, allow_null=True)  # 父 LPN 公开编号
    container_type_id = serializers.CharField(required=False, allow_null=True)  # 容器类型配置编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class ListLicensePlateNumbersLicensePlateNumberV2EdgeSerializer(proto_serializers.ProtoSerializer):
    node = LpnBoundaryLicensePlateNumberV2Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LpnBoundaryLicensePlateNumberV2ConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersLicensePlateNumberV2EdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersLot02400422Serializer(FulfillOrderLotSerializer):
    """复用 FulfillOrderLotSerializer 的同构字段。"""


class LpnBoundaryLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListLicensePlateNumbersLot02400422Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListLicensePlateNumbersLotConnection819315ddSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersLocationf475cb20Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = LocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = LpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = LpnBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = ListLicensePlateNumbersLotConnection819315ddSerializer(required=False, allow_null=True)  # 关联批次


class LicensePlateNumberLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    lpn_id = serializers.CharField(required=False, allow_null=True)  # 容器编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    lot_id = serializers.CharField(required=False, allow_null=True)  # 批次编号
    item_bin_id = serializers.CharField(required=False, allow_null=True)  # 库存记录编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    location = ListLicensePlateNumbersLocationf475cb20Serializer(required=False, allow_null=True)  # 库位名称
    lot = ListLicensePlateNumbersLotSerializer(required=False, allow_null=True)  # 批次


class LicensePlateNumberLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LicensePlateNumberLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LicensePlateNumberLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LicensePlateNumberLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class LicensePlateNumberV2Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    license_plate_number = serializers.CharField(required=False, allow_null=True)  # LPN 编码
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    parent_lpn_id = serializers.CharField(required=False, allow_null=True)  # 父 LPN 公开编号
    container_type_id = serializers.CharField(required=False, allow_null=True)  # 容器类型配置编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    warehouse = ListLicensePlateNumbersWarehouseSerializer(required=False, allow_null=True)  # 仓库
    location = ListLicensePlateNumbersLocationSerializer(required=False, allow_null=True)  # 库位名称
    orders = OrderConnectionSerializer(required=False, allow_null=True)  # 订单列表
    lpn_container_type = LicensePlateNumberContainerTypeSerializer(required=False, allow_null=True)  # LPN 容器类型定义
    parent = LpnBoundaryLicensePlateNumberV2Serializer(required=False, allow_null=True)  # 父容器信息
    nested_containers = LpnBoundaryLicensePlateNumberV2ConnectionSerializer(required=False, allow_null=True)  # 嵌套容器分页
    line_items = LicensePlateNumberLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细


class LicensePlateNumberV2EdgeSerializer(proto_serializers.ProtoSerializer):
    node = LicensePlateNumberV2Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LicensePlateNumberV2ConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LicensePlateNumberV2EdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLicensePlateNumbersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LicensePlateNumberV2ConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListLicensePlateNumbersPayloadSerializer(GatewayPayloadSerializer):
    license_plate_numbers = ListLicensePlateNumbersResultSerializer(required=False, allow_null=True)  # 查询物流容器编号及关联信息


class ListLicensePlateNumbersResponseSerializer(GatewayResponseSerializer):
    data = ListLicensePlateNumbersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListLicensePlateNumbersResponse if pb else None

# endregion


# region 创建物流容器编号

class CreateLicensePlateNumbersInputSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    container_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 容器类型
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    barcodes = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=False), required=False, allow_null=True)  # 条码列表
    mandatory = ('warehouse_id', 'container_type', 'quantity')

    def validate(self, attrs):
        """校验创建数量、容器类型及显式条码，账户内占用状态交由上游判断。"""
        attrs = super().validate(attrs)
        if not 1 <= attrs['quantity'] <= 1300:
            raise serializers.ValidationError({'quantity': '创建数量必须在 1 至 1300 之间'})
        if attrs['container_type'].upper() not in ('BOX', 'PALLET', 'STAGING'):
            raise serializers.ValidationError({'container_type': '仅支持 BOX、PALLET、STAGING'})
        barcodes = attrs.get('barcodes')
        if barcodes is not None:
            if len(barcodes) != attrs['quantity']:
                raise serializers.ValidationError({'barcodes': '条码数量必须与 quantity 相同'})
            if len({value.casefold() for value in barcodes}) != len(barcodes):
                raise serializers.ValidationError({'barcodes': '条码忽略大小写后不能重复'})
            for value in barcodes:
                if re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._/+\-]{0,21}', value) is None:
                    raise serializers.ValidationError({'barcodes': '条码最长 22 字符，须以字母或数字开头且仅含规定字符'})
        return attrs


class CreateLicensePlateNumbersRequestSerializer(MutationInput):
    data = CreateLicensePlateNumbersInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateLicensePlateNumbersRequest if pb else None


class CreateLicensePlateNumbersAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class CreateLicensePlateNumbersPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class CreateLicensePlateNumbersDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class CreateLicensePlateNumbersDangerousGoodsCodeSerializer(DangerousGoodsCodeSerializer):
    """复用 DangerousGoodsCodeSerializer 的同构字段。"""


class CreatedLpnBoundaryWarehouseSerializer(FulfilledOrderBoundaryWarehouseSerializer):
    """复用 FulfilledOrderBoundaryWarehouseSerializer 的同构字段。"""


class CreatedLpnBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class CreatedLpnBoundaryWarehouseProductInboundSerializer(FulfilledOrderBoundaryWarehouseProductInboundSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductInboundSerializer 的同构字段。"""


class CreateLicensePlateNumbersWarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryWarehouseProductInboundSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersWarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersWarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryItemLocationSerializer(FulfilledOrderBoundaryItemLocationSerializer):
    """复用 FulfilledOrderBoundaryItemLocationSerializer 的同构字段。"""


class CreateLicensePlateNumbersItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersWarehouseProductSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = CreatedLpnBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = CreatedLpnBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = CreateLicensePlateNumbersWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = CreateLicensePlateNumbersItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class CreateLicensePlateNumbersFbaInventorySerializer(FbaInventorySerializer):
    """复用 FbaInventorySerializer 的同构字段。"""


class CreateLicensePlateNumbersProductImageSerializer(ProductImageSerializer):
    """复用 ProductImageSerializer 的同构字段。"""


class CreateLicensePlateNumbersProductVendorSerializer(ProductVendorSerializer):
    """复用 ProductVendorSerializer 的同构字段。"""


class CreateLicensePlateNumbersAssemblyComponentSerializer(AssemblyComponentSerializer):
    """复用 AssemblyComponentSerializer 的同构字段。"""


class CreateLicensePlateNumbersCaseSerializer(CaseSerializer):
    """复用 CaseSerializer 的同构字段。"""


class CreateLicensePlateNumbersProductSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = CreateLicensePlateNumbersDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = CreateLicensePlateNumbersDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = CreateLicensePlateNumbersWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = CreateLicensePlateNumbersFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = CreateLicensePlateNumbersProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = CreateLicensePlateNumbersProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = CreatedLpnBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = CreateLicensePlateNumbersAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = CreateLicensePlateNumbersCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class CreateLicensePlateNumbersProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersProductEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersWarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = CreateLicensePlateNumbersProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class CreateLicensePlateNumbersLocationTypeSerializer(LocationTypeSerializer):
    """复用 LocationTypeSerializer 的同构字段。"""


class CreateLicensePlateNumbersWarehouseProducte17c3ccdSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库
    product = CreatedLpnBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = CreateLicensePlateNumbersWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = CreateLicensePlateNumbersItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class CreateLicensePlateNumbersProduct5c88f358Serializer(proto_serializers.ProtoSerializer):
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
    dimensions = CreateLicensePlateNumbersDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = CreateLicensePlateNumbersDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = CreateLicensePlateNumbersWarehouseProducte17c3ccdSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = CreateLicensePlateNumbersFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = CreateLicensePlateNumbersProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = CreateLicensePlateNumbersProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = CreatedLpnBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = CreateLicensePlateNumbersAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = CreateLicensePlateNumbersCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class CreateLicensePlateNumbersProductEdge5641a8c8Serializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersProduct5c88f358Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersProductConnectiona95c0e5bSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersProductEdge5641a8c8Serializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryLocationSerializer(FulfilledOrderBoundaryLocationSerializer):
    """复用 FulfilledOrderBoundaryLocationSerializer 的同构字段。"""


class CreateLicensePlateNumbersLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class CreateLicensePlateNumbersPurchaseOrderLineItemSerializer(FulfillOrderPurchaseOrderLineItemSerializer):
    """复用 FulfillOrderPurchaseOrderLineItemSerializer 的同构字段。"""


class CreateLicensePlateNumbersPurchaseOrderLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersPurchaseOrderLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreatedLpnBoundaryPurchaseOrderLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersPurchaseOrderLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersPurchaseOrderAttachmentSerializer(FulfillOrderPurchaseOrderAttachmentSerializer):
    """复用 FulfillOrderPurchaseOrderAttachmentSerializer 的同构字段。"""


class CreateLicensePlateNumbersPurchaseOrderAttachmentEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersPurchaseOrderAttachmentSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreatedLpnBoundaryPurchaseOrderAttachmentConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersPurchaseOrderAttachmentEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryVendorSerializer(FulfilledOrderBoundaryVendorSerializer):
    """复用 FulfilledOrderBoundaryVendorSerializer 的同构字段。"""


class CreatedLpnBoundaryPurchaseOrderTrackingNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderTrackingNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersPurchaseOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    po_date = serializers.CharField(required=False, allow_null=True)  # 采购日期
    date_closed = serializers.CharField(required=False, allow_null=True)  # 关闭日期
    arrived_at = serializers.CharField(required=False, allow_null=True)  # 到货时间
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    po_note = serializers.CharField(required=False, allow_null=True)  # 采购备注
    description = serializers.CharField(required=False, allow_null=True)  # 说明
    partner_order_number = serializers.CharField(required=False, allow_null=True)  # 合作方订单号
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    discount = serializers.CharField(required=False, allow_null=True)  # 折扣
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    tax = serializers.CharField(required=False, allow_null=True)  # 税额
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_price = serializers.CharField(required=False, allow_null=True)  # 运费
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    pdf = serializers.CharField(required=False, allow_null=True)  # PDF文件
    images = serializers.CharField(required=False, allow_null=True)  # 图片
    payment_method = serializers.CharField(required=False, allow_null=True)  # 支付方式
    payment_due_by = serializers.CharField(required=False, allow_null=True)  # 付款截止时间
    payment_note = serializers.CharField(required=False, allow_null=True)  # 付款备注
    locking = serializers.CharField(required=False, allow_null=True)  # 锁定状态
    locked_by_user_id = serializers.CharField(required=False, allow_null=True)  # 锁定人ID
    line_items = CreatedLpnBoundaryPurchaseOrderLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    attachments = CreatedLpnBoundaryPurchaseOrderAttachmentConnectionSerializer(required=False, allow_null=True)  # 附件
    vendor = CreatedLpnBoundaryVendorSerializer(required=False, allow_null=True)  # 供应商
    warehouse = CreatedLpnBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    origin_of_shipment = serializers.CharField(required=False, allow_null=True)  # 发货地
    tracking_numbers = CreatedLpnBoundaryPurchaseOrderTrackingNumberConnectionSerializer(required=False, allow_null=True)  # 运单
    ship_date = serializers.CharField(required=False, allow_null=True)  # 发货日期


class CreateLicensePlateNumbersPurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersPurchaseOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    locations = CreateLicensePlateNumbersLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = CreateLicensePlateNumbersPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class CreateLicensePlateNumbersLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreateLicensePlateNumbersPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = CreateLicensePlateNumbersLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = CreateLicensePlateNumbersDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = CreateLicensePlateNumbersProductConnectiona95c0e5bSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = CreateLicensePlateNumbersLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class CreateLicensePlateNumbersShippingLinesSerializer(ShippingLinesSerializer):
    """复用 ShippingLinesSerializer 的同构字段。"""


class CreateLicensePlateNumbersOrderAddressSerializer(OrderAddressSerializer):
    """复用 OrderAddressSerializer 的同构字段。"""


class CreateLicensePlateNumbersShippedLineItemLotSerializer(ShippedLineItemLotSerializer):
    """复用 ShippedLineItemLotSerializer 的同构字段。"""


class CreateLicensePlateNumbersLineItemSerialNumberSerializer(LineItemSerialNumberSerializer):
    """复用 LineItemSerialNumberSerializer 的同构字段。"""


class CreatedLpnBoundaryDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class CreatedLpnBoundaryDangerousGoodsCodeSerializer(DangerousGoodsCodeSerializer):
    """复用 DangerousGoodsCodeSerializer 的同构字段。"""


class CreatedLpnBoundaryWarehouseProductSerializer(FulfilledOrderBoundaryWarehouseProductSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductSerializer 的同构字段。"""


class CreatedLpnBoundaryFbaInventorySerializer(FbaInventorySerializer):
    """复用 FbaInventorySerializer 的同构字段。"""


class CreatedLpnBoundaryProductImageSerializer(ProductImageSerializer):
    """复用 ProductImageSerializer 的同构字段。"""


class CreatedLpnBoundaryProductVendorSerializer(ProductVendorSerializer):
    """复用 ProductVendorSerializer 的同构字段。"""


class CreatedLpnBoundaryKitComponentSerializer(FulfilledOrderBoundaryKitComponentSerializer):
    """复用 FulfilledOrderBoundaryKitComponentSerializer 的同构字段。"""


class CreatedLpnBoundaryAssemblyComponentSerializer(AssemblyComponentSerializer):
    """复用 AssemblyComponentSerializer 的同构字段。"""


class CreatedLpnBoundaryCaseSerializer(CaseSerializer):
    """复用 CaseSerializer 的同构字段。"""


class CreateLicensePlateNumbersProduct184bf4b7Serializer(proto_serializers.ProtoSerializer):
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
    dimensions = CreatedLpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = CreatedLpnBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = CreatedLpnBoundaryWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = CreatedLpnBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = CreatedLpnBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = CreatedLpnBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = CreatedLpnBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = CreatedLpnBoundaryKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = CreatedLpnBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = CreatedLpnBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class CreatedLpnBoundaryLineItemSerializer(FulfilledOrderBoundaryLineItemSerializer):
    """复用 FulfilledOrderBoundaryLineItemSerializer 的同构字段。"""


class CreateLicensePlateNumbersTotePickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    current = serializers.IntegerField(required=False, allow_null=True)  # 当前值
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    line_item = CreatedLpnBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = CreatedLpnBoundaryLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class CreateLicensePlateNumbersLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数量
    quantity_shipped = serializers.IntegerField(required=False, allow_null=True)  # 已发货数量
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    quantity_allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    backorder_quantity = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补数量
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 是否可退货
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipped_line_item_lots = CreateLicensePlateNumbersShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = CreateLicensePlateNumbersLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = CreateLicensePlateNumbersProduct184bf4b7Serializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = CreatedLpnBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = CreateLicensePlateNumbersTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class CreateLicensePlateNumbersLineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class CreateLicensePlateNumbersAuthorizationSerializer(AuthorizationSerializer):
    """复用 AuthorizationSerializer 的同构字段。"""


class CreateLicensePlateNumbersOrderHoldsSerializer(OrderHoldsSerializer):
    """复用 OrderHoldsSerializer 的同构字段。"""


class CreatedLpnBoundaryLotSerializer(FulfilledOrderBoundaryLotSerializer):
    """复用 FulfilledOrderBoundaryLotSerializer 的同构字段。"""


class CreatedLpnBoundaryShippedLineItemLotSerializer(ShippedLineItemLotSerializer):
    """复用 ShippedLineItemLotSerializer 的同构字段。"""


class CreateLicensePlateNumbersShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = CreatedLpnBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    lot = CreatedLpnBoundaryLotSerializer(required=False, allow_null=True)  # 批次
    lots = CreatedLpnBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class CreateLicensePlateNumbersShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class CreatedLpnBoundaryShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class CreateLicensePlateNumbersShipmentLineItemEdge6e71b463Serializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersShipmentLineItemConnection717f06ccSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersShipmentLineItemEdge6e71b463Serializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersShippingLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    box_id = serializers.CharField(required=False, allow_null=True)  # 箱ID
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    alternate_tracking_id = serializers.CharField(required=False, allow_null=True)  # 备用物流追踪ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    order_account_id = serializers.CharField(required=False, allow_null=True)  # 订单账号ID
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    device_id = serializers.CharField(required=False, allow_null=True)  # 设备ID
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    packing_slip = serializers.CharField(required=False, allow_null=True)  # 装箱单
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    carrier_account_id = serializers.CharField(required=False, allow_null=True)  # 承运商账号ID
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    dimensions = CreatedLpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 地址
    order = CreatedLpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = CreateLicensePlateNumbersShipmentLineItemConnection717f06ccSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LpnBoundaryLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = CreateLicensePlateNumbersLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class CreateLicensePlateNumbersProductEdged469495fSerializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersProductConnection66c8029bSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersProductEdged469495fSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersWarehouse1ba27625Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = CreateLicensePlateNumbersProductConnection66c8029bSerializer(required=False, allow_null=True)  # 仓库商品分页


class CreateLicensePlateNumbersShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = CreateLicensePlateNumbersShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = CreateLicensePlateNumbersShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = CreateLicensePlateNumbersWarehouse1ba27625Serializer(required=False, allow_null=True)  # 仓库
    order = CreatedLpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class CreateLicensePlateNumbersReturnLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    restock = serializers.IntegerField(required=False, allow_null=True)  # 重新入库数量
    condition = serializers.CharField(required=False, allow_null=True)  # 商品状况
    is_component = serializers.BooleanField(required=False, allow_null=True)  # 是否组件
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    line_item = CreateLicensePlateNumbersLineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = ListLicensePlateNumbersProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库


class CreateLicensePlateNumbersReturnHistorySerializer(ReturnHistorySerializer):
    """复用 ReturnHistorySerializer 的同构字段。"""


class CreateLicensePlateNumbersReturnAttachmentSerializer(ReturnAttachmentSerializer):
    """复用 ReturnAttachmentSerializer 的同构字段。"""


class CreateLicensePlateNumbersReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    labels = RMALabelTypeSerializer(many=True, required=False, allow_null=True)  # 面单列表
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    dimensions = CreatedLpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = CreateLicensePlateNumbersAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = CreateLicensePlateNumbersReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = CreatedLpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ListLicensePlateNumbersReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = CreateLicensePlateNumbersReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = CreateLicensePlateNumbersReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class CreateLicensePlateNumbersOrderLineItemAllocationSerializer(OrderLineItemAllocationSerializer):
    """复用 OrderLineItemAllocationSerializer 的同构字段。"""


class CreateLicensePlateNumbersOrderWarehouseAllocationSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    allocated_at = serializers.CharField(required=False, allow_null=True)  # 分配时间
    allocation_reference = serializers.CharField(required=False, allow_null=True)  # 分配参考号
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    line_items = CreateLicensePlateNumbersOrderLineItemAllocationSerializer(many=True, required=False, allow_null=True)  # 采购明细
    is_locked = serializers.BooleanField(required=False, allow_null=True)  # 是否锁定


class CreateLicensePlateNumbersOrderThirdPartyShipperSerializer(OrderThirdPartyShipperSerializer):
    """复用 OrderThirdPartyShipperSerializer 的同构字段。"""


class CreateLicensePlateNumbersMergedOrderSerializer(MergedOrderSerializer):
    """复用 MergedOrderSerializer 的同构字段。"""


class CreateLicensePlateNumbersOrderAttachmentQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderAttachmentQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class CreatedLpnBoundaryStagedInventoryItemTypeSerializer(StagedInventoryItemTypeSerializer):
    """复用 StagedInventoryItemTypeSerializer 的同构字段。"""


class CreateLicensePlateNumbersWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item = CreatedLpnBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = CreatedLpnBoundaryStagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class CreateLicensePlateNumbersWholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersWholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersWholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class CreateLicensePlateNumbersWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    version = serializers.CharField(required=False, allow_null=True)  # 版本
    fulfillment_flow = serializers.CharField(required=False, allow_null=True)  # 履约流程
    shipping_option = serializers.CharField(required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位ID
    picking_flow = serializers.CharField(required=False, allow_null=True)  # 拣货流程
    outbound_progress = serializers.CharField(required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(required=False, allow_null=True)  # 提货日期
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    status_message = serializers.CharField(required=False, allow_null=True)  # 状态说明
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    preparation_date = serializers.CharField(required=False, allow_null=True)  # 备货日期
    is_packed_externally = serializers.BooleanField(required=False, allow_null=True)  # 是否外部打包
    packing_layout = DynamicValueField(required=False, allow_null=True)  # 装箱布局
    order_type = serializers.CharField(required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 是否需要GS1标签
    trading_partner_id = serializers.CharField(required=False, allow_null=True)  # 交易伙伴ID
    trading_partner_name = serializers.CharField(required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(required=False, allow_null=True)  # 门店编号
    store_address1 = serializers.CharField(required=False, allow_null=True)  # 门店地址
    store_city = serializers.CharField(required=False, allow_null=True)  # 门店城市
    store_country = serializers.CharField(required=False, allow_null=True)  # 门店国家
    store_state = serializers.CharField(required=False, allow_null=True)  # 门店州省
    store_zip = serializers.CharField(required=False, allow_null=True)  # 门店邮编
    distribution_center = serializers.CharField(required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(required=False, allow_null=True)  # 最早发货日期
    ship_no_later_than_date = serializers.CharField(required=False, allow_null=True)  # 最晚发货日期
    depositor_order_number = serializers.CharField(required=False, allow_null=True)  # 货主订单号
    department = serializers.CharField(required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(required=False, allow_null=True)  # 事业部
    service_level = serializers.CharField(required=False, allow_null=True)  # 服务等级
    internal_supplier_number = serializers.CharField(required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(required=False, allow_null=True)  # 报价单号
    sales_requirement_code = serializers.CharField(required=False, allow_null=True)  # 销售要求代码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考字段
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order = CreatedLpnBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = CreateLicensePlateNumbersWholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class CreateLicensePlateNumbersOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(required=False, allow_null=True)  # 下单时间
    total_tax = serializers.CharField(required=False, allow_null=True)  # 税额合计
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(required=False, allow_null=True)  # 折扣合计
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货面单
    custom_invoice_url = serializers.CharField(required=False, allow_null=True)  # 自定义发票地址
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = CreateLicensePlateNumbersShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = CreateLicensePlateNumbersOrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = CreateLicensePlateNumbersOrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = CreateLicensePlateNumbersLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = CreateLicensePlateNumbersAuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = CreateLicensePlateNumbersOrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = CreateLicensePlateNumbersShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = CreateLicensePlateNumbersReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = CreateLicensePlateNumbersOrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = CreateLicensePlateNumbersOrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 要求签收
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 要求成人签收
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 是否含酒精
    expected_weight_in_oz = serializers.CharField(required=False, allow_null=True)  # 预计重量（盎司）
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 是否投保
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    has_dry_ice = serializers.BooleanField(required=False, allow_null=True)  # 是否含干冰
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆单
    hold_until_date = serializers.CharField(required=False, allow_null=True)  # 暂停截止日期
    incoterms = serializers.CharField(required=False, allow_null=True)  # 国际贸易术语
    tax_id = serializers.CharField(required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(required=False, allow_null=True)  # 税种
    dry_ice_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 干冰重量（磅）
    ftr_exemption = serializers.CharField(required=False, allow_null=True)  # 外贸申报豁免
    ftr_exemption_value = serializers.CharField(required=False, allow_null=True)  # 豁免值
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 是否商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(required=False, allow_null=True)  # 服务点ID
    partner_source_name = serializers.CharField(required=False, allow_null=True)  # 合作方来源名称
    order_history = ListLicensePlateNumbersOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = CreateLicensePlateNumbersMergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = CreateLicensePlateNumbersOrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = CreateLicensePlateNumbersWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class CreateLicensePlateNumbersOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class CreatedLpnBoundaryLicensePlateNumberV2Serializer(LpnBoundaryLicensePlateNumberV2Serializer):
    """复用 LpnBoundaryLicensePlateNumberV2Serializer 的同构字段。"""


class CreateLicensePlateNumbersProductEdgefdf2ec9eSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersProduct184bf4b7Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersProductConnectiona400deecSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersProductEdgefdf2ec9eSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreatedLpnBoundaryPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLot18f6e532Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    locations = CreatedLpnBoundaryLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = CreatedLpnBoundaryPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class CreateLicensePlateNumbersLotEdgeb5ba04d7Serializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersLot18f6e532Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLotConnection8b64e04dSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLotEdgeb5ba04d7Serializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLocation1c53eaedSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = CreateLicensePlateNumbersLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = CreatedLpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = CreateLicensePlateNumbersProductConnectiona400deecSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = CreateLicensePlateNumbersLotConnection8b64e04dSerializer(required=False, allow_null=True)  # 关联批次


class CreatedLpnBoundaryLocationTypeSerializer(LocationTypeSerializer):
    """复用 LocationTypeSerializer 的同构字段。"""


class CreatedLpnBoundaryProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersProductEdgeb994eed9Serializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLotEdgee01385baSerializer(proto_serializers.ProtoSerializer):
    node = CreatedLpnBoundaryLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreatedLpnBoundaryLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLotEdgee01385baSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLocation45eb395eSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = CreatedLpnBoundaryLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = CreatedLpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = CreatedLpnBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = CreatedLpnBoundaryLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class CreateLicensePlateNumbersLocationEdge53678bddSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersLocation45eb395eSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLocationConnection8c9a0f5cSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLocationEdge53678bddSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLot330bfa42Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    locations = CreateLicensePlateNumbersLocationConnection8c9a0f5cSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = CreateLicensePlateNumbersPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class CreateLicensePlateNumbersLicensePlateNumberLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    lpn_id = serializers.CharField(required=False, allow_null=True)  # 容器编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    lot_id = serializers.CharField(required=False, allow_null=True)  # 批次编号
    item_bin_id = serializers.CharField(required=False, allow_null=True)  # 库存记录编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    location = CreateLicensePlateNumbersLocation1c53eaedSerializer(required=False, allow_null=True)  # 库位名称
    lot = CreateLicensePlateNumbersLot330bfa42Serializer(required=False, allow_null=True)  # 批次


class CreateLicensePlateNumbersLicensePlateNumberLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CreateLicensePlateNumbersLicensePlateNumberLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CreateLicensePlateNumbersLicensePlateNumberLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = CreatedLpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CreateLicensePlateNumbersLicensePlateNumberLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class CreateLicensePlateNumbersLicensePlateNumberV2Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    license_plate_number = serializers.CharField(required=False, allow_null=True)  # LPN 编码
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    parent_lpn_id = serializers.CharField(required=False, allow_null=True)  # 父 LPN 公开编号
    container_type_id = serializers.CharField(required=False, allow_null=True)  # 容器类型配置编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    warehouse = CreateLicensePlateNumbersWarehouseSerializer(required=False, allow_null=True)  # 仓库
    location = CreateLicensePlateNumbersLocationSerializer(required=False, allow_null=True)  # 库位名称
    orders = CreateLicensePlateNumbersOrderConnectionSerializer(required=False, allow_null=True)  # 订单列表
    lpn_container_type = LicensePlateNumberContainerTypeSerializer(required=False, allow_null=True)  # LPN 容器类型定义
    parent = CreatedLpnBoundaryLicensePlateNumberV2Serializer(required=False, allow_null=True)  # 父容器信息
    nested_containers = LpnBoundaryLicensePlateNumberV2ConnectionSerializer(required=False, allow_null=True)  # 嵌套容器分页
    line_items = CreateLicensePlateNumbersLicensePlateNumberLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细


class CreateLicensePlateNumbersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    license_plate_numbers = CreateLicensePlateNumbersLicensePlateNumberV2Serializer(many=True, required=False, allow_null=True)  # 查询物流容器编号及关联信息


class CreateLicensePlateNumbersPayloadSerializer(GatewayPayloadSerializer):
    license_plate_numbers_create = CreateLicensePlateNumbersResultSerializer(required=False, allow_null=True)  # 创建物流容器编号


class CreateLicensePlateNumbersResponseSerializer(GatewayResponseSerializer):
    data = CreateLicensePlateNumbersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateLicensePlateNumbersResponse if pb else None

# endregion


# region 移动 LPN 对应物流单元

class MoveLicensePlateNumbersInputSerializer(MutationInput):
    lpn_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=False), required=False, allow_null=True)  # LPN 公开编号列表
    destination_location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标库位编号
    destination_lpn_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标父容器编号
    mandatory = ('lpn_ids',)

    def validate(self, attrs):
        """校验最大移动数量及目标条件，不读取或推断目标 LPN 的当前状态。"""
        attrs = super().validate(attrs)
        if len(attrs['lpn_ids']) > 1000:
            raise serializers.ValidationError({'lpn_ids': '一次最多移动 1000 个 LPN'})
        if not attrs.get('destination_lpn_id') and not attrs.get('destination_location_id'):
            raise serializers.ValidationError({'destination_location_id': '未提供目标 LPN 时须提供目标库位'})
        return attrs


class MoveLicensePlateNumbersRequestSerializer(MutationInput):
    data = MoveLicensePlateNumbersInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.MoveLicensePlateNumbersRequest if pb else None


class MoveLicensePlateNumbersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    license_plate_numbers = CreateLicensePlateNumbersLicensePlateNumberV2Serializer(many=True, required=False, allow_null=True)  # 查询物流容器编号及关联信息


class MoveLicensePlateNumbersPayloadSerializer(GatewayPayloadSerializer):
    license_plate_numbers_move = MoveLicensePlateNumbersResultSerializer(required=False, allow_null=True)  # 移动 LPN 对应物流单元


class MoveLicensePlateNumbersResponseSerializer(GatewayResponseSerializer):
    data = MoveLicensePlateNumbersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.MoveLicensePlateNumbersResponse if pb else None

# endregion
