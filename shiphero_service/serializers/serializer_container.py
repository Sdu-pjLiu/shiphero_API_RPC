from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""运输容器接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_labor import (
    ListPacksPerDayLineItemQuerySpecConnectionSerializer,
    ListPacksPerDayReturnSerializer,
    ListPacksPerDayShipmentLineItemConnection717f06ccSerializer,
    ListPacksPerDayShipmentLineItemConnectionSerializer,
    ListPacksPerDayShipmentLineItemConnectiona3a845afSerializer,
    ListPacksPerDayWholesaleOrderSerializer,
    PacksBoundaryDimensionsSerializer,
    PacksBoundaryLineItemSerialNumberSerializer,
    PacksBoundaryPageInfoSerializer,
)
from shiphero_service.serializers.serializer_lpn import (
    ListLicensePlateNumbersLineItemQuerySpecConnectionSerializer,
    ListLicensePlateNumbersLineItemQuerySpecEdgeSerializer,
    ListLicensePlateNumbersOrderHistorySerializer,
    ListLicensePlateNumbersReturnSerializer,
    ListLicensePlateNumbersWarehouse4526029bSerializer,
    ListLicensePlateNumbersWholesaleOrderSerializer,
    LpnBoundaryAddressSerializer,
    LpnBoundaryLabelResourceSerializer,
    LpnBoundaryLastMileLabelSerializer,
    LpnBoundaryShipmentLineItemConnectionSerializer,
    LpnBoundaryShipmentLineItemEdgeSerializer,
)
from shiphero_service.serializers.serializer_order import (
    AddressSerializer,
    AuthorizationSerializer,
    DimensionsSerializer,
    FulfilledOrderBoundaryOrderSerializer,
    FulfilledOrderBoundaryReturnSerializer,
    FulfilledOrderBoundaryShipmentSerializer,
    FulfilledOrderBoundaryWarehouseSerializer,
    Int64Field,
    MergedOrderSerializer,
    OrderAddressSerializer,
    OrderAttachmentQuerySpecConnectionSerializer,
    OrderAttachmentQuerySpecEdgeSerializer,
    OrderHoldsSerializer,
    OrderLineItemAllocationSerializer,
    OrderThirdPartyShipperSerializer,
    OrderWarehouseAllocationSerializer,
    PageInfoSerializer,
    RMALabelSerializer,
    ReturnAttachmentSerializer,
    ReturnHistorySerializer,
    ShippingLinesSerializer,
    pb,
)


# region 查询指定运输容器


class GetShippingContainerRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.GetShippingContainerRequest if pb else None


class ContainerBoundaryShippingLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期


class ContainerBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class GetShippingContainerShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = ListPacksPerDayShipmentLineItemConnection717f06ccSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ContainerBoundaryShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库
    order = ContainerBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class GetShippingContainerOrderSerializer(proto_serializers.ProtoSerializer):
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
    line_items = ListPacksPerDayLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = GetShippingContainerShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListPacksPerDayReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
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
    wholesale_order = ListPacksPerDayWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class GetShippingContainerShippingLabelSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = GetShippingContainerOrderSerializer(required=False, allow_null=True)  # 订单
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


class ShippingLabelEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetShippingContainerShippingLabelSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingLabelConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingLabelEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class GetShippingContainerShipmentd68d99bdSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = LpnBoundaryShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ContainerBoundaryShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库
    order = ContainerBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class GetShippingContainerOrdereb6e5e63Serializer(proto_serializers.ProtoSerializer):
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
    shipments = GetShippingContainerShipmentd68d99bdSerializer(many=True, required=False, allow_null=True)  # 发货记录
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


class GetShippingContainerShippingLabelc18f83cdSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = GetShippingContainerOrdereb6e5e63Serializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ListPacksPerDayShipmentLineItemConnectiona3a845afSerializer(required=False, allow_null=True)  # 发货明细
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


class ShippingContainerLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    shipping_label = GetShippingContainerShippingLabelc18f83cdSerializer(required=False, allow_null=True)  # 写入结果


class ShippingContainerLabelEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShippingContainerLabelSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingContainerLabelConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingContainerLabelEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ShippingContainerSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器标识
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_methods = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 运输方式代码列表
    shipping_labels = ShippingLabelConnectionSerializer(required=False, allow_null=True)  # 配送面单
    shipping_container_labels = ShippingContainerLabelConnectionSerializer(required=False, allow_null=True)  # 运输容器面单关联分页
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    needs_manifest = serializers.BooleanField(required=False, allow_null=True)  # 是否需要舱单
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    shipped_at = serializers.CharField(required=False, allow_null=True)  # 发货时间


class GetShippingContainerResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ShippingContainerSerializer(required=False, allow_null=True)  # 业务数据


