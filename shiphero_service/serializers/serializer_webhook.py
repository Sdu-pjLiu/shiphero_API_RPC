from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers
from datetime import timedelta, timezone
from django.utils.timezone import now
from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    DynamicValueField,
    Int64Field,
    PageInfoSerializer,
    pb,
)


# region 按客户查询回调订阅首页


class WebhookSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 订阅编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    url = serializers.CharField(required=False, allow_null=True)  # 地址
    source = serializers.CharField(required=False, allow_null=True)  # 来源
    enabled = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
    health = serializers.CharField(required=False, allow_null=True)  # 健康状态
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    last_enabled_change = serializers.CharField(required=False, allow_null=True)  # 最后启停时间
    shared_signature_secret = serializers.CharField(required=False, allow_null=True)  # 签名密钥


class WebhookEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WebhookSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class WebhookConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WebhookEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListWebhooksRequestSerializer(proto_serializers.ProtoSerializer):
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListWebhooksRequest if pb else None


class ListWebhooksResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WebhookConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListWebhooksPayloadSerializer(GatewayPayloadSerializer):
    webhooks = ListWebhooksResultSerializer(required=False, allow_null=True)  # 按客户查询回调订阅首页


class ListWebhooksResponseSerializer(GatewayResponseSerializer):
    data = ListWebhooksPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListWebhooksResponse if pb else None


# endregion


# region 按订阅和UTC时间范围查询回调日志


class WebhookCallLogSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 日志编号
    webhook_type = serializers.CharField(required=False, allow_null=True)  # 回调类型
    url = serializers.CharField(required=False, allow_null=True)  # 地址
    timestamp = serializers.CharField(required=False, allow_null=True)  # 时间
    status_code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    response = DynamicValueField(required=False, allow_null=True)  # 响应内容


class WebhookCallLogEdgeSerializer(proto_serializers.ProtoSerializer):
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标
    node = WebhookCallLogSerializer(required=False, allow_null=True)  # 日志


class WebhookCallLogPageInfoSerializer(proto_serializers.ProtoSerializer):
    has_next_page = serializers.BooleanField(required=False, allow_null=True)  # 有下一页
    has_previous_page = serializers.BooleanField(required=False, allow_null=True)  # 有上一页
    start_cursor = serializers.CharField(required=False, allow_null=True)  # 起始游标
    end_cursor = serializers.CharField(required=False, allow_null=True)  # 结束游标


class WebhookCallLogPageSerializer(proto_serializers.ProtoSerializer):
    edges = WebhookCallLogEdgeSerializer(many=True, required=False, allow_null=True)  # 日志列表
    page_info = WebhookCallLogPageInfoSerializer(required=False, allow_null=True)  # 分页信息


class ListWebhooksCallLogsRequestSerializer(proto_serializers.ProtoSerializer):
    webhook_id = serializers.CharField(required=False, allow_null=True)  # 订阅编号
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始时间
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束时间
    first = serializers.IntegerField(required=False, allow_null=True)  # 页大小
    after = serializers.CharField(required=False, allow_null=True)  # 游标
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """按上游的 UTC 默认区间校验，未传的时间不写入请求。"""
        if attrs.get("first") is not None and not 1 <= attrs["first"] <= 100:
            raise serializers.ValidationError({"first": "页大小应为 1 到 100"})
        parser = serializers.DateTimeField(default_timezone=timezone.utc)
        end = parser.run_validation(attrs["date_to"]) if attrs.get("date_to") else now()
        if attrs.get("date_from"):
            start = parser.run_validation(attrs["date_from"])
            if not timedelta() <= end - start <= timedelta(days=7):
                raise serializers.ValidationError("开始时间不能晚于结束时间，区间最多一周")
        return attrs

    class Meta:
        proto_class = pb.ListWebhooksCallLogsRequest if pb else None


class ListWebhooksCallLogsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WebhookCallLogPageSerializer(required=False, allow_null=True)  # 业务数据


class ListWebhooksCallLogsPayloadSerializer(GatewayPayloadSerializer):
    webhooks_call_logs = ListWebhooksCallLogsResultSerializer(required=False, allow_null=True)  # 按订阅和UTC时间范围查询回调日志


