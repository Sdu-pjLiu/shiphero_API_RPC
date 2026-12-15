from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""周转箱接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_container import (
    ContainersBoundaryAddressSerializer,
    ContainersBoundaryAuthorizationSerializer,
    ContainersBoundaryDimensionsSerializer,
    ContainersBoundaryMergedOrderSerializer,
    ContainersBoundaryOrderAddressSerializer,
    ContainersBoundaryOrderAttachmentQuerySpecConnectionSerializer,
    ContainersBoundaryOrderHoldsSerializer,
    ContainersBoundaryOrderThirdPartyShipperSerializer,
    ContainersBoundaryOrderWarehouseAllocationSerializer,
    ContainersBoundaryPageInfoSerializer,
    ContainersBoundaryReturnAttachmentSerializer,
    ContainersBoundaryReturnHistorySerializer,
    ContainersBoundaryShippingLinesSerializer,
)
from shiphero_service.serializers.serializer_labor import (
    ListPacksPerDayLineItem7e5d806fSerializer,
    ListPacksPerDayLotSerializer,
    ListPacksPerDayOrder4fa34c3fSerializer,
    ListPacksPerDayProductConnectionSerializer,
    ListPacksPerDayShipmentLineItemConnectionSerializer,
    ListPacksPerDayWarehouse1ba27625Serializer,
    ListPacksPerDayWarehouseSerializer,
    ListPicksPerDayItemLocationConnectionSerializer,
    ListPicksPerDayProductSerializer,
    ListPicksPerDayWarehouseProductInboundConnectionSerializer,
    PacksBoundaryAssemblyComponentSerializer,
    PacksBoundaryCaseSerializer,
    PacksBoundaryDangerousGoodsCodeSerializer,
    PacksBoundaryFbaInventorySerializer,
    PacksBoundaryLineItemSerialNumberSerializer,
    PacksBoundaryLocationConnectionSerializer,
    PacksBoundaryProductImageSerializer,
    PacksBoundaryProductVendorSerializer,
    PacksBoundaryShippedLineItemLotSerializer,
    PacksBoundaryStagedInventoryItemTypeSerializer,
)
from shiphero_service.serializers.serializer_lpn import (
    ListLicensePlateNumbersKitComponentSerializer,
    ListLicensePlateNumbersLocationf475cb20Serializer,
    ListLicensePlateNumbersLotSerializer,
    ListLicensePlateNumbersOrderHistorySerializer,
    ListLicensePlateNumbersReturnExchangeSerializer,
    ListLicensePlateNumbersWarehouseSerializer,
    LpnBoundaryLabelResourceSerializer,
    LpnBoundaryLastMileLabelSerializer,
)
from shiphero_service.serializers.serializer_order import (
    DynamicValueField,
    FulfilledOrderBoundaryLineItemSerializer,
    FulfilledOrderBoundaryLocationSerializer,
    FulfilledOrderBoundaryLotSerializer,
    FulfilledOrderBoundaryOrderSerializer,
    FulfilledOrderBoundaryProductSerializer,
    FulfilledOrderBoundaryPurchaseOrderSerializer,
    FulfilledOrderBoundaryTotePickSerializer,
    FulfilledOrderBoundaryWarehouseProductSerializer,
    FulfilledOrderBoundaryWarehouseSerializer,
    Int64Field,
    LocationTypeSerializer,
    PageInfoSerializer,
    RMALabelSerializer,
    RMALabelTypeSerializer,
    WarehouseProductInboundConnectionSerializer,
    WholesaleShippingDetailsSerializer,
    pb,
)


# region 查询指定周转箱


class GetToteRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.GetToteRequest if pb else None


class ToteBoundaryWarehouseSerializer(FulfilledOrderBoundaryWarehouseSerializer):
    """复用 FulfilledOrderBoundaryWarehouseSerializer 的同构字段。"""


class ToteBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class GetToteWarehouseProductSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = ToteBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = ToteBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = ListPicksPerDayWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = ListPicksPerDayItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class GetToteProductSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = GetToteWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = PacksBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = PacksBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = PacksBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = ToteBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = PacksBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = PacksBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class GetToteProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteProductEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class GetToteWarehouseSerializer(proto_serializers.ProtoSerializer):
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
    address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = GetToteProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class ToteBoundaryLineItemSerializer(FulfilledOrderBoundaryLineItemSerializer):
    """复用 FulfilledOrderBoundaryLineItemSerializer 的同构字段。"""


