"""不依赖业务模块的 Protobuf 基础字段。"""
import base64
import math

from django_socio_grpc.protobuf.proto_classes import ProtoMessage
from rest_framework import serializers


class Int64Field(serializers.IntegerField):
    """保留历史编号和诊断整数的 int64 精度。"""

    proto_type = "int64"


class DoubleField(serializers.FloatField):
    """GraphQL Float 使用 IEEE 754 双精度。"""

    proto_type = "double"

    def to_internal_value(self, data):
        value = super().to_internal_value(data)
        if not math.isfinite(value):
            raise serializers.ValidationError("请提供有限浮点数")
        return value


class DynamicValueField(serializers.JSONField):
    """官方动态 JSON 标量使用 google.protobuf.Value。"""

    proto_type = ProtoMessage(
        name="google.protobuf.Value", fields=[], imported_from="google/protobuf/struct.proto"
    )


class BytesField(serializers.Field):
    """为 Proto JSON 转换提供 Base64，线协议仍为原始 bytes。"""

    proto_type = "bytes"

    def to_representation(self, value):
        return base64.b64encode(value).decode("ascii")