class ListWebhooksCallLogsResponseSerializer(GatewayResponseSerializer):
    data = ListWebhooksCallLogsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListWebhooksCallLogsResponse if pb else None


# endregion


# region 注册回调订阅


class CreateWebhookInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订阅名称
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 回调地址
    enabled = serializers.BooleanField(required=False, allow_null=True)  # 启用
    shop_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺名

    mandatory = ["name","url"]
    formats = {"url":"URL"}


class CreateWebhookRequestSerializer(MutationInput):
    data = CreateWebhookInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateWebhookRequest if pb else None


class CreateWebhookResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    webhook = WebhookSerializer(required=False, allow_null=True)  # 写入结果


class CreateWebhookPayloadSerializer(GatewayPayloadSerializer):
    webhook_create = CreateWebhookResultSerializer(required=False, allow_null=True)  # 注册回调订阅


class CreateWebhookResponseSerializer(GatewayResponseSerializer):
    data = CreateWebhookPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateWebhookResponse if pb else None


# endregion

# region 按名称删除回调订阅


class DeleteWebhookInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订阅名称
    shop_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺名

    mandatory = ["name"]


class DeleteWebhookRequestSerializer(MutationInput):
    data = DeleteWebhookInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteWebhookRequest if pb else None


class DeleteWebhookResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class DeleteWebhookPayloadSerializer(GatewayPayloadSerializer):
    webhook_delete = DeleteWebhookResultSerializer(required=False, allow_null=True)  # 按名称删除回调订阅


class DeleteWebhookResponseSerializer(GatewayResponseSerializer):
    data = DeleteWebhookPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteWebhookResponse if pb else None


# endregion

# region 按编号停用回调订阅


class DisableWebhookInputSerializer(MutationInput):
    webhook_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订阅编号

    mandatory = ["webhook_id"]


class DisableWebhookRequestSerializer(MutationInput):
    data = DisableWebhookInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DisableWebhookRequest if pb else None


class DisableWebhookResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    webhook = WebhookSerializer(required=False, allow_null=True)  # 写入结果


class DisableWebhookPayloadSerializer(GatewayPayloadSerializer):
    webhook_disable = DisableWebhookResultSerializer(required=False, allow_null=True)  # 按编号停用回调订阅


class DisableWebhookResponseSerializer(GatewayResponseSerializer):
    data = DisableWebhookPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DisableWebhookResponse if pb else None


# endregion

# region 按编号启用回调订阅


class EnableWebhookInputSerializer(MutationInput):
    webhook_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订阅编号

    mandatory = ["webhook_id"]


class EnableWebhookRequestSerializer(MutationInput):
    data = EnableWebhookInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.EnableWebhookRequest if pb else None


class EnableWebhookResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    webhook = WebhookSerializer(required=False, allow_null=True)  # 写入结果


class EnableWebhookPayloadSerializer(GatewayPayloadSerializer):
    webhook_enable = EnableWebhookResultSerializer(required=False, allow_null=True)  # 按编号启用回调订阅


class EnableWebhookResponseSerializer(GatewayResponseSerializer):
    data = EnableWebhookPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.EnableWebhookResponse if pb else None


# endregion

# region 更新订阅回调地址


class UpdateUrlWebhookInputSerializer(MutationInput):
    webhook_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订阅编号
    new_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 新地址

    mandatory = ["webhook_id","new_url"]
    formats = {"new_url":"URL"}


class UpdateWebhookUrlRequestSerializer(MutationInput):
    data = UpdateUrlWebhookInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWebhookUrlRequest if pb else None


class UpdateWebhookUrlResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    webhook = WebhookSerializer(required=False, allow_null=True)  # 写入结果


class UpdateWebhookUrlPayloadSerializer(GatewayPayloadSerializer):
    webhook_update_url = UpdateWebhookUrlResultSerializer(required=False, allow_null=True)  # 更新订阅回调地址


class UpdateWebhookUrlResponseSerializer(GatewayResponseSerializer):
    data = UpdateWebhookUrlPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateWebhookUrlResponse if pb else None


# endregion
