from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    Int64Field,
    PageInfoSerializer,
    pb,
)


class AdHocChargeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 费用名称
    description = serializers.CharField(required=False, allow_null=True)  # 说明
    occurred_at = serializers.CharField(required=False, allow_null=True)  # 发生时间
    labor_unit_id = serializers.CharField(required=False, allow_null=True)  # 工时单位编号
    unit_amount = serializers.CharField(required=False, allow_null=True)  # 单位数量
    rate = serializers.CharField(required=False, allow_null=True)  # 费率
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    bill_id = serializers.CharField(required=False, allow_null=True)  # 账单编号


class AdHocChargeEdgeSerializer(proto_serializers.ProtoSerializer):
    node = AdHocChargeSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class AdHocChargePageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = AdHocChargeEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


# region 按编号、客户、账单或日期查询一页临时费用


class ListAdHocChargesRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 费用编号列表
    bill_id = serializers.CharField(required=False, allow_null=True)  # 账单编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束日期
    sort = serializers.CharField(required=False, allow_null=True)  # 排序字段
    before = serializers.CharField(required=False, allow_null=True)  # 前向边界游标
    after = serializers.CharField(required=False, allow_null=True)  # 后向边界游标
    first = serializers.IntegerField(min_value=1, required=False, allow_null=True)  # 向后取条数
    last = serializers.IntegerField(min_value=1, required=False, allow_null=True)  # 向前取条数
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListAdHocChargesRequest if pb else None

    def validate(self, attrs):
        if attrs.get("first") is not None and attrs.get("last") is not None:
            raise serializers.ValidationError("first 和 last 不能同时传入")
        start, end = attrs.get("date_from"), attrs.get("date_to")
        if not any(attrs.get(k) for k in ("ids", "bill_id", "customer_account_id")) and not (start and end):
            raise serializers.ValidationError("请提供费用编号、账单编号、客户编号或完整日期范围")
        dates = [serializers.DateField().run_validation(d) for d in (start, end) if d]
        if len(dates) == 2 and dates[0] > dates[1]:
            raise serializers.ValidationError("结束日期不能早于开始日期")
        return attrs


class ListAdHocChargesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = AdHocChargePageSerializer(required=False, allow_null=True)  # 业务数据


class ListAdHocChargesPayloadSerializer(GatewayPayloadSerializer):
    ad_hoc_charges = ListAdHocChargesResultSerializer(required=False, allow_null=True)  # 按编号、客户、账单或日期查询一页临时费用


class ListAdHocChargesResponseSerializer(GatewayResponseSerializer):
    data = ListAdHocChargesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListAdHocChargesResponse if pb else None


# endregion


class FeeCategoryTotalSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    label = serializers.CharField(required=False, allow_null=True)  # 标签
    category = serializers.CharField(required=False, allow_null=True)  # 费用分类
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class FeeCategoryTotalEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FeeCategoryTotalSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FeeCategoryTotalPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FeeCategoryTotalEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class BillExportsSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    file_type = serializers.CharField(required=False, allow_null=True)  # 文件类型
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    file_url = serializers.CharField(required=False, allow_null=True)  # 下载链接


class BillExportsEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillExportsSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class BillExportsPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = BillExportsEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class BillingPeriodSerializer(proto_serializers.ProtoSerializer):
    start = serializers.CharField(required=False, allow_null=True)  # 开始时间
    end = serializers.CharField(required=False, allow_null=True)  # 结束时间


class BillSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    profile_name = serializers.CharField(required=False, allow_null=True)  # 计费配置名称
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    due_date = serializers.CharField(required=False, allow_null=True)  # 到期时间
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    totals = FeeCategoryTotalPageSerializer(required=False, allow_null=True)  # 分类汇总
    bill_exports = BillExportsPageSerializer(required=False, allow_null=True)  # 账单导出记录
    billing_period = BillingPeriodSerializer(required=False, allow_null=True)  # 账期
    billing_frequency = serializers.CharField(required=False, allow_null=True)  # 计费频率
    out_of_date = serializers.BooleanField(required=False, allow_null=True)  # 是否过期


# region 按账单编号查询账单、分类汇总和导出记录


class GetBillRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 账单编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetBillRequest if pb else None


class GetBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillSerializer(required=False, allow_null=True)  # 业务数据


class GetBillPayloadSerializer(GatewayPayloadSerializer):
    bill = GetBillResultSerializer(required=False, allow_null=True)  # 按账单编号查询账单、分类汇总和导出记录


class GetBillResponseSerializer(GatewayResponseSerializer):
    data = GetBillPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetBillResponse if pb else None


# endregion


class BillChargeReferenceSerializer(proto_serializers.ProtoSerializer):
    label = serializers.CharField(required=False, allow_null=True)  # 标签
    record_type = serializers.CharField(required=False, allow_null=True)  # 记录类型
    record_id = serializers.CharField(required=False, allow_null=True)  # 记录编号


class BillChargeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    bill_id = serializers.CharField(required=False, allow_null=True)  # 账单编号
    category = serializers.CharField(required=False, allow_null=True)  # 费用分类
    type = serializers.CharField(required=False, allow_null=True)  # 费用类型
    label = serializers.CharField(required=False, allow_null=True)  # 标签
    description = serializers.CharField(required=False, allow_null=True)  # 说明
    quantity = serializers.CharField(required=False, allow_null=True)  # 数量
    rate = serializers.CharField(required=False, allow_null=True)  # 费率
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    occurred_at = serializers.CharField(required=False, allow_null=True)  # 发生日期
    charged_for = BillChargeReferenceSerializer(required=False, allow_null=True)  # 计费对象


# region 按费用编号查询单条账单费用


class GetBillChargeRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 费用编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetBillChargeRequest if pb else None


class GetBillChargeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillChargeSerializer(required=False, allow_null=True)  # 业务数据


class GetBillChargePayloadSerializer(GatewayPayloadSerializer):
    bill_charge = GetBillChargeResultSerializer(required=False, allow_null=True)  # 按费用编号查询单条账单费用


class GetBillChargeResponseSerializer(GatewayResponseSerializer):
    data = GetBillChargePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetBillChargeResponse if pb else None


# endregion


class BillChargeEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillChargeSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class BillChargePageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = BillChargeEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


# region 按账单编号查询一页费用


class ListBillChargesRequestSerializer(proto_serializers.ProtoSerializer):
    bill_id = serializers.CharField(required=False, allow_null=True)  # 账单编号
    sort = serializers.CharField(required=False, allow_null=True)  # 排序字段
    before = serializers.CharField(required=False, allow_null=True)  # 前向边界游标
    after = serializers.CharField(required=False, allow_null=True)  # 后向边界游标
    first = serializers.IntegerField(min_value=1, max_value=100, required=False, allow_null=True)  # 向后取条数
    last = serializers.IntegerField(min_value=1, max_value=100, required=False, allow_null=True)  # 向前取条数
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListBillChargesRequest if pb else None

    def validate(self, attrs):
        if attrs.get("first") is not None and attrs.get("last") is not None:
            raise serializers.ValidationError("first 和 last 不能同时传入")
        return attrs


class ListBillChargesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillChargePageSerializer(required=False, allow_null=True)  # 业务数据


class ListBillChargesPayloadSerializer(GatewayPayloadSerializer):
    bill_charges = ListBillChargesResultSerializer(required=False, allow_null=True)  # 按账单编号查询一页费用


class ListBillChargesResponseSerializer(GatewayResponseSerializer):
    data = ListBillChargesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListBillChargesResponse if pb else None


# endregion

# region 按公开编号查询费率卡和当前费率首页


class BillingProfileCustomerSerializer(proto_serializers.ProtoSerializer):
    account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 客户名称


class BillingProfileRateCountSerializer(proto_serializers.ProtoSerializer):
    category = serializers.CharField(required=False, allow_null=True)  # 分类
    total = serializers.IntegerField(required=False, allow_null=True)  # 总数
    active = serializers.IntegerField(required=False, allow_null=True)  # 启用数量


class BillingProfileRateSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 费率编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    kind = serializers.CharField(required=False, allow_null=True)  # 费率种类
    name = serializers.CharField(required=False, allow_null=True)  # 费率名称
    category = serializers.CharField(required=False, allow_null=True)  # 分类
    billable_type = serializers.CharField(required=False, allow_null=True)  # 计费类型
    rate = serializers.CharField(required=False, allow_null=True)  # 费率
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
    is_default = serializers.BooleanField(required=False, allow_null=True)  # 是否默认


class BillingProfileRateEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillingProfileRateSerializer(required=False, allow_null=True)  # 费率
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class BillingProfileRateConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = BillingProfileRateEdgeSerializer(many=True, required=False, allow_null=True)  # 费率明细


class BillingProfileWithRatesSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    archived = serializers.BooleanField(required=False, allow_null=True)  # 已归档
    last_changed_at = serializers.CharField(required=False, allow_null=True)  # 最后变更时间
    customers = BillingProfileCustomerSerializer(many=True, required=False, allow_null=True)  # 客户列表
    rate_counts = BillingProfileRateCountSerializer(many=True, required=False, allow_null=True)  # 分类费率统计
    rates = BillingProfileRateConnectionSerializer(required=False, allow_null=True)  # 当前费率


class GetBillingProfileRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 费率卡编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetBillingProfileRequest if pb else None


class GetBillingProfileResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillingProfileWithRatesSerializer(required=False, allow_null=True)  # 业务数据


class GetBillingProfilePayloadSerializer(GatewayPayloadSerializer):
    billing_profile = GetBillingProfileResultSerializer(required=False, allow_null=True)  # 按公开编号查询费率卡和当前费率首页


class GetBillingProfileResponseSerializer(GatewayResponseSerializer):
    data = GetBillingProfilePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetBillingProfileResponse if pb else None


# endregion

# region 按客户、名称和归档状态查询费率卡首页


class BillingProfileSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    archived = serializers.BooleanField(required=False, allow_null=True)  # 已归档
    last_changed_at = serializers.CharField(required=False, allow_null=True)  # 最后变更时间
    customers = BillingProfileCustomerSerializer(many=True, required=False, allow_null=True)  # 客户列表
    rate_counts = BillingProfileRateCountSerializer(many=True, required=False, allow_null=True)  # 分类费率统计


class BillingProfileEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillingProfileSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class BillingProfileConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = BillingProfileEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListBillingProfilesRequestSerializer(proto_serializers.ProtoSerializer):
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 费率卡名称
    include_archived = serializers.BooleanField(required=False, allow_null=True)  # 包含归档记录
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListBillingProfilesRequest if pb else None


class ListBillingProfilesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillingProfileConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListBillingProfilesPayloadSerializer(GatewayPayloadSerializer):
    billing_profiles = ListBillingProfilesResultSerializer(required=False, allow_null=True)  # 按客户、名称和归档状态查询费率卡首页


class ListBillingProfilesResponseSerializer(GatewayResponseSerializer):
    data = ListBillingProfilesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListBillingProfilesResponse if pb else None


# endregion

# region 按日期、客户、状态及过期标志查询账单首页


class BillEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class BillConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = BillEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListBillsRequestSerializer(proto_serializers.ProtoSerializer):
    from_date = serializers.CharField(required=False, allow_null=True)  # 开始时间
    to_date = serializers.CharField(required=False, allow_null=True)  # 结束时间
    status = serializers.CharField(required=False, allow_null=True)  # 账单状态
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    out_of_date = serializers.BooleanField(required=False, allow_null=True)  # 已过期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间范围，保留调用方原始时区。"""
        bounds = [serializers.DateTimeField().run_validation(attrs[key])
                  for key in ("from_date", "to_date") if attrs.get(key)]
        if len(bounds) == 2 and bounds[0] > bounds[1]:
            raise serializers.ValidationError("开始时间不能晚于结束时间")
        return attrs

    class Meta:
        proto_class = pb.ListBillsRequest if pb else None


class ListBillsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = BillConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListBillsPayloadSerializer(GatewayPayloadSerializer):
    bills = ListBillsResultSerializer(required=False, allow_null=True)  # 按日期、客户、状态及过期标志查询账单首页


class ListBillsResponseSerializer(GatewayResponseSerializer):
    data = ListBillsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListBillsResponse if pb else None


# endregion


# region 查询指定履约账单

class GetFulfillmentInvoiceRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.GetFulfillmentInvoiceRequest if pb else None


class FulfillmentInvoiceShippingItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    invoice_id = serializers.CharField(required=False, allow_null=True)  # 发票编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    shipping_rate = serializers.CharField(required=False, allow_null=True)  # 配送费率
    processing_fee = serializers.CharField(required=False, allow_null=True)  # 处理费
    picking_fee = serializers.CharField(required=False, allow_null=True)  # 拣货费
    overcharge_fee = serializers.CharField(required=False, allow_null=True)  # 超额费用
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class FulfillmentInvoiceShippingItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceShippingItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceShippingItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceShippingItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillmentInvoiceInboundShippingItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    invoice_id = serializers.CharField(required=False, allow_null=True)  # 发票编号
    purchase_order_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class FulfillmentInvoiceInboundShippingItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceInboundShippingItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceInboundShippingItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceInboundShippingItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillmentInvoiceReturnItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    invoice_id = serializers.CharField(required=False, allow_null=True)  # 发票编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    rma_id = serializers.CharField(required=False, allow_null=True)  # 退货授权ID
    rma_label_id = serializers.CharField(required=False, allow_null=True)  # 退货面单编号
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    shipping_rate = serializers.CharField(required=False, allow_null=True)  # 配送费率
    picking_fee = serializers.CharField(required=False, allow_null=True)  # 拣货费
    inspection_fee = serializers.CharField(required=False, allow_null=True)  # 检验费
    restocking_fee = serializers.CharField(required=False, allow_null=True)  # 重新入库费
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class FulfillmentInvoiceReturnItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceReturnItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceReturnItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceReturnItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillmentInvoiceReturnFulfillmentItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    invoice_id = serializers.CharField(required=False, allow_null=True)  # 发票编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    rma_id = serializers.CharField(required=False, allow_null=True)  # 退货授权ID
    rma_label_id = serializers.CharField(required=False, allow_null=True)  # 退货面单编号
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    sub_total_amount = serializers.CharField(required=False, allow_null=True)  # 小计金额
    picking_fee = serializers.CharField(required=False, allow_null=True)  # 拣货费
    inspection_fee = serializers.CharField(required=False, allow_null=True)  # 检验费
    restocking_fee = serializers.CharField(required=False, allow_null=True)  # 重新入库费
    fulfillment_taxes = serializers.CharField(required=False, allow_null=True)  # 履约税额
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class FulfillmentInvoiceReturnFulfillmentItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceReturnFulfillmentItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceReturnFulfillmentItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceReturnFulfillmentItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillmentInvoiceStorageItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    invoice_id = serializers.CharField(required=False, allow_null=True)  # 发票编号
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class FulfillmentInvoiceStorageItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceStorageItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceStorageItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceStorageItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillmentInvoiceSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    stripe_charge_id = serializers.CharField(required=False, allow_null=True)  # Stripe 扣款编号
    stripe_invoice_id = serializers.CharField(required=False, allow_null=True)  # Stripe 发票编号
    stripe_invoice_number = serializers.CharField(required=False, allow_null=True)  # Stripe 发票号
    stripe_invoice_status = serializers.CharField(required=False, allow_null=True)  # Stripe 发票状态
    stripe_invoice_url = serializers.CharField(required=False, allow_null=True)  # Stripe 发票链接
    stripe_next_payment_attempt = serializers.CharField(required=False, allow_null=True)  # Stripe 下次尝试扣款时间
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    cc_info = serializers.CharField(required=False, allow_null=True)  # 信用卡信息
    amount = serializers.CharField(required=False, allow_null=True)  # 金额
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    shipping_items = FulfillmentInvoiceShippingItemConnectionSerializer(required=False, allow_null=True)  # 发货费用明细分页
    inbound_shipping_items = FulfillmentInvoiceInboundShippingItemConnectionSerializer(required=False, allow_null=True)  # 入库费用明细分页
    returns_items = FulfillmentInvoiceReturnItemConnectionSerializer(required=False, allow_null=True)  # 退货费用明细分页
    returns_fulfillment_items = FulfillmentInvoiceReturnFulfillmentItemConnectionSerializer(required=False, allow_null=True)  # 退货履约费用明细分页
    storage_items = FulfillmentInvoiceStorageItemConnectionSerializer(required=False, allow_null=True)  # 仓储费用明细分页


class GetFulfillmentInvoiceResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = FulfillmentInvoiceSerializer(required=False, allow_null=True)  # 业务数据


class GetFulfillmentInvoicePayloadSerializer(GatewayPayloadSerializer):
    fulfillment_invoice = GetFulfillmentInvoiceResultSerializer(required=False, allow_null=True)  # 查询指定履约账单


class GetFulfillmentInvoiceResponseSerializer(GatewayResponseSerializer):
    data = GetFulfillmentInvoicePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetFulfillmentInvoiceResponse if pb else None

# endregion


# region 查询履约账单列表

class ListFulfillmentInvoicesRequestSerializer(MutationInput):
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
        proto_class = pb.ListFulfillmentInvoicesRequest if pb else None


class FulfillmentInvoiceEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillmentInvoiceSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillmentInvoiceConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillmentInvoiceEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListFulfillmentInvoicesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = FulfillmentInvoiceConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListFulfillmentInvoicesPayloadSerializer(GatewayPayloadSerializer):
    fulfillment_invoices = ListFulfillmentInvoicesResultSerializer(required=False, allow_null=True)  # 查询履约账单列表


class ListFulfillmentInvoicesResponseSerializer(GatewayResponseSerializer):
    data = ListFulfillmentInvoicesPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListFulfillmentInvoicesResponse if pb else None

# endregion


# region 为账单添加临时费用

class AddBillAdHocChargeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明
    occurred_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发生时间
    labor_unit_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工时单位编号
    unit_amount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 单位数量
    rate = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费率
    bill_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 账单编号
    mandatory = ('customer_account_id', 'name', 'description', 'occurred_at', 'labor_unit_id', 'unit_amount', 'rate')
    formats = {'occurred_at': 'ISODateTime', 'unit_amount': 'Decimal', 'rate': 'Decimal'}


class AddBillAdHocChargeRequestSerializer(MutationInput):
    data = AddBillAdHocChargeInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.AddBillAdHocChargeRequest if pb else None


class AddBillAdHocChargeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    charge = AdHocChargeSerializer(required=False, allow_null=True)  # 临时费用明细


class AddBillAdHocChargePayloadSerializer(GatewayPayloadSerializer):
    bill_add_ad_hoc_charge = AddBillAdHocChargeResultSerializer(required=False, allow_null=True)  # 为账单添加临时费用


class AddBillAdHocChargeResponseSerializer(GatewayResponseSerializer):
    data = AddBillAdHocChargePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.AddBillAdHocChargeResponse if pb else None

# endregion


# region 创建账单

class CreateBillInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    start_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 计费周期起始时间
    end_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 计费周期结束时间
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    mandatory = ('customer_account_id', 'start_date', 'end_date')
    formats = {'start_date': 'ISODateTime', 'end_date': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("start_date") is not None and attrs.get("end_date") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["start_date"])
            upper = serializers.DateTimeField().run_validation(attrs["end_date"])
            if lower > upper:
                raise serializers.ValidationError({"end_date": "结束时间不能早于开始时间"})
        return attrs


class CreateBillRequestSerializer(MutationInput):
    data = CreateBillInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateBillRequest if pb else None


class CreateBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    bill = BillSerializer(required=False, allow_null=True)  # 按账单编号查询账单、分类汇总和导出记录


class CreateBillPayloadSerializer(GatewayPayloadSerializer):
    bill_create = CreateBillResultSerializer(required=False, allow_null=True)  # 创建账单


class CreateBillResponseSerializer(GatewayResponseSerializer):
    data = CreateBillPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateBillResponse if pb else None

# endregion


# region 删除账单

class DeleteBillInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    mandatory = ('id',)


class DeleteBillRequestSerializer(MutationInput):
    data = DeleteBillInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.DeleteBillRequest if pb else None


class DeleteBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class DeleteBillPayloadSerializer(GatewayPayloadSerializer):
    bill_delete = DeleteBillResultSerializer(required=False, allow_null=True)  # 删除账单