class GetShippingContainerPayloadSerializer(GatewayPayloadSerializer):
    shipping_container = GetShippingContainerResultSerializer(required=False, allow_null=True)  # 查询指定运输容器


class GetShippingContainerResponseSerializer(GatewayResponseSerializer):
    data = GetShippingContainerPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetShippingContainerResponse if pb else None

# endregion


# region 查询运输容器列表

class ListShippingContainersRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送方式
    created_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 创建起始时间
    created_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 创建结束时间
    updated_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 更新结束时间
    shipped_date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货日期下限
    shipped_date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货日期上限
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'created_from': 'ISODateTime', 'created_to': 'ISODateTime', 'updated_from': 'ISODateTime', 'updated_to': 'ISODateTime', 'shipped_date_from': 'ISODateTime', 'shipped_date_to': 'ISODateTime'}

    class Meta:
        proto_class = pb.ListShippingContainersRequest if pb else None


class ContainersBoundaryAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class ContainersBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class ContainersBoundaryShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ContainersBoundaryShippingLabelSerializer(ContainerBoundaryShippingLabelSerializer):
    """复用 ContainerBoundaryShippingLabelSerializer 的同构字段。"""


class ContainersBoundaryWarehouseSerializer(FulfilledOrderBoundaryWarehouseSerializer):
    """复用 FulfilledOrderBoundaryWarehouseSerializer 的同构字段。"""


class ContainersBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class ListShippingContainersShipmentSerializer(proto_serializers.ProtoSerializer):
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
    line_items = ContainersBoundaryShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ContainersBoundaryShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ContainersBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    order = ContainersBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class ContainersBoundaryRMALabelTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    pdf_location = serializers.CharField(required=False, allow_null=True)  # PDF地址


class ContainersBoundaryDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class ContainersBoundaryReturnLineItemSerializer(proto_serializers.ProtoSerializer):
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


class ContainersBoundaryReturnExchangeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    exchange_order_id = serializers.CharField(required=False, allow_null=True)  # 换货订单ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号


class ContainersBoundaryReturnHistorySerializer(ReturnHistorySerializer):
    """复用 ReturnHistorySerializer 的同构字段。"""


class ContainersBoundaryReturnAttachmentSerializer(ReturnAttachmentSerializer):
    """复用 ReturnAttachmentSerializer 的同构字段。"""


class ListShippingContainersReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    labels = ContainersBoundaryRMALabelTypeSerializer(many=True, required=False, allow_null=True)  # 面单列表
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    dimensions = ContainersBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = ContainersBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = ContainersBoundaryReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = ContainersBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ContainersBoundaryReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ContainersBoundaryReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ContainersBoundaryReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class ListShippingContainersOrderSerializer(proto_serializers.ProtoSerializer):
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
    shipments = ListShippingContainersShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListShippingContainersReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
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
    wholesale_order = ListPacksPerDayWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class ListShippingContainersShippingLabelSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = ListShippingContainersOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ListPacksPerDayShipmentLineItemConnection717f06ccSerializer(required=False, allow_null=True)  # 发货明细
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


class ListShippingContainersShippingLabelEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListShippingContainersShippingLabelSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListShippingContainersShippingLabelConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListShippingContainersShippingLabelEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ContainersBoundaryShippingLinesSerializer(ShippingLinesSerializer):
    """复用 ShippingLinesSerializer 的同构字段。"""


class ContainersBoundaryOrderAddressSerializer(OrderAddressSerializer):
    """复用 OrderAddressSerializer 的同构字段。"""


class ContainersBoundaryLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListLicensePlateNumbersLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ContainersBoundaryAuthorizationSerializer(AuthorizationSerializer):
    """复用 AuthorizationSerializer 的同构字段。"""


class ContainersBoundaryOrderHoldsSerializer(OrderHoldsSerializer):
    """复用 OrderHoldsSerializer 的同构字段。"""


class ContainersBoundaryShipmentSerializer(FulfilledOrderBoundaryShipmentSerializer):
    """复用 FulfilledOrderBoundaryShipmentSerializer 的同构字段。"""


class ContainersBoundaryReturnSerializer(FulfilledOrderBoundaryReturnSerializer):
    """复用 FulfilledOrderBoundaryReturnSerializer 的同构字段。"""


class ContainersBoundaryRMALabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    rma_id = serializers.CharField(required=False, allow_null=True)  # 退货授权ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class ContainersBoundaryOrderLineItemAllocationSerializer(OrderLineItemAllocationSerializer):
    """复用 OrderLineItemAllocationSerializer 的同构字段。"""


class ContainersBoundaryOrderWarehouseAllocationSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    allocated_at = serializers.CharField(required=False, allow_null=True)  # 分配时间
    allocation_reference = serializers.CharField(required=False, allow_null=True)  # 分配参考号
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    is_locked = serializers.BooleanField(required=False, allow_null=True)  # 是否锁定
    line_items = ContainersBoundaryOrderLineItemAllocationSerializer(many=True, required=False, allow_null=True)  # 采购明细


