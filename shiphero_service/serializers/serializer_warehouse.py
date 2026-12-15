from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""仓库创建、配置档案与商品关联的强类型定义。"""
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from django.core.validators import URLValidator
from django_socio_grpc import proto_serializers
from rest_framework import serializers
from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_account import AccountWarehouseSerializer
from shiphero_service.serializers.serializer_order import pb


class CreateWarehouseAddressInputSerializer(MutationInput):
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=100)  # 公司或收件人
    address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=100)  # 地址一
    address2 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=100)  # 地址二
    city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=100)  # 城市
    state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=45)  # 州省
    zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=45)  # 邮编
    country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=45)  # 国家代码
    mandatory = ("name", "address1", "city", "state", "zip", "country")


class CreateWarehouseInputSerializer(MutationInput):
    identifier = serializers.CharField(allow_blank=False, trim_whitespace=False, required=False, allow_null=True, max_length=45)  # 仓库名称，省略时由上游使用 Primary
    invoice_address = CreateWarehouseAddressInputSerializer(required=False, allow_null=True)  # 发票地址
    label_address = CreateWarehouseAddressInputSerializer(required=False, allow_null=True)  # 面单退货地址
    phone_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=24)  # 联系电话
    invoice_email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=45)  # 发票邮箱
    invoice_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票备注
    language = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票语言枚举
    timezone = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=35)  # IANA 时区
    manual_order_prefix = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=10)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票是否显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 是否限制要求发货日期
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 是否排除可销售库存
    mandatory = ("invoice_address", "label_address")
    choices = {"language": ("EN", "DA", "DE", "NL", "FR", "NO", "ES")}

    def validate(self, attrs):
        """省略仓库名称采用上游默认值，显式 null 仍违反非空类型。"""
        attrs = super().validate(attrs)
        if "identifier" in attrs and attrs["identifier"] is None:
            raise serializers.ValidationError({"identifier": "仓库名称不能为 null"})
        if attrs.get("timezone") is not None:
            try:
                ZoneInfo(attrs["timezone"])
            except (ZoneInfoNotFoundError, ValueError) as exc:
                raise serializers.ValidationError({"timezone": "请提供 IANA 时区"}) from exc
        return attrs


class DeleteWarehouseProductInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    mandatory = ("sku", "warehouse_id")


class WarehouseProfileAddressInputSerializer(MutationInput):
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公司名称
    address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址一
    address2 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址二
    city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 城市
    state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省
    zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家代码
    mandatory = ("name", "address1", "city", "state", "zip", "country")


class WarehouseProfileCreateInputSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 实体仓库公开编号
    profile = serializers.CharField(allow_blank=True, trim_whitespace=True, required=False, allow_null=True, max_length=40)  # 非默认配置名称
    invoice_address = WarehouseProfileAddressInputSerializer(required=False, allow_null=True)  # 发票地址
    label_address = WarehouseProfileAddressInputSerializer(required=False, allow_null=True)  # 面单退货地址
    phone_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 电话
    invoice_email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公开 HTTPS 发票图片地址
    language = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票语言代码
    manual_order_prefix = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True, max_length=10)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 是否显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 是否限制要求发货日期
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 是否排除可销售库存
    mandatory = ("warehouse_id", "profile", "invoice_address", "label_address")

    def validate(self, attrs):
        """配置名不能使用 default，图片须使用公开 HTTPS 地址。"""
        attrs = super().validate(attrs)
        if attrs["profile"].casefold() == "default":
            raise serializers.ValidationError({"profile": "请使用非 default 配置名"})
        url = attrs.get("invoice_logo_url")
        if url:
            serializers.URLField(validators=[URLValidator(schemes=["https"])]).run_validation(url)
        return attrs


class CreatedWarehouseProfileSerializer(AccountWarehouseSerializer):
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 所属实体仓库编号


# region 创建实体仓库并配置发票面单地址
class CreateWarehouseRequestSerializer(MutationInput):
    data = CreateWarehouseInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateWarehouseRequest if pb else None


class CreateWarehouseResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse = AccountWarehouseSerializer(required=False, allow_null=True)  # 完整仓库及有限商品关联


class CreateWarehousePayloadSerializer(GatewayPayloadSerializer):
    warehouse_create = CreateWarehouseResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateWarehouseResponseSerializer(GatewayResponseSerializer):
    data = CreateWarehousePayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateWarehouseResponse if pb else None

# endregion


# region 移除单个仓库的商品关联
class DeleteWarehouseProductRequestSerializer(MutationInput):
    data = DeleteWarehouseProductInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteWarehouseProductRequest if pb else None


class DeleteWarehouseProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度


class DeleteWarehouseProductPayloadSerializer(GatewayPayloadSerializer):
    warehouse_product_delete = DeleteWarehouseProductResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class DeleteWarehouseProductResponseSerializer(GatewayResponseSerializer):
    data = DeleteWarehouseProductPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.DeleteWarehouseProductResponse if pb else None

# endregion


# region 为实体仓库创建非默认配置档案
class CreateWarehouseProfileRequestSerializer(MutationInput):
    data = WarehouseProfileCreateInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateWarehouseProfileRequest if pb else None


class CreateWarehouseProfileResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_profile = CreatedWarehouseProfileSerializer(required=False, allow_null=True)  # 仓库配置及有限商品关联


class CreateWarehouseProfilePayloadSerializer(GatewayPayloadSerializer):
    warehouse_profile_create = CreateWarehouseProfileResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateWarehouseProfileResponseSerializer(GatewayResponseSerializer):
    data = CreateWarehouseProfilePayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateWarehouseProfileResponse if pb else None

# endregion
