from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.serializer_order import Int64Field, PageInfoSerializer, pb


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


class ListAdHocChargesPayloadSerializer(proto_serializers.ProtoSerializer):
    ad_hoc_charges = ListAdHocChargesResultSerializer(required=False, allow_null=True)  # 按编号、客户、账单或日期查询一页临时费用


class ListAdHocChargesResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误追踪编号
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


class GetBillPayloadSerializer(proto_serializers.ProtoSerializer):
    bill = GetBillResultSerializer(required=False, allow_null=True)  # 按账单编号查询账单、分类汇总和导出记录


class GetBillResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误追踪编号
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


class GetBillChargePayloadSerializer(proto_serializers.ProtoSerializer):
    bill_charge = GetBillChargeResultSerializer(required=False, allow_null=True)  # 按费用编号查询单条账单费用


class GetBillChargeResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误追踪编号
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


class ListBillChargesPayloadSerializer(proto_serializers.ProtoSerializer):
    bill_charges = ListBillChargesResultSerializer(required=False, allow_null=True)  # 按账单编号查询一页费用


class ListBillChargesResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误追踪编号
    data = ListBillChargesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListBillChargesResponse if pb else None


# endregion