class ContainersBoundaryOrderThirdPartyShipperSerializer(OrderThirdPartyShipperSerializer):
    """复用 OrderThirdPartyShipperSerializer 的同构字段。"""


class ContainersBoundaryOrderHistorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    information = serializers.CharField(required=False, allow_null=True)  # 操作信息
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class ContainersBoundaryMergedOrderSerializer(MergedOrderSerializer):
    """复用 MergedOrderSerializer 的同构字段。"""


class ContainersBoundaryOrderAttachmentQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderAttachmentQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ContainersBoundaryWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    version = serializers.CharField(required=False, allow_null=True)  # 版本
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    picking_flow = serializers.CharField(required=False, allow_null=True)  # 拣货流程
    fulfillment_flow = serializers.CharField(required=False, allow_null=True)  # 履约流程
    shipping_option = serializers.CharField(required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位ID
    outbound_progress = serializers.CharField(required=False, allow_null=True)  # 出库进度
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class ListShippingContainersOrder229a139fSerializer(proto_serializers.ProtoSerializer):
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
    line_items = ContainersBoundaryLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = ContainersBoundaryAuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = ContainersBoundaryOrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = ContainersBoundaryShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ContainersBoundaryReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = ContainersBoundaryRMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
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
    order_history = ContainersBoundaryOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = ContainersBoundaryMergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = ContainersBoundaryOrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = ContainersBoundaryWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class ListShippingContainersShippingLabela65929fcSerializer(proto_serializers.ProtoSerializer):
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
    order = ListShippingContainersOrder229a139fSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ContainersBoundaryShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 发货明细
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


class ListShippingContainersShippingContainerLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    shipping_label = ListShippingContainersShippingLabela65929fcSerializer(required=False, allow_null=True)  # 写入结果


class ListShippingContainersShippingContainerLabelEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListShippingContainersShippingContainerLabelSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListShippingContainersShippingContainerLabelConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = ContainersBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListShippingContainersShippingContainerLabelEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListShippingContainersShippingContainerSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器标识
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_methods = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 运输方式代码列表
    shipping_labels = ListShippingContainersShippingLabelConnectionSerializer(required=False, allow_null=True)  # 配送面单
    shipping_container_labels = ListShippingContainersShippingContainerLabelConnectionSerializer(required=False, allow_null=True)  # 运输容器面单关联分页
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    needs_manifest = serializers.BooleanField(required=False, allow_null=True)  # 是否需要舱单
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    shipped_at = serializers.CharField(required=False, allow_null=True)  # 发货时间


class ShippingContainerEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListShippingContainersShippingContainerSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShippingContainerConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShippingContainerEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListShippingContainersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ShippingContainerConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListShippingContainersPayloadSerializer(GatewayPayloadSerializer):
    shipping_containers = ListShippingContainersResultSerializer(required=False, allow_null=True)  # 查询运输容器列表


class ListShippingContainersResponseSerializer(GatewayResponseSerializer):
    data = ListShippingContainersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListShippingContainersResponse if pb else None

# endregion


# region 为运输容器添加面单

class AddShippingLabelToShippingContainerInputSerializer(MutationInput):
    shipping_label_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 面单ID
    shipping_container_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输容器ID
    shipping_container_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输容器条码
    mandatory = ('shipping_label_id',)

    def validate(self, attrs):
        """容器公开编号或条码至少提供一项，保持两种官方定位方式。"""
        attrs = super().validate(attrs)
        if not attrs.get('shipping_container_id') and not attrs.get('shipping_container_barcode'):
            raise serializers.ValidationError('请提供 shipping_container_id 或 shipping_container_barcode')
        return attrs


class AddShippingLabelToContainerRequestSerializer(MutationInput):
    data = AddShippingLabelToShippingContainerInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.AddShippingLabelToContainerRequest if pb else None


class AddShippingLabelToContainerResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipping_container = ShippingContainerSerializer(required=False, allow_null=True)  # 查询指定运输容器


class AddShippingLabelToContainerPayloadSerializer(GatewayPayloadSerializer):
    shipping_container_add_shipping_label = AddShippingLabelToContainerResultSerializer(required=False, allow_null=True)  # 为运输容器添加面单


class AddShippingLabelToContainerResponseSerializer(GatewayResponseSerializer):
    data = AddShippingLabelToContainerPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.AddShippingLabelToContainerResponse if pb else None

# endregion


# region 创建运输容器

class CreateShippingContainerInputSerializer(MutationInput):
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    methods = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 运输方式代码列表
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    mandatory = ('carrier',)

    def validate(self, attrs):
        """数量省略交由上游采用默认 1，明确提供时校验官方上限 100。"""
        attrs = super().validate(attrs)
        if attrs.get('quantity') is not None and not 1 <= attrs['quantity'] <= 100:
            raise serializers.ValidationError({'quantity': '创建数量必须在 1 至 100 之间'})
        return attrs


class CreateShippingContainersRequestSerializer(MutationInput):
    data = CreateShippingContainerInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateShippingContainersRequest if pb else None


class CreateShippingContainersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipping_containers = ShippingContainerSerializer(many=True, required=False, allow_null=True)  # 查询运输容器列表


class CreateShippingContainersPayloadSerializer(GatewayPayloadSerializer):
    shipping_container_create = CreateShippingContainersResultSerializer(required=False, allow_null=True)  # 创建运输容器


class CreateShippingContainersResponseSerializer(GatewayResponseSerializer):
    data = CreateShippingContainersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateShippingContainersResponse if pb else None

# endregion


# region 删除运输容器

class DeleteShippingContainerInputSerializer(MutationInput):
    shipping_container_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 运输容器公开编号列表
    mandatory = ('shipping_container_ids',)

    def validate(self, attrs):
        """单次删除容器数量不能超过官方规定的 100。"""
        attrs = super().validate(attrs)
        if len(attrs['shipping_container_ids']) > 100:
            raise serializers.ValidationError({'shipping_container_ids': '一次最多删除 100 个容器'})
        return attrs


class DeleteShippingContainersRequestSerializer(MutationInput):
    data = DeleteShippingContainerInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.DeleteShippingContainersRequest if pb else None


class DeleteShippingContainersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class DeleteShippingContainersPayloadSerializer(GatewayPayloadSerializer):
    shipping_container_delete = DeleteShippingContainersResultSerializer(required=False, allow_null=True)  # 删除运输容器


class DeleteShippingContainersResponseSerializer(GatewayResponseSerializer):
    data = DeleteShippingContainersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.DeleteShippingContainersResponse if pb else None

# endregion


# region 打印运输容器条码标签

class PrintShippingContainerBarcodeLabelsInputSerializer(MutationInput):
    shipping_container_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 运输容器公开编号列表
    print_single_document = serializers.BooleanField(required=False, allow_null=True)  # 是否合并为单个文档
    mandatory = ('shipping_container_ids',)


class PrintShippingContainerBarcodeLabelsRequestSerializer(MutationInput):
    data = PrintShippingContainerBarcodeLabelsInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.PrintShippingContainerBarcodeLabelsRequest if pb else None


class ShippingContainerBarcodeLabelUrlSerializer(proto_serializers.ProtoSerializer):
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    url = serializers.CharField(required=False, allow_null=True)  # 链接


class PrintShippingContainerBarcodeLabelsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    barcode_label_urls = ShippingContainerBarcodeLabelUrlSerializer(many=True, required=False, allow_null=True)  # 各运输容器条码文件地址
    barcode_labels_url = serializers.CharField(required=False, allow_null=True)  # 合并的条码文件地址


class PrintShippingContainerBarcodeLabelsPayloadSerializer(GatewayPayloadSerializer):
    shipping_container_print_barcode_labels = PrintShippingContainerBarcodeLabelsResultSerializer(required=False, allow_null=True)  # 打印运输容器条码标签


class PrintShippingContainerBarcodeLabelsResponseSerializer(GatewayResponseSerializer):
    data = PrintShippingContainerBarcodeLabelsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.PrintShippingContainerBarcodeLabelsResponse if pb else None

# endregion


# region 移除运输容器关联面单

class RemoveShippingLabelFromShippingContainerInputSerializer(MutationInput):
    shipping_label_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 面单ID
    shipping_container_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输容器ID
    shipping_container_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输容器条码
    mandatory = ('shipping_label_id',)

    def validate(self, attrs):
        """移除面单时明确指定目标容器，不自行推断或替换容器标识。"""
        attrs = super().validate(attrs)
        if not attrs.get('shipping_container_id') and not attrs.get('shipping_container_barcode'):
            raise serializers.ValidationError('请提供 shipping_container_id 或 shipping_container_barcode')
        return attrs


class RemoveShippingLabelFromContainerRequestSerializer(MutationInput):
    data = RemoveShippingLabelFromShippingContainerInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.RemoveShippingLabelFromContainerRequest if pb else None


class RemoveShippingLabelFromContainerResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class RemoveShippingLabelFromContainerPayloadSerializer(GatewayPayloadSerializer):
    shipping_container_remove_shipping_label = RemoveShippingLabelFromContainerResultSerializer(required=False, allow_null=True)  # 移除运输容器关联面单


class RemoveShippingLabelFromContainerResponseSerializer(GatewayResponseSerializer):
    data = RemoveShippingLabelFromContainerPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.RemoveShippingLabelFromContainerResponse if pb else None

# endregion
