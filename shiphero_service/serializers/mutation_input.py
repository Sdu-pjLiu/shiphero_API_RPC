"""写入请求只使用显式传入且通过校验的字段。"""
from decimal import Decimal, InvalidOperation

from django_socio_grpc import proto_serializers
from google.protobuf.json_format import MessageToDict
from rest_framework import serializers


def request_values(message):
    """保留可选标量的显式默认值，避免补齐未传字段。"""
    return MessageToDict(message, preserving_proto_field_name=True)


class MutationInput(proto_serializers.ProtoSerializer):
    """每层独立标记显式 null 和空列表，不将控制字段发送到上游。"""

    null_fields = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 显式置空的字段名
    empty_lists = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 显式传空数组的字段名
    mandatory = ()
    formats = {}
    choices = {}

    def validate(self, attrs):
        """按官方输入类型校验非空字段、数组、日期和数值。"""
        nulls = attrs.pop("null_fields", None) or []
        empty = attrs.pop("empty_lists", None) or []
        for key in nulls + empty:
            field = self.fields.get(key)
            if field is None or key in ("null_fields", "empty_lists") or key in attrs:
                raise serializers.ValidationError({key: "字段不存在或同时提供了值和置空标记"})
            if key in empty:
                if key in nulls or not isinstance(field, (serializers.ListField, serializers.ListSerializer)):
                    raise serializers.ValidationError({key: "空数组标记只能用于列表字段"})
                if not field.allow_empty or (field.min_length is not None and field.min_length > 0):
                    raise serializers.ValidationError({key: "此列表不能为空"})
                attrs[key] = []
            else:
                attrs[key] = None
        for key in self.mandatory:
            value = attrs.get(key)
            if value is None or (isinstance(value, str) and not value.strip()):
                raise serializers.ValidationError({key: "请提供必填参数"})
        for key, kind in self.formats.items():
            value = attrs.get(key)
            if value is None:
                continue
            if kind == "URL":
                serializers.URLField().run_validation(value)
            elif kind == "Date":
                serializers.DateField().run_validation(value)
            elif kind in ("ISODateTime", "DateTime"):
                serializers.DateTimeField().run_validation(value)
            elif kind in ("Decimal", "Money"):
                try:
                    if not Decimal(value).is_finite():
                        raise InvalidOperation
                except (InvalidOperation, TypeError) as exc:
                    raise serializers.ValidationError({key: "请提供有效十进制数"}) from exc
        for key, options in self.choices.items():
            value = attrs.get(key)
            values = value if isinstance(value, list) else [value]
            if value is not None and any(item not in options for item in values):
                raise serializers.ValidationError({key: "枚举值无效"})
        return attrs


class AddressInputSerializer(MutationInput):
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 姓名
    address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址一
    address2 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址二
    city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 城市
    state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省
    country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家
    zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    phone = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 电话

    mandatory = []
