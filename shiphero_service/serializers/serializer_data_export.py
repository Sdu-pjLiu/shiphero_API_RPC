from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""数据导出接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    Int64Field,
    pb,
)


# region 查询数据导出任务及文件


class ListDataExportsRequestSerializer(MutationInput):
    export_types = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=False), required=False, allow_null=True)  # 导出类型列表
    timestamp_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包含的导出起点
    timestamp_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 不包含的导出终点
    modules = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=False), required=False, allow_null=True)  # 导出模块列表
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('export_types',)
    formats = {'timestamp_from': 'ISODateTime', 'timestamp_to': 'ISODateTime'}
    choices = {'export_types': ['FULL', 'DELTA'], 'modules': ['ORDERS', 'SHIPMENTS', 'RETURNS', 'PRODUCTS', 'INVENTORY', 'PURCHASE_ORDERS', 'THREEPL', 'USERS', 'LABOR', 'LVK', 'WHOLESALE']}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("timestamp_to") is not None and attrs.get("timestamp_from") is None:
            raise serializers.ValidationError({"timestamp_from": "提供 timestamp_to 时必须同时提供 timestamp_from"})
        if attrs.get("timestamp_from") is not None and attrs.get("timestamp_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["timestamp_from"])
            upper = serializers.DateTimeField().run_validation(attrs["timestamp_to"])
            if lower > upper:
                raise serializers.ValidationError({"timestamp_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.ListDataExportsRequest if pb else None


class DataExportTableFileSerializer(proto_serializers.ProtoSerializer):
    signed_url = serializers.CharField(required=False, allow_null=True)  # 带签名的文件下载地址
    size = Int64Field(required=False, allow_null=True)  # 文件字节数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class DataExportTableSerializer(proto_serializers.ProtoSerializer):
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    files = DataExportTableFileSerializer(many=True, required=False, allow_null=True)  # 导出文件列表


class DataExportModuleSerializer(proto_serializers.ProtoSerializer):
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    tables = DataExportTableSerializer(many=True, required=False, allow_null=True)  # 导出表列表


class DataExportRunSerializer(proto_serializers.ProtoSerializer):
    run_id = serializers.CharField(required=False, allow_null=True)  # 导出批次标识
    modules = DataExportModuleSerializer(many=True, required=False, allow_null=True)  # 导出模块列表


class DataExportSerializer(proto_serializers.ProtoSerializer):
    full = DataExportRunSerializer(many=True, required=False, allow_null=True)  # 完整导出批次列表
    delta = DataExportRunSerializer(many=True, required=False, allow_null=True)  # 增量导出批次列表


class ListDataExportsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = DataExportSerializer(required=False, allow_null=True)  # 业务数据


class ListDataExportsPayloadSerializer(GatewayPayloadSerializer):
    data_exports = ListDataExportsResultSerializer(required=False, allow_null=True)  # 查询数据导出任务及文件


class ListDataExportsResponseSerializer(GatewayResponseSerializer):
    data = ListDataExportsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListDataExportsResponse if pb else None

# endregion


# region 查询LakeHero 数据导出信息

class GetLakeheroDataExportRequestSerializer(MutationInput):
    date = serializers.RegexField(regex=r"\A[0-9]{4}-[0-9]{2}-[0-9]{2}\Z", allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # YYYY-MM-DD 格式的导出日期
    run_hour_utc = serializers.IntegerField(required=False, allow_null=True)  # UTC 导出批次小时
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'date': 'Date'}

    class Meta:
        proto_class = pb.GetLakeheroDataExportRequest if pb else None


class DataExportFileSerializer(proto_serializers.ProtoSerializer):
    table_name = serializers.CharField(required=False, allow_null=True)  # 数据表名称
    signed_url = serializers.CharField(required=False, allow_null=True)  # 带签名的文件下载地址
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    size = Int64Field(required=False, allow_null=True)  # 文件字节数
    export_type = serializers.CharField(required=False, allow_null=True)  # 导出类型（FULL 或 DELTA）
    run_timestamp = serializers.CharField(required=False, allow_null=True)  # 导出批次时间


class LakeheroDataExportSerializer(proto_serializers.ProtoSerializer):
    files = DataExportFileSerializer(many=True, required=False, allow_null=True)  # 导出文件列表
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间


class GetLakeheroDataExportResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LakeheroDataExportSerializer(required=False, allow_null=True)  # 业务数据


class GetLakeheroDataExportPayloadSerializer(GatewayPayloadSerializer):
    lakehero_data_export = GetLakeheroDataExportResultSerializer(required=False, allow_null=True)  # 查询LakeHero 数据导出信息


class GetLakeheroDataExportResponseSerializer(GatewayResponseSerializer):
    data = GetLakeheroDataExportPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetLakeheroDataExportResponse if pb else None

# endregion


# region 查询周期性数据导出信息

class GetRecurringDataExportRequestSerializer(MutationInput):
    date = serializers.RegexField(regex=r"\A[0-9]{4}-[0-9]{2}-[0-9]{2}\Z", allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # YYYY-MM-DD 格式的导出日期
    run_hour_utc = serializers.IntegerField(required=False, allow_null=True)  # UTC 导出批次小时
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'date': 'Date'}

    class Meta:
        proto_class = pb.GetRecurringDataExportRequest if pb else None


class GetRecurringDataExportResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LakeheroDataExportSerializer(required=False, allow_null=True)  # 业务数据


class GetRecurringDataExportPayloadSerializer(GatewayPayloadSerializer):
    recurring_data_export = GetRecurringDataExportResultSerializer(required=False, allow_null=True)  # 查询周期性数据导出信息


class GetRecurringDataExportResponseSerializer(GatewayResponseSerializer):
    data = GetRecurringDataExportPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetRecurringDataExportResponse if pb else None

# endregion
