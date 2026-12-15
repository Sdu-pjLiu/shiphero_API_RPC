"""全部 RPC 共用的转发结果、错误与原始上游响应。"""
import math

from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.serializer_fields import BytesField, DoubleField, DynamicValueField, Int64Field


class ForwardPathSegmentSerializer(proto_serializers.ProtoSerializer):
    field = serializers.CharField(required=False, allow_null=True)  # 响应字段名，与下标二选一
    index = Int64Field(required=False, allow_null=True)  # 从零开始的数组下标


class ForwardResponsePathSerializer(proto_serializers.ProtoSerializer):
    segments = ForwardPathSegmentSerializer(many=True, required=False, allow_null=True)  # 从上游 data 开始的路径


class ForwardSourceLocationSerializer(proto_serializers.ProtoSerializer):
    line = serializers.IntegerField(required=False, allow_null=True)  # 文档行号
    column = serializers.IntegerField(required=False, allow_null=True)  # 文档列号


class ForwardErrorDetailSerializer(proto_serializers.ProtoSerializer):
    code = Int64Field(required=False, allow_null=True)  # 上游原始数字错误码
    message = serializers.CharField(required=False, allow_null=True)  # 上游校验说明


class ForwardCreditFailureSerializer(proto_serializers.ProtoSerializer):
    required_credits = Int64Field(required=False, allow_null=True)  # 请求所需额度
    remaining_credits = Int64Field(required=False, allow_null=True)  # 当前剩余额度
    time_remaining = serializers.CharField(required=False, allow_null=True)  # 上游等待说明及单位


class ForwardErrorSerializer(proto_serializers.ProtoSerializer):
    source = serializers.CharField(required=False, allow_null=True)  # 错误来源
    kind = serializers.CharField(required=False, allow_null=True)  # 错误类别，仅用于展示
    upstream_code = Int64Field(required=False, allow_null=True)  # ShipHero 原始数字码
    symbolic_code = serializers.CharField(required=False, allow_null=True)  # 上游字符串扩展错误码
    message = serializers.CharField(required=False, allow_null=True)  # 上游说明或本地失败说明
    operation = serializers.CharField(required=False, allow_null=True)  # 上游错误中的操作名
    field = serializers.CharField(required=False, allow_null=True)  # 上游错误中的字段名
    request_id = serializers.CharField(required=False, allow_null=True)  # 上游错误请求编号
    details = ForwardErrorDetailSerializer(many=True, required=False, allow_null=True)  # 上游校验明细
    path = ForwardPathSegmentSerializer(many=True, required=False, allow_null=True)  # 上游提供的错误路径
    locations = ForwardSourceLocationSerializer(many=True, required=False, allow_null=True)  # GraphQL 文档位置
    credits = ForwardCreditFailureSerializer(required=False, allow_null=True)  # 额度错误中的原始信息
    additional_extensions = DynamicValueField(required=False, allow_null=True)  # 安全可表示的上游附加诊断
    details_total = Int64Field(required=False, allow_null=True)  # 原始校验明细数量
    validation_errors = DynamicValueField(required=False, allow_null=True)  # 本地参数校验的完整字段及错误码


class ForwardWarningSerializer(proto_serializers.ProtoSerializer):
    kind = serializers.CharField(required=False, allow_null=True)  # 警告类别
    code = serializers.CharField(required=False, allow_null=True)  # 上游警告码
    message = serializers.CharField(required=False, allow_null=True)  # 警告说明
    field_id = serializers.CharField(required=False, allow_null=True)  # 类型与字段标识
    parent_type = serializers.CharField(required=False, allow_null=True)  # GraphQL 父类型
    field = serializers.CharField(required=False, allow_null=True)  # 字段名
    required_scopes = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 上游要求的权限列表
    occurrences = Int64Field(required=False, allow_null=True)  # 上游汇总次数