class DeleteBillResponseSerializer(GatewayResponseSerializer):
    data = DeleteBillPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.DeleteBillResponse if pb else None

# endregion


# region 创建账单导出任务

class CreateBillExportInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    bill_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 账单编号
    file_types = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=False), allow_empty=False, required=False, allow_null=True)  # 账单导出类型列表
    mandatory = ('bill_id', 'file_types')
    choices = {'file_types': ['CATEGORY_SUMMARY', 'COST_SUMMARY', 'CHARGES_LIST']}


class CreateBillExportRequestSerializer(MutationInput):
    data = CreateBillExportInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateBillExportRequest if pb else None


class CreateBillExportResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    bill_exports = BillExportsSerializer(many=True, required=False, allow_null=True)  # 账单导出记录


class CreateBillExportPayloadSerializer(GatewayPayloadSerializer):
    bill_export_create = CreateBillExportResultSerializer(required=False, allow_null=True)  # 创建账单导出任务


class CreateBillExportResponseSerializer(GatewayResponseSerializer):
    data = CreateBillExportPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateBillExportResponse if pb else None

# endregion


# region 重新计算账单费用

class RecalculateBillInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    mandatory = ('id',)


class RecalculateBillRequestSerializer(MutationInput):
    data = RecalculateBillInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.RecalculateBillRequest if pb else None


class RecalculateBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    bill = BillSerializer(required=False, allow_null=True)  # 按账单编号查询账单、分类汇总和导出记录


class RecalculateBillPayloadSerializer(GatewayPayloadSerializer):
    bill_recalculate = RecalculateBillResultSerializer(required=False, allow_null=True)  # 重新计算账单费用


class RecalculateBillResponseSerializer(GatewayResponseSerializer):
    data = RecalculateBillPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.RecalculateBillResponse if pb else None

# endregion


# region 提交账单

class SubmitBillInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    mandatory = ('id',)


class SubmitBillRequestSerializer(MutationInput):
    data = SubmitBillInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.SubmitBillRequest if pb else None


class SubmitBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class SubmitBillPayloadSerializer(GatewayPayloadSerializer):
    bill_submit = SubmitBillResultSerializer(required=False, allow_null=True)  # 提交账单


class SubmitBillResponseSerializer(GatewayResponseSerializer):
    data = SubmitBillPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.SubmitBillResponse if pb else None

# endregion


# region 更新账单信息

class UpdateBillInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 状态
    mandatory = ('id', 'status')
    choices = {'status': ['draft', 'paid', 'finalize']}


class UpdateBillRequestSerializer(MutationInput):
    data = UpdateBillInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.UpdateBillRequest if pb else None


class UpdateBillResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class UpdateBillPayloadSerializer(GatewayPayloadSerializer):
    bill_update = UpdateBillResultSerializer(required=False, allow_null=True)  # 更新账单信息


class UpdateBillResponseSerializer(GatewayResponseSerializer):
    data = UpdateBillPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.UpdateBillResponse if pb else None

# endregion


# region 更新账单临时费用

class UpdateBillAdHocChargeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    adhoc_charge_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 临时费用编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明
    occurred_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发生时间
    labor_unit_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工时单位编号
    unit_amount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 单位数量
    rate = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费率
    mandatory = ('adhoc_charge_id',)
    formats = {'occurred_at': 'ISODateTime', 'unit_amount': 'Decimal', 'rate': 'Decimal'}


class UpdateBillAdHocChargeRequestSerializer(MutationInput):
    data = UpdateBillAdHocChargeInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.UpdateBillAdHocChargeRequest if pb else None


class UpdateBillAdHocChargeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    charge = AdHocChargeSerializer(required=False, allow_null=True)  # 临时费用明细


class UpdateBillAdHocChargePayloadSerializer(GatewayPayloadSerializer):
    bill_update_ad_hoc_charge = UpdateBillAdHocChargeResultSerializer(required=False, allow_null=True)  # 更新账单临时费用


class UpdateBillAdHocChargeResponseSerializer(GatewayResponseSerializer):
    data = UpdateBillAdHocChargePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.UpdateBillAdHocChargeResponse if pb else None

# endregion
