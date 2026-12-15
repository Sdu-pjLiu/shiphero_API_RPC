from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers
from urllib.parse import urlsplit

from shiphero_service.serializers.mutation_input import AddressInputSerializer, MutationInput
from shiphero_service.serializers.serializer_inventory import ExpirationLotSerializer
from shiphero_service.serializers.serializer_order import (
    OrderLinkedLabelSerializer,
    OrderSerializer,
    PageInfoSerializer,
    ShipmentLineItemConnectionSerializer,
    ShipmentLineItemEdgeSerializer,
    ShipmentLineItemSerializer,
    ShipmentSerializer,
    ShippingLabelSerializer,
    pb,
)
from shiphero_service.serializers.serializer_product import DimensionsInputSerializer


# region 按货件公开编号查询发货详情


class ShipmentDetailSerializer(ShipmentSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 关联订单


class GetShipmentRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 货件编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetShipmentRequest if pb else None


class ShipmentItemDetailSerializer(ShipmentLineItemSerializer):
    lot = ExpirationLotSerializer(required=False, allow_null=True)  # 批次


class ShipmentItemDetailEdgeSerializer(ShipmentLineItemEdgeSerializer):
    node = ShipmentItemDetailSerializer(required=False, allow_null=True)  # 关联对象


class ShipmentItemDetailConnectionSerializer(ShipmentLineItemConnectionSerializer):
    edges = ShipmentItemDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ShipmentWithItemsSerializer(ShipmentDetailSerializer):
    line_items = ShipmentItemDetailConnectionSerializer(required=False, allow_null=True)  # 商品明细
    shipping_labels = OrderLinkedLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单


class GetShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ShipmentWithItemsSerializer(required=False, allow_null=True)  # 业务数据


class GetShipmentPayloadSerializer(GatewayPayloadSerializer):
    shipment = GetShipmentResultSerializer(required=False, allow_null=True)  # 按货件公开编号查询发货详情


class GetShipmentResponseSerializer(GatewayResponseSerializer):
    data = GetShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetShipmentResponse if pb else None


# endregion

# region 根据订单、时间、运单和作废状态查询发货首页


class ShipmentDetailEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShipmentDetailSerializer(required=False, allow_null=True)  # 货件
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ShipmentDetailConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShipmentDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 货件列表
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 货件总数


class ListShipmentsRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 货件编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单编号
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始时间
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束时间
    order_date_from = serializers.CharField(required=False, allow_null=True)  # 订单起始时间
    order_date_to = serializers.CharField(required=False, allow_null=True)  # 订单结束时间
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    alternate_tracking_id = serializers.CharField(required=False, allow_null=True)  # 备用跟踪编号
    voided = serializers.BooleanField(required=False, allow_null=True)  # 是否作废
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("date", "order_date"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListShipmentsRequest if pb else None


class ShipmentWithLabelsSerializer(ShipmentDetailSerializer):
    shipping_labels = OrderLinkedLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单


class ShipmentWithLabelsEdgeSerializer(ShipmentDetailEdgeSerializer):
    node = ShipmentWithLabelsSerializer(required=False, allow_null=True)  # 货件


class ShipmentWithLabelsConnectionSerializer(ShipmentDetailConnectionSerializer):
    edges = ShipmentWithLabelsEdgeSerializer(many=True, required=False, allow_null=True)  # 货件列表


class ListShipmentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ShipmentWithLabelsConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListShipmentsPayloadSerializer(GatewayPayloadSerializer):
    shipments = ListShipmentsResultSerializer(required=False, allow_null=True)  # 根据订单、时间、运单和作废状态查询发货首页


class ListShipmentsResponseSerializer(GatewayResponseSerializer):
    data = ListShipmentsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListShipmentsResponse if pb else None


# endregion

import json


# region 创建货件及可选配送面单


class CreateShipmentLineItemInputSerializer(MutationInput):
    line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 明细编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量

    mandatory = ["line_item_id","quantity"]


class CreateLabelResourceInputSerializer(MutationInput):
    paper_pdf_location = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 纸质面单地址
    thermal_pdf_location = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 热敏面单地址
    pdf_location = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文档地址
    image_location = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 图片地址

    mandatory = []


    def validate(self, attrs):
        """校验面单链接及图片地址数组，允许不传、空串和显式空值。"""
        attrs = super().validate(attrs)
        for key, raw in attrs.items():
            if not raw:
                continue
            urls = [raw]
            if key == "image_location":
                if len(raw) > 255:
                    raise serializers.ValidationError({key: "图片链接总长度不能超过255"})
                if raw.lstrip().startswith("["):
                    try:
                        urls = json.loads(raw)
                    except ValueError as exc:
                        raise serializers.ValidationError({key: "图片链接列表格式错误"}) from exc
            for url in urls:
                serializers.URLField(trim_whitespace=False).run_validation(url)
                parts = urlsplit(url)
                if parts.scheme not in ("http", "https") or parts.username is not None or any(c.isspace() for c in url):
                    raise serializers.ValidationError({key: "请使用无凭据且已编码的 HTTP 或 HTTPS 链接"})
        return attrs


class CreateShipmentShippingLabelInputSerializer(MutationInput):
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费用
    address = AddressInputSerializer(required=False, allow_null=True)  # 收货地址
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    label = CreateLabelResourceInputSerializer(required=False, allow_null=True)  # 面单资源
    line_item_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 明细编号
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    tracking_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 跟踪地址

    mandatory = ["carrier","shipping_name","shipping_method","cost","address","dimensions","label","line_item_ids"]


class CreateShipmentInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    address = AddressInputSerializer(required=False, allow_null=True)  # 地址
    line_items = CreateShipmentLineItemInputSerializer(many=True, required=False, allow_null=True)  # 货件明细
    labels = CreateShipmentShippingLabelInputSerializer(many=True, required=False, allow_null=True)  # 面单
    notify_customer_via_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 平台通知客户
    notify_customer_via_store = serializers.BooleanField(required=False, allow_null=True)  # 店铺通知客户
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 外部发货
    profile = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配置

    mandatory = ["order_id","warehouse_id","address","line_items"]


class CreateShipmentRequestSerializer(MutationInput):
    data = CreateShipmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateShipmentRequest if pb else None


class CreateShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipment = ShipmentWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class CreateShipmentPayloadSerializer(GatewayPayloadSerializer):
    shipment_create = CreateShipmentResultSerializer(required=False, allow_null=True)  # 创建货件及可选配送面单


class CreateShipmentResponseSerializer(GatewayResponseSerializer):
    data = CreateShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateShipmentResponse if pb else None


# endregion


# region 为指定货件创建配送面单


class CreateShippingLabelInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费用
    address = AddressInputSerializer(required=False, allow_null=True)  # 收货地址
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    label = CreateLabelResourceInputSerializer(required=False, allow_null=True)  # 面单资源
    line_item_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 明细编号
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    shipment_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货件编号

    mandatory = ["carrier","shipping_name","shipping_method","cost","address","dimensions","label","line_item_ids","shipment_id"]


class ShippingLabelDetailSerializer(ShippingLabelSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 关联订单


class CreateShipmentShippingLabelRequestSerializer(MutationInput):
    data = CreateShippingLabelInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateShipmentShippingLabelRequest if pb else None


class LabelWithItemsSerializer(ShippingLabelDetailSerializer):
    shipment_line_items = ShipmentItemDetailConnectionSerializer(required=False, allow_null=True)  # 发货明细


class CreateShipmentShippingLabelResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipping_label = LabelWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class CreateShipmentShippingLabelPayloadSerializer(GatewayPayloadSerializer):
    shipment_create_shipping_label = CreateShipmentShippingLabelResultSerializer(required=False, allow_null=True)  # 为指定货件创建配送面单


class CreateShipmentShippingLabelResponseSerializer(GatewayResponseSerializer):
    data = CreateShipmentShippingLabelPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateShipmentShippingLabelResponse if pb else None


# endregion