class ForwardUserQuotaSerializer(proto_serializers.ProtoSerializer):
    credits_remaining = Int64Field(required=False, allow_null=True)  # 当前响应中的剩余额度
    max_available = Int64Field(required=False, allow_null=True)  # 当前响应中的账户容量
    increment_rate = Int64Field(required=False, allow_null=True)  # 每秒恢复额度
    is_expired = serializers.BooleanField(required=False, allow_null=True)  # 账户是否到期
    expiration_date = serializers.CharField(required=False, allow_null=True)  # 到期日期
    time_remaining = serializers.CharField(required=False, allow_null=True)  # 账户剩余有效期说明


class ForwardThrottlingSerializer(proto_serializers.ProtoSerializer):
    estimated_complexity = Int64Field(required=False, allow_null=True)  # 预估复杂度
    cost = Int64Field(required=False, allow_null=True)  # 实际额度消耗
    user_quota = ForwardUserQuotaSerializer(required=False, allow_null=True)  # 上游当前额度
    cost_detail = DynamicValueField(required=False, allow_null=True)  # 动态费用明细


class ForwardRetrySerializer(proto_serializers.ProtoSerializer):
    disposition = serializers.CharField(required=False, allow_null=True)  # 预留给调用方约定的重试策略
    automatic_retry_allowed = serializers.BooleanField(required=False, allow_null=True)  # 中转服务不自动重试
    minimum_delay_ms = Int64Field(required=False, allow_null=True)  # 预留的等待下限
    reason = serializers.CharField(required=False, allow_null=True)  # 预留的策略原因
    capacity_max_available = Int64Field(required=False, allow_null=True)  # 预留的容量观察值
    capacity_observed_unix_ms = Int64Field(required=False, allow_null=True)  # 预留的容量观察时间
    capacity_source = serializers.CharField(required=False, allow_null=True)  # 预留的容量观察来源


class ForwardHeaderSerializer(proto_serializers.ProtoSerializer):
    name = serializers.CharField(required=False, allow_null=True)  # 上游响应头名称
    value = serializers.CharField(required=False, allow_null=True)  # 上游响应头原值，保留重复项


class ForwardRawResponseSerializer(proto_serializers.ProtoSerializer):
    status_code = serializers.IntegerField(required=False, allow_null=True)  # 实际上游 HTTP 状态
    headers = ForwardHeaderSerializer(many=True, required=False, allow_null=True)  # 完整响应头列表
    body = BytesField(required=False, allow_null=True)  # 保留 Content-Encoding 的完整或已接收的上游实体字节
    body_decoded = serializers.BooleanField(required=False, allow_null=True)  # 是否已做内容解码，当前原始转发为 false
    body_complete = serializers.BooleanField(required=False, allow_null=True)  # 响应实体是否完整接收
    http_version = serializers.CharField(required=False, allow_null=True)  # 上游 HTTP 版本
    reason_phrase = serializers.CharField(required=False, allow_null=True)  # 上游 HTTP 状态说明


class ForwardMetaSerializer(proto_serializers.ProtoSerializer):
    trace_id = serializers.CharField(required=False, allow_null=True)  # 本地 RPC 追踪编号
    upstream_http_status = serializers.IntegerField(required=False, allow_null=True)  # 已接收到的上游 HTTP 状态
    outcome = serializers.CharField(required=False, allow_null=True)  # 成功、部分结果或失败
    errors = ForwardErrorSerializer(many=True, required=False, allow_null=True)  # 全部上游及必要的本地错误
    warnings = ForwardWarningSerializer(many=True, required=False, allow_null=True)  # 字段权限及解析警告
    retry = ForwardRetrySerializer(required=False, allow_null=True)  # 中转层不制定重试策略，此字段缺省
    throttling = ForwardThrottlingSerializer(required=False, allow_null=True)  # 上游额度及复杂度信息
    mutation_outcome = serializers.CharField(required=False, allow_null=True)  # 可观察的写入结果状态
    attempt_count = serializers.IntegerField(required=False, allow_null=True)  # 实际发起的上游请求次数
    data_state = serializers.CharField(required=False, allow_null=True)  # 业务数据的可用状态
    null_paths = ForwardResponsePathSerializer(many=True, required=False, allow_null=True)  # 上游显式空值位置
    upstream_request_ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 全部上游请求编号
    primary_error_index = serializers.IntegerField(required=False, allow_null=True)  # 外层摘要使用的错误下标
    failure_phase = serializers.CharField(required=False, allow_null=True)  # 失败发生阶段
    additional_extensions = DynamicValueField(required=False, allow_null=True)  # 可安全表示的其余上游扩展
    diagnostics_truncated = serializers.BooleanField(required=False, allow_null=True)  # 结构化诊断存在无法表示的字段，完整值仍在原始实体中
    errors_total = Int64Field(required=False, allow_null=True)  # 归一化错误总数
    raw_response = ForwardRawResponseSerializer(required=False, allow_null=True)  # 保留上游完整响应供调用方处理