class GetToteTotePickSerializer(proto_serializers.ProtoSerializer):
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
    line_item = ToteBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = ListLicensePlateNumbersLocationf475cb20Serializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class GetToteLineItemSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = ListPicksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = GetToteTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class GetToteLineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class GetToteShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = ListPacksPerDayLineItem7e5d806fSerializer(required=False, allow_null=True)  # 订单明细
    lot = ListLicensePlateNumbersLotSerializer(required=False, allow_null=True)  # 批次
    lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class GetToteShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ToteBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class GetToteShippingLabelSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = ToteBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ListPacksPerDayShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LpnBoundaryLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class GetToteShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = GetToteShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = GetToteShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListLicensePlateNumbersWarehouseSerializer(required=False, allow_null=True)  # 仓库
    order = ToteBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class GetToteReturnLineItemSerializer(proto_serializers.ProtoSerializer):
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
    line_item = GetToteLineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = ListPicksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = ListPacksPerDayWarehouseSerializer(required=False, allow_null=True)  # 仓库


class GetToteReturnSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = GetToteReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = ToteBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ListLicensePlateNumbersReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ContainersBoundaryReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ContainersBoundaryReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class GetToteWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item = ListPacksPerDayLineItem7e5d806fSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = PacksBoundaryStagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class GetToteWholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteWholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteWholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class GetToteWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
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
    order = ToteBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = GetToteWholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class GetToteOrderSerializer(proto_serializers.ProtoSerializer):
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
    shipping_lines = ContainersBoundaryShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = ContainersBoundaryOrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = ContainersBoundaryOrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = GetToteLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = ContainersBoundaryAuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = ContainersBoundaryOrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = GetToteShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = GetToteReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = ContainersBoundaryOrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = ContainersBoundaryOrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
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
    merged_orders = ContainersBoundaryMergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = ContainersBoundaryOrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = GetToteWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class ToteBoundaryLocationSerializer(FulfilledOrderBoundaryLocationSerializer):
    """复用 FulfilledOrderBoundaryLocationSerializer 的同构字段。"""


class ToteBoundaryLocationTypeSerializer(LocationTypeSerializer):
    """复用 LocationTypeSerializer 的同构字段。"""


class ToteBoundaryLotSerializer(FulfilledOrderBoundaryLotSerializer):
    """复用 FulfilledOrderBoundaryLotSerializer 的同构字段。"""


class ToteBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class GetToteLicensePlateNumberSerializer(proto_serializers.ProtoSerializer):
    lpn_id = serializers.CharField(required=False, allow_null=True)  # 容器编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class GetToteLicensePlateNumberEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteLicensePlateNumberSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ToteBoundaryLicensePlateNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteLicensePlateNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ToteBoundaryWarehouseProductSerializer(FulfilledOrderBoundaryWarehouseProductSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductSerializer 的同构字段。"""


class GetToteItemLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    loose_quantity = serializers.IntegerField(required=False, allow_null=True)  # 散件数量
    allocated_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    location = ToteBoundaryLocationSerializer(required=False, allow_null=True)  # 库位名称
    location_type = ToteBoundaryLocationTypeSerializer(required=False, allow_null=True)  # 库位类型
    expiration_lot = ToteBoundaryLotSerializer(required=False, allow_null=True)  # 效期批次
    lpns = ToteBoundaryLicensePlateNumberConnectionSerializer(required=False, allow_null=True)  # 容器码列表
    product = ToteBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse_product = ToteBoundaryWarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class GetToteItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class GetToteWarehouseProduct6226f4f3Serializer(proto_serializers.ProtoSerializer):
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
    warehouse = ListPacksPerDayWarehouse1ba27625Serializer(required=False, allow_null=True)  # 仓库
    product = ToteBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = WarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = GetToteItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class GetToteProduct1bbb4370Serializer(proto_serializers.ProtoSerializer):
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
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = GetToteWarehouseProduct6226f4f3Serializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = PacksBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = PacksBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = PacksBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = ToteBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = PacksBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = PacksBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class ToteBoundaryTotePickSerializer(FulfilledOrderBoundaryTotePickSerializer):
    """复用 FulfilledOrderBoundaryTotePickSerializer 的同构字段。"""


class GetToteLineItem34e98f5eSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = GetToteProduct1bbb4370Serializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = ToteBoundaryTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class GetToteProductEdge5641a8c8Serializer(proto_serializers.ProtoSerializer):
    node = ListPicksPerDayProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteProductConnectiona95c0e5bSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteProductEdge5641a8c8Serializer(many=True, required=False, allow_null=True)  # 分页明细


class ToteBoundaryPurchaseOrderSerializer(FulfilledOrderBoundaryPurchaseOrderSerializer):
    """复用 FulfilledOrderBoundaryPurchaseOrderSerializer 的同构字段。"""


class GetTotePurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ToteBoundaryPurchaseOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetTotePurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetTotePurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class GetToteLotSerializer(proto_serializers.ProtoSerializer):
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
    locations = PacksBoundaryLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = GetTotePurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class GetToteLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetToteLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class GetToteLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = GetToteLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class GetToteLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = ToteBoundaryLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = GetToteProductConnectiona95c0e5bSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = GetToteLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class GetToteTotePick0b05bc06Serializer(proto_serializers.ProtoSerializer):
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
    line_item = GetToteLineItem34e98f5eSerializer(required=False, allow_null=True)  # 订单明细
    location = GetToteLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class ToteSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    barcode_pdf = serializers.CharField(required=False, allow_null=True)  # 条码 PDF 地址
    barcode_image = serializers.CharField(required=False, allow_null=True)  # 条码图片地址
    color = serializers.CharField(required=False, allow_null=True)  # 周转箱颜色
    color_name = serializers.CharField(required=False, allow_null=True)  # 颜色名称
    is_shipping_box = serializers.BooleanField(required=False, allow_null=True)  # 是否用作运输包装箱
    last_activity = serializers.CharField(required=False, allow_null=True)  # 最后活动时间
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    warehouse = GetToteWarehouseSerializer(required=False, allow_null=True)  # 仓库
    orders = GetToteOrderSerializer(many=True, required=False, allow_null=True)  # 订单列表
    picks = GetToteTotePick0b05bc06Serializer(many=True, required=False, allow_null=True)  # 拣货记录
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class GetToteResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ToteSerializer(required=False, allow_null=True)  # 业务数据


class GetTotePayloadSerializer(GatewayPayloadSerializer):
    tote = GetToteResultSerializer(required=False, allow_null=True)  # 查询指定周转箱


class GetToteResponseSerializer(GatewayResponseSerializer):
    data = GetTotePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetToteResponse if pb else None

# endregion


# region 查询周转箱历史记录

class ListToteHistoryRequestSerializer(MutationInput):
    tote_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱名称
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.ListToteHistoryRequest if pb else None


class ToteHistorySerializer(proto_serializers.ProtoSerializer):
    tote_name = serializers.CharField(required=False, allow_null=True)  # 周转箱名称
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    action = serializers.CharField(required=False, allow_null=True)  # 库存操作
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class ToteHistoryEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ToteHistorySerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ToteHistoryConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ToteHistoryEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListToteHistoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ToteHistoryConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListToteHistoryPayloadSerializer(GatewayPayloadSerializer):
    tote_history = ListToteHistoryResultSerializer(required=False, allow_null=True)  # 查询周转箱历史记录


class ListToteHistoryResponseSerializer(GatewayResponseSerializer):
    data = ListToteHistoryPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListToteHistoryResponse if pb else None

# endregion


# region 查询周转箱列表

class ListTotesRequestSerializer(MutationInput):
    search = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称或邮箱搜索
    status = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 状态
    status_not_in = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 排除的状态列表
    warehouse_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 仓库编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.ListTotesRequest if pb else None


class TotesBoundaryTotePickSerializer(FulfilledOrderBoundaryTotePickSerializer):
    """复用 FulfilledOrderBoundaryTotePickSerializer 的同构字段。"""


class ListTotesLineItemSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = ListPicksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = TotesBoundaryTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class ListTotesLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListTotesLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListTotesLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListTotesLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = ToteBoundaryLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = ListPacksPerDayProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = ListTotesLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class ListTotesTotePickSerializer(proto_serializers.ProtoSerializer):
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
    line_item = ListTotesLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = ListTotesLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class ListTotesToteSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    barcode_pdf = serializers.CharField(required=False, allow_null=True)  # 条码 PDF 地址
    barcode_image = serializers.CharField(required=False, allow_null=True)  # 条码图片地址
    color = serializers.CharField(required=False, allow_null=True)  # 周转箱颜色
    color_name = serializers.CharField(required=False, allow_null=True)  # 颜色名称
    is_shipping_box = serializers.BooleanField(required=False, allow_null=True)  # 是否用作运输包装箱
    last_activity = serializers.CharField(required=False, allow_null=True)  # 最后活动时间
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    warehouse = ListLicensePlateNumbersWarehouseSerializer(required=False, allow_null=True)  # 仓库
    orders = ListPacksPerDayOrder4fa34c3fSerializer(many=True, required=False, allow_null=True)  # 订单列表
    picks = ListTotesTotePickSerializer(many=True, required=False, allow_null=True)  # 拣货记录
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class ToteEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListTotesToteSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ToteConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ToteBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ToteEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListTotesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ToteConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListTotesPayloadSerializer(GatewayPayloadSerializer):
    totes = ListTotesResultSerializer(required=False, allow_null=True)  # 查询周转箱列表


