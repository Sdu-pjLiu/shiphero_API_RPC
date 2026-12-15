from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.serializer_inventory import DetailedLocationConnectionSerializer, DetailedLocationSerializer
from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    CreateLineItemInputSerializer,
    CreateOrderAddressInputSerializer,
    CreateShippingLinesInputSerializer,
    DoubleField,
    DynamicValueField,
    HoldsInputSerializer,
    Int64Field,
    OrderLinkedWholesaleSerializer,
    OrderNoteAttributeInputSerializer,
    PageInfoSerializer,
    ProductSerializer,
    ThirdPartyShipperInputSerializer,
    pb,
)


# region 按批发单编号或订单编号查询批发单


class WholesaleDetailSerializer(OrderLinkedWholesaleSerializer):
    """复用 OrderLinkedWholesaleSerializer 的同构字段。"""


class GetWholesaleOrderRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 批发单编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetWholesaleOrderRequest if pb else None


class GetWholesaleOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WholesaleDetailSerializer(required=False, allow_null=True)  # 业务数据


class GetWholesaleOrderPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order = GetWholesaleOrderResultSerializer(required=False, allow_null=True)  # 按批发单编号或订单编号查询批发单


class GetWholesaleOrderResponseSerializer(GatewayResponseSerializer):
    data = GetWholesaleOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetWholesaleOrderResponse if pb else None


# endregion

# region 按客户、外部订单号和时间范围查询批发单首页


class WholesaleDetailEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WholesaleDetailSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class WholesaleDetailConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WholesaleDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListWholesaleOrdersRequestSerializer(proto_serializers.ProtoSerializer):
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 外部订单号
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新结束时间
    order_date_from = serializers.CharField(required=False, allow_null=True)  # 订单起始时间
    order_date_to = serializers.CharField(required=False, allow_null=True)  # 订单结束时间
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("updated", "order_date"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListWholesaleOrdersRequest if pb else None


class ListWholesaleOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WholesaleDetailConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListWholesaleOrdersPayloadSerializer(GatewayPayloadSerializer):
    wholesale_orders = ListWholesaleOrdersResultSerializer(required=False, allow_null=True)  # 按客户、外部订单号和时间范围查询批发单首页


class ListWholesaleOrdersResponseSerializer(GatewayResponseSerializer):
    data = ListWholesaleOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListWholesaleOrdersResponse if pb else None


# endregion


# region 创建批发订单


class CreateWholesaleLineItemInputSerializer(CreateLineItemInputSerializer):
    unit_of_measure = serializers.CharField(required=False, allow_null=True, allow_blank=True)  # 计量单位


class WholesaleShippingDetailsInputSerializer(MutationInput):
    scac = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商代码
    freighter = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货运方
    bill_of_lading = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提单
    cost = DoubleField(required=False, allow_null=True)  # 运费，保留官方 Float 的双精度
    trailer_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 挂车编号
    pro_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货运单号
    gs1_company_prefix = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 企业前缀
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输方式

    mandatory = []


class CreateWholesaleOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部订单编号
    shop_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺名
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单日期
    total_tax = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税额
    subtotal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 折扣总额
    total_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱名
    currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 币种
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 可发货
    insurance_amount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 保险金额
    shipping_lines = CreateShippingLinesInputSerializer(required=False, allow_null=True)  # 运费
    shipping_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 账单地址
    third_party_shipper = ThirdPartyShipperInputSerializer(required=False, allow_null=True)  # 第三方承运账户
    from_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货人
    note_attributes = OrderNoteAttributeInputSerializer(many=True, required=False, allow_null=True)  # 备注属性
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签
    line_items = CreateWholesaleLineItemInputSerializer(many=True, required=False, allow_null=True)  # 订单明细
    gift_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 赠言
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 需签名
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 需成人签名
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 酒类
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 投保
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆分
    custom_invoice_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票地址
    email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配置
    packing_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 打包备注
    required_ship_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 要求发货时间
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货标签
    hold_until_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 暂停截止时间
    incoterms = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 贸易术语
    tax_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税种
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    holds = HoldsInputSerializer(required=False, allow_null=True)  # 暂停设置
    dry_ice_weight_in_lbs = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 干冰磅重
    ftr_exemption = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 豁免金额
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 服务点编号
    partner_source_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部来源
    shipping_option = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位
    picking_flow = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 拣货流程
    outbound_progress = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提货时间
    preparation_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备货日期
    order_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 需要GS1标签
    trading_partner_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 交易伙伴编号
    trading_partner_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺位置编号
    store_address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺地址
    store_city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 城市
    store_country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家
    store_state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省
    store_zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    distribution_center = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 最早发货时间
    ship_no_later_than_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 最迟发货时间
    depositor_order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 委托方订单号
    department = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 分部
    service_level = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 服务级别
    internal_supplier_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报价编号
    sales_requirement_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 销售要求编码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考信息
    wholesale_shipping_details = WholesaleShippingDetailsInputSerializer(required=False, allow_null=True)  # 批发配送信息

    mandatory = ["shipping_address"]
    formats = {"order_date":"ISODateTime","required_ship_date":"ISODateTime","hold_until_date":"ISODateTime","insurance_amount":"Decimal","ftr_exemption":"Decimal","pickup_date":"ISODateTime","preparation_date":"ISODateTime","requested_delivery_date":"ISODateTime","ship_not_before_date":"ISODateTime","ship_no_later_than_date":"ISODateTime"}
    choices = {"shipping_option":["COURIER","FREIGHT"],"picking_flow":["DESKTOP","MOBILE","MOBILE_ONLY_PICKING"],"outbound_progress":["AWAITING_SCHEDULE","READY_TO_PICKUP","COMPLETE"]}


class CreateWholesaleOrderRequestSerializer(MutationInput):
    data = CreateWholesaleOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateWholesaleOrderRequest if pb else None


class CreateWholesaleOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 写入结果


class CreateWholesaleOrderPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_create = CreateWholesaleOrderResultSerializer(required=False, allow_null=True)  # 创建批发订单


class CreateWholesaleOrderResponseSerializer(GatewayResponseSerializer):
    data = CreateWholesaleOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateWholesaleOrderResponse if pb else None


# endregion

# region 修改批发订单出库进度与提货日期


class WholesaleOrderEditOutboundScheduleInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    outbound_progress = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提货日期

    mandatory = ["order_id"]
    formats = {"pickup_date":"Date"}
    choices = {"outbound_progress":["AWAITING_SCHEDULE","READY_TO_PICKUP","COMPLETE"]}


class EditWholesaleOrderOutboundScheduleRequestSerializer(MutationInput):
    data = WholesaleOrderEditOutboundScheduleInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.EditWholesaleOrderOutboundScheduleRequest if pb else None


class EditWholesaleOrderOutboundScheduleResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class EditWholesaleOrderOutboundSchedulePayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_edit_outbound_schedule = EditWholesaleOrderOutboundScheduleResultSerializer(required=False, allow_null=True)  # 修改批发订单出库进度与提货日期


class EditWholesaleOrderOutboundScheduleResponseSerializer(GatewayResponseSerializer):
    data = EditWholesaleOrderOutboundSchedulePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.EditWholesaleOrderOutboundScheduleResponse if pb else None


# endregion

# region 生成批发订单提单并返回PDF地址


class WholesaleOrderGenerateBOLInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号

    mandatory = ["order_id"]


class GenerateWholesaleOrderBolDocumentRequestSerializer(MutationInput):
    data = WholesaleOrderGenerateBOLInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.GenerateWholesaleOrderBolDocumentRequest if pb else None


class GenerateWholesaleOrderBolDocumentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    pdf_url = serializers.CharField(required=False, allow_null=True)  # 写入结果


class GenerateWholesaleOrderBolDocumentPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_generate_bol_document = GenerateWholesaleOrderBolDocumentResultSerializer(required=False, allow_null=True)  # 生成批发订单提单并返回PDF地址


class GenerateWholesaleOrderBolDocumentResponseSerializer(GatewayResponseSerializer):
    data = GenerateWholesaleOrderBolDocumentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GenerateWholesaleOrderBolDocumentResponse if pb else None


# endregion

# region 异步生成批发订单配送及箱标签


class WholesaleOrderGenerateLabelsInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    generate_carton_labels = serializers.BooleanField(required=False, allow_null=True)  # 生成箱标签

    mandatory = ["order_id"]


class GenerateWholesaleOrderLabelsRequestSerializer(MutationInput):
    data = WholesaleOrderGenerateLabelsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.GenerateWholesaleOrderLabelsRequest if pb else None


class GenerateWholesaleOrderLabelsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 写入结果


class GenerateWholesaleOrderLabelsPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_generate_labels = GenerateWholesaleOrderLabelsResultSerializer(required=False, allow_null=True)  # 异步生成批发订单配送及箱标签


class GenerateWholesaleOrderLabelsResponseSerializer(GatewayResponseSerializer):
    data = GenerateWholesaleOrderLabelsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GenerateWholesaleOrderLabelsResponse if pb else None


# endregion

# region 生成批发订单装箱清单


class WholesaleOrderPrintPackingListInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    skip_printing = serializers.BooleanField(required=False, allow_null=True)  # 跳过打印

    mandatory = ["order_id"]


class PrintWholesaleOrderPackingListRequestSerializer(MutationInput):
    data = WholesaleOrderPrintPackingListInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.PrintWholesaleOrderPackingListRequest if pb else None


class PrintWholesaleOrderPackingListResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    packing_list_url = serializers.CharField(required=False, allow_null=True)  # 写入结果


class PrintWholesaleOrderPackingListPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_print_packing_list = PrintWholesaleOrderPackingListResultSerializer(required=False, allow_null=True)  # 生成批发订单装箱清单


class PrintWholesaleOrderPackingListResponseSerializer(GatewayResponseSerializer):
    data = PrintWholesaleOrderPackingListPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.PrintWholesaleOrderPackingListResponse if pb else None


# endregion

# region 生成批发订单装箱单PDF


class WholesaleOrderPrintPackingSlipInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号

    mandatory = ["order_id"]


class PrintWholesaleOrderPackingSlipRequestSerializer(MutationInput):
    data = WholesaleOrderPrintPackingSlipInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.PrintWholesaleOrderPackingSlipRequest if pb else None


class PrintWholesaleOrderPackingSlipResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    pdf_url = serializers.CharField(required=False, allow_null=True)  # 写入结果


class PrintWholesaleOrderPackingSlipPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_print_packing_slip = PrintWholesaleOrderPackingSlipResultSerializer(required=False, allow_null=True)  # 生成批发订单装箱单PDF


class PrintWholesaleOrderPackingSlipResponseSerializer(GatewayResponseSerializer):
    data = PrintWholesaleOrderPackingSlipPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.PrintWholesaleOrderPackingSlipResponse if pb else None


# endregion

# region 更新批发订单和明细计量单位


class UpdateWholesaleLineItemInputSerializer(MutationInput):
    wholesale_line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批发明细编号
    unit_of_measure = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 计量单位

    mandatory = ["wholesale_line_item_id"]


class UpdateWholesaleOrderInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位
    pickup_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提货时间
    preparation_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备货日期
    order_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 需要GS1标签
    trading_partner_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 交易伙伴编号
    trading_partner_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺位置编号
    store_address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺地址
    store_city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 城市
    store_country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家
    store_state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省
    store_zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    distribution_center = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 最早发货时间
    ship_no_later_than_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 最迟发货时间
    depositor_order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 委托方订单号
    department = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 分部
    service_level = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 服务级别
    internal_supplier_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报价编号
    sales_requirement_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 销售要求编码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考信息
    wholesale_shipping_details = WholesaleShippingDetailsInputSerializer(required=False, allow_null=True)  # 批发配送信息
    wholesale_line_items = UpdateWholesaleLineItemInputSerializer(many=True, required=False, allow_null=True)  # 批发明细
    shipping_option = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送选项

    mandatory = ["order_id"]
    formats = {"pickup_date":"ISODateTime","preparation_date":"ISODateTime","requested_delivery_date":"ISODateTime","ship_not_before_date":"ISODateTime","ship_no_later_than_date":"ISODateTime"}
    choices = {"shipping_option":["COURIER","FREIGHT"]}


class UpdateWholesaleOrderRequestSerializer(MutationInput):
    data = UpdateWholesaleOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWholesaleOrderRequest if pb else None


class UpdateWholesaleOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 写入结果


class UpdateWholesaleOrderPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_update = UpdateWholesaleOrderResultSerializer(required=False, allow_null=True)  # 更新批发订单和明细计量单位


class UpdateWholesaleOrderResponseSerializer(GatewayResponseSerializer):
    data = UpdateWholesaleOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateWholesaleOrderResponse if pb else None


# endregion


# region 批发暂存库位候选列查
class ListWholesaleStagingLocationCandidatesRequestSerializer(proto_serializers.ProtoSerializer):
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 发货仓库公开编号
    search = serializers.CharField(required=False, allow_null=True)  # 模糊搜索条件
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """候选暂存库位必须限定发货仓库。"""
        if not attrs.get("warehouse_id"):
            raise serializers.ValidationError({"warehouse_id": "请提供仓库编号"})
        return attrs

    class Meta:
        proto_class = pb.ListWholesaleStagingLocationCandidatesRequest if pb else None


class ListWholesaleStagingLocationCandidatesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = DetailedLocationConnectionSerializer(required=False, allow_null=True)  # 候选库位当前页


class ListWholesaleStagingLocationCandidatesPayloadSerializer(GatewayPayloadSerializer):
    wholesale_staging_location_candidates = ListWholesaleStagingLocationCandidatesResultSerializer(required=False, allow_null=True)  # 查询根节点


class ListWholesaleStagingLocationCandidatesResponseSerializer(GatewayResponseSerializer):
    data = ListWholesaleStagingLocationCandidatesPayloadSerializer(required=False, allow_null=True)  # 候选库位响应

    class Meta:
        proto_class = pb.ListWholesaleStagingLocationCandidatesResponse if pb else None

# endregion


# region 批发订单流程输入及分配结果
class WholesaleOrderAutoAllocateInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单公开编号
    prioritized_location_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 优先库位编号
    sort_lots = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次排序策略
    location_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 分配库位类型
    sort_stock = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库存排序策略
    prioritize_largest_uom = serializers.BooleanField(required=False, allow_null=True)  # 是否优先最大计量单位
    lot_expires_in_days = serializers.IntegerField(required=False, allow_null=True)  # 到期天数
    mandatory = ("order_id",)
    choices = {"sort_lots": ("RECEIVING_FIFO", "RECEIVING_LIFO", "EXPIRATION_FEFO", "EXPIRATION_LEFO"), "location_type": ("PICKABLE", "NON_PICKABLE", "SELLABLE"), "sort_stock": ("LEAST", "MOST")}


class WholesaleAllocationSerializer(proto_serializers.ProtoSerializer):
    typename = serializers.CharField(required=False, allow_null=True)  # 官方联合类型名称，由 __typename 别名取得
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 分配数量
    status = serializers.CharField(required=False, allow_null=True)  # 分配状态
    message = serializers.CharField(required=False, allow_null=True)  # 缺货或分配错误信息
    location = DetailedLocationSerializer(required=False, allow_null=True)  # 成功分配的完整库位


class WholesaleAutoAllocateLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 分配明细编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 订单明细编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 待分配数量
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限关联
    allocations = WholesaleAllocationSerializer(many=True, required=False, allow_null=True)  # 四种联合分配结果的强类型数组


class FulfillWholesaleOrderInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    is_packed_externally = serializers.BooleanField(required=False, allow_null=True)  # 是否外部装箱，必须显式提供
    mandatory = ("order_id", "is_packed_externally")


class WholesaleOrderImportPackingLayoutInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    packing_data = DynamicValueField(required=False, allow_null=True)  # JSONObjectScalar 装箱结构
    mandatory = ("order_id", "packing_data")

    def validate(self, attrs):
        """JSONObjectScalar 只接收对象，保持内部数组与空值。"""
        attrs = super().validate(attrs)
        if not isinstance(attrs["packing_data"], dict):
            raise serializers.ValidationError({"packing_data": "请提供 JSON 对象"})
        return attrs


class WholesaleOrderMarkAsPackedInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    mandatory = ("order_id",)


class WholesaleOrderPrintLabelsInputSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    """打印标签所需的订单编号。"""


class WholesaleOrderPrintManualPickingSheetInputSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    """打印手工拣货单所需的订单编号。"""


class UpdateWholesaleOrderInputBaseSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    """移动已拣商品到暂存区所需的订单编号。"""


class UpdateWholesaleOrderPickingFlowInputSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    picking_flow = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 可选拣货流程
    choices = {"picking_flow": ("DESKTOP", "MOBILE", "MOBILE_ONLY_PICKING")}


class UpdateWholesaleOrderStagingLocationInputSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    staging_location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 暂存库位公开编号，官方为 String
    mandatory = ("order_id", "staging_location_id")


class WholesaleOrderSetReadyToPickInputSerializer(WholesaleOrderMarkAsPackedInputSerializer):
    """设置待拣货状态所需的订单编号。"""

# endregion


# region 按库位批次及库存排序自动分配批发订单拣货库存
class AutoAllocateWholesaleOrderForPickingRequestSerializer(MutationInput):
    data = WholesaleOrderAutoAllocateInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AutoAllocateWholesaleOrderForPickingRequest if pb else None


class AutoAllocateWholesaleOrderForPickingResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    line_items = WholesaleAutoAllocateLineItemSerializer(many=True, required=False, allow_null=True)  # 明细及联合分配结果


class AutoAllocateWholesaleOrderForPickingPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_auto_allocate_for_picking = AutoAllocateWholesaleOrderForPickingResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AutoAllocateWholesaleOrderForPickingResponseSerializer(GatewayResponseSerializer):
    data = AutoAllocateWholesaleOrderForPickingPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AutoAllocateWholesaleOrderForPickingResponse if pb else None

# endregion


# region 履约批发订单的待处理发货单
class FulfillWholesaleOrderRequestSerializer(MutationInput):
    data = FulfillWholesaleOrderInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.FulfillWholesaleOrderRequest if pb else None


class FulfillWholesaleOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 完整批发订单及有限关联


class FulfillWholesaleOrderPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_fulfill = FulfillWholesaleOrderResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class FulfillWholesaleOrderResponseSerializer(GatewayResponseSerializer):
    data = FulfillWholesaleOrderPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.FulfillWholesaleOrderResponse if pb else None

# endregion


# region 导入批发订单托盘包裹和装箱明细结构
class ImportWholesaleOrderPackingLayoutRequestSerializer(MutationInput):
    data = WholesaleOrderImportPackingLayoutInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.ImportWholesaleOrderPackingLayoutRequest if pb else None


class ImportWholesaleOrderPackingLayoutResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 完整批发订单及有限关联


class ImportWholesaleOrderPackingLayoutPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_import_packing_layout = ImportWholesaleOrderPackingLayoutResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class ImportWholesaleOrderPackingLayoutResponseSerializer(GatewayResponseSerializer):
    data = ImportWholesaleOrderPackingLayoutPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.ImportWholesaleOrderPackingLayoutResponse if pb else None

# endregion


# region 标记批发订单已装箱
class MarkWholesaleOrderAsPackedRequestSerializer(MutationInput):
    data = WholesaleOrderMarkAsPackedInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.MarkWholesaleOrderAsPackedRequest if pb else None


class MarkWholesaleOrderAsPackedResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 是否完成装箱


class MarkWholesaleOrderAsPackedPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_mark_as_packed = MarkWholesaleOrderAsPackedResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class MarkWholesaleOrderAsPackedResponseSerializer(GatewayResponseSerializer):
    data = MarkWholesaleOrderAsPackedPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.MarkWholesaleOrderAsPackedResponse if pb else None

# endregion


# region 获取批发订单标签文件地址
class PrintWholesaleOrderLabelsRequestSerializer(MutationInput):
    data = WholesaleOrderPrintLabelsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.PrintWholesaleOrderLabelsRequest if pb else None


class PrintWholesaleOrderLabelsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    labels_url = serializers.CharField(required=False, allow_null=True)  # 标签文件地址


class PrintWholesaleOrderLabelsPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_print_labels = PrintWholesaleOrderLabelsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class PrintWholesaleOrderLabelsResponseSerializer(GatewayResponseSerializer):
    data = PrintWholesaleOrderLabelsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.PrintWholesaleOrderLabelsResponse if pb else None

# endregion


# region 生成批发订单手工拣货单
class PrintWholesaleOrderManualPickingSheetRequestSerializer(MutationInput):
    data = WholesaleOrderPrintManualPickingSheetInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.PrintWholesaleOrderManualPickingSheetRequest if pb else None


class PrintWholesaleOrderManualPickingSheetResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    picking_sheet_url = serializers.CharField(required=False, allow_null=True)  # 手工拣货单文件地址


class PrintWholesaleOrderManualPickingSheetPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_print_manual_picking_sheet = PrintWholesaleOrderManualPickingSheetResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class PrintWholesaleOrderManualPickingSheetResponseSerializer(GatewayResponseSerializer):
    data = PrintWholesaleOrderManualPickingSheetPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.PrintWholesaleOrderManualPickingSheetResponse if pb else None

# endregion


# region 将批发订单已拣商品移入暂存区
class TransferWholesaleOrderPicksToStagingRequestSerializer(MutationInput):
    data = UpdateWholesaleOrderInputBaseSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.TransferWholesaleOrderPicksToStagingRequest if pb else None


class TransferWholesaleOrderPicksToStagingResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 完整批发订单及有限关联


class TransferWholesaleOrderPicksToStagingPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_transfer_picks_to_staging = TransferWholesaleOrderPicksToStagingResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class TransferWholesaleOrderPicksToStagingResponseSerializer(GatewayResponseSerializer):
    data = TransferWholesaleOrderPicksToStagingPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.TransferWholesaleOrderPicksToStagingResponse if pb else None

# endregion


# region 更新批发订单拣货流程
class UpdateWholesaleOrderPickingFlowRequestSerializer(MutationInput):
    data = UpdateWholesaleOrderPickingFlowInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWholesaleOrderPickingFlowRequest if pb else None


class UpdateWholesaleOrderPickingFlowResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 完整批发订单及有限关联


class UpdateWholesaleOrderPickingFlowPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_update_picking_flow = UpdateWholesaleOrderPickingFlowResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class UpdateWholesaleOrderPickingFlowResponseSerializer(GatewayResponseSerializer):
    data = UpdateWholesaleOrderPickingFlowPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.UpdateWholesaleOrderPickingFlowResponse if pb else None

# endregion


# region 设置批发订单暂存库位
class UpdateWholesaleOrderStagingLocationRequestSerializer(MutationInput):
    data = UpdateWholesaleOrderStagingLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWholesaleOrderStagingLocationRequest if pb else None


class UpdateWholesaleOrderStagingLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    wholesale_order = WholesaleDetailSerializer(required=False, allow_null=True)  # 完整批发订单及有限关联


class UpdateWholesaleOrderStagingLocationPayloadSerializer(GatewayPayloadSerializer):
    wholesale_order_update_staging_location = UpdateWholesaleOrderStagingLocationResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class UpdateWholesaleOrderStagingLocationResponseSerializer(GatewayResponseSerializer):
    data = UpdateWholesaleOrderStagingLocationPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.UpdateWholesaleOrderStagingLocationResponse if pb else None

# endregion


# region 设置批发订单待拣货状态
class SetWholesaleOrderReadyToPickRequestSerializer(MutationInput):
    data = WholesaleOrderSetReadyToPickInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.SetWholesaleOrderReadyToPickRequest if pb else None


class SetWholesaleOrderReadyToPickResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 是否设置成功


class SetWholesaleOrderReadyToPickPayloadSerializer(GatewayPayloadSerializer):
    wholesale_set_as_ready_to_pick = SetWholesaleOrderReadyToPickResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class SetWholesaleOrderReadyToPickResponseSerializer(GatewayResponseSerializer):
    data = SetWholesaleOrderReadyToPickPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.SetWholesaleOrderReadyToPickResponse if pb else None

# endregion