def check_representation(field, value, path="data"):
    """防止强类型转换悄悄改变上游值；无法表示时交由原始响应承载。"""
    if value is None:
        return
    if isinstance(field, (serializers.ListSerializer, serializers.ListField)):
        if not isinstance(value, list):
            raise ValueError(f"{path}: expected list")
        for index, item in enumerate(value):
            if item is None:
                raise ValueError(f"{path}[{index}]: null repeated element")
            check_representation(field.child, item, f"{path}[{index}]")
    elif isinstance(field, serializers.BaseSerializer):
        if not isinstance(value, dict):
            raise ValueError(f"{path}: expected object")
        unknown = set(value) - set(field.fields)
        if unknown:
            raise ValueError(f"{path}: unmapped upstream fields {sorted(unknown)}")
        for key, child in field.fields.items():
            if key in value:
                check_representation(child, value[key], path + "." + key)
    elif isinstance(field, DynamicValueField):
        from proj_utils.shiphero_response import json_value_is_safe
        if not json_value_is_safe(value):
            raise ValueError(f"{path}: unsafe JSON numeric precision")
    elif isinstance(field, serializers.BooleanField):
        if type(value) is not bool:
            raise ValueError(f"{path}: expected boolean")
    elif isinstance(field, serializers.IntegerField):
        bits = 64 if isinstance(field, Int64Field) else 32
        if type(value) is not int or not -(2 ** (bits - 1)) <= value < 2 ** (bits - 1):
            raise ValueError(f"{path}: integer range")
    elif isinstance(field, (DoubleField, serializers.FloatField)):
        if type(value) not in (float, int) or not math.isfinite(value):
            raise ValueError(f"{path}: expected finite number")
    elif isinstance(field, serializers.CharField) and not isinstance(value, str):
        raise ValueError(f"{path}: expected string")


class GatewayPayloadSerializer(proto_serializers.ProtoSerializer):
    """原查询节点与转发详情共同放入 data，成功和失败保持相同类型。"""

    request_id = serializers.CharField(required=False, allow_null=True)  # 本次主上游请求编号，没有时缺省
    meta = ForwardMetaSerializer(required=False, allow_null=True)  # 完整转发及失败元数据


class GatewayResponseSerializer(proto_serializers.ProtoSerializer):
    """根节点仅包含 code/msg/data/count，业务数据保持各接口自己的类型。"""

    code = serializers.IntegerField(required=False, allow_null=True)  # 中转结果摘要码
    msg = serializers.CharField(required=False, allow_null=True)  # 结果摘要说明
    count = Int64Field(required=False, allow_null=True)  # 主集合总数；未知或不适用时缺省

    def to_representation(self, instance):
        if instance.get("data") is not None:
            check_representation(self.fields["data"], instance["data"])
        return omit_absent(super().to_representation(instance), instance)


def omit_absent(representation, original):
    """保留真实 presence，避免缺省 JSON Value 被意外补为显式 null。"""
    if isinstance(representation, dict) and isinstance(original, dict):
        return {key: omit_absent(value, original[key]) for key, value in representation.items() if key in original}
    if isinstance(representation, list) and isinstance(original, list):
        if len(representation) != len(original):
            raise ValueError("response list cardinality changed")
        return [omit_absent(value, source) for value, source in zip(representation, original)]
    return representation