class ListTotesResponseSerializer(GatewayResponseSerializer):
    data = ListTotesPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListTotesResponse if pb else None

# endregion


# region 清空周转箱（与 tote_clear 功能相同）

class ClearToteInputSerializer(MutationInput):
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    return_inventory = serializers.BooleanField(required=False, allow_null=True)  # 是否重新计算库存
    mandatory = ('tote_id',)


class ClearToteRequestSerializer(MutationInput):
    data = ClearToteInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.ClearToteRequest if pb else None


class ClearToteResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class ClearTotePayloadSerializer(GatewayPayloadSerializer):
    clear_tote = ClearToteResultSerializer(required=False, allow_null=True)  # 清空周转箱（与 tote_clear 功能相同）


class ClearToteResponseSerializer(GatewayResponseSerializer):
    data = ClearTotePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ClearToteResponse if pb else None

# endregion


# region 清空周转箱

class ClearToteContentsRequestSerializer(MutationInput):
    data = ClearToteInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.ClearToteContentsRequest if pb else None


class ClearToteContentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class ClearToteContentsPayloadSerializer(GatewayPayloadSerializer):
    tote_clear = ClearToteContentsResultSerializer(required=False, allow_null=True)  # 清空周转箱


class ClearToteContentsResponseSerializer(GatewayResponseSerializer):
    data = ClearToteContentsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ClearToteContentsResponse if pb else None

# endregion


# region 创建周转箱

class CreateToteInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    print_barcodes = serializers.BooleanField(required=False, allow_null=True)  # 是否生成条码 PDF
    is_shipping_box = serializers.BooleanField(required=False, allow_null=True)  # 是否用作运输包装箱
    mandatory = ('warehouse_id',)


class CreateToteRequestSerializer(MutationInput):
    data = CreateToteInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateToteRequest if pb else None


class CreateToteResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    tote = ToteSerializer(required=False, allow_null=True)  # 查询指定周转箱
    url = serializers.CharField(required=False, allow_null=True)  # 链接


class CreateTotePayloadSerializer(GatewayPayloadSerializer):
    tote_create = CreateToteResultSerializer(required=False, allow_null=True)  # 创建周转箱


class CreateToteResponseSerializer(GatewayResponseSerializer):
    data = CreateTotePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateToteResponse if pb else None

# endregion


# region 删除周转箱

class DeleteToteInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    mandatory = ('tote_id',)


class DeleteToteRequestSerializer(MutationInput):
    data = DeleteToteInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.DeleteToteRequest if pb else None


class DeleteToteResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class DeleteTotePayloadSerializer(GatewayPayloadSerializer):
    tote_delete = DeleteToteResultSerializer(required=False, allow_null=True)  # 删除周转箱


class DeleteToteResponseSerializer(GatewayResponseSerializer):
    data = DeleteTotePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.DeleteToteResponse if pb else None

# endregion


# region 将周转箱库存转移至库位

class TransferToteToLocationInputSerializer(MutationInput):
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位编号
    mandatory = ('tote_id', 'location_id')


class TransferToteToLocationRequestSerializer(MutationInput):
    data = TransferToteToLocationInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.TransferToteToLocationRequest if pb else None


class TransferToteToLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class TransferToteToLocationPayloadSerializer(GatewayPayloadSerializer):
    tote_transfer_to_location = TransferToteToLocationResultSerializer(required=False, allow_null=True)  # 将周转箱库存转移至库位


class TransferToteToLocationResponseSerializer(GatewayResponseSerializer):
    data = TransferToteToLocationPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.TransferToteToLocationResponse if pb else None

# endregion


# region 更新周转箱

class UpdateToteInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    is_shipping_box = serializers.BooleanField(required=False, allow_null=True)  # 是否用作运输包装箱
    mandatory = ('tote_id', 'name')


class UpdateToteRequestSerializer(MutationInput):
    data = UpdateToteInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.UpdateToteRequest if pb else None


class UpdateToteResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    tote = ToteSerializer(required=False, allow_null=True)  # 查询指定周转箱


class UpdateTotePayloadSerializer(GatewayPayloadSerializer):
    tote_update = UpdateToteResultSerializer(required=False, allow_null=True)  # 更新周转箱


class UpdateToteResponseSerializer(GatewayResponseSerializer):
    data = UpdateTotePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.UpdateToteResponse if pb else None

# endregion
