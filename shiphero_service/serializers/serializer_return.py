from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import AddressInputSerializer, MutationInput
from shiphero_service.serializers.serializer_inventory import CatalogLocationSerializer
from shiphero_service.serializers.serializer_order import (
    LineItemSerializer,
    OrderLinkedExchangeSerializer,
    OrderSerializer,
    PageInfoSerializer,
    ReturnExchangeSerializer,
    ReturnLineItemSerializer,
    ReturnSerializer,
    TotePickSerializer,
    pb,
)
from shiphero_service.serializers.serializer_product import DimensionsInputSerializer


# region 按退货编号查询退货详情


class ReturnDetailSerializer(ReturnSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 关联订单


class GetReturnRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetReturnRequest if pb else None


class ReturnTotePickSerializer(TotePickSerializer):
    location = CatalogLocationSerializer(required=False, allow_null=True)  # 库位


class ReturnedLineItemSerializer(LineItemSerializer):
    tote_picks = ReturnTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class ReturnItemDetailSerializer(ReturnLineItemSerializer):
    line_item = ReturnedLineItemSerializer(required=False, allow_null=True)  # 订单明细


class ReturnWithItemsSerializer(ReturnDetailSerializer):
    line_items = ReturnItemDetailSerializer(many=True, required=False, allow_null=True)  # 商品明细
    exchanges = OrderLinkedExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录


class GetReturnResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ReturnWithItemsSerializer(required=False, allow_null=True)  # 业务数据


class GetReturnPayloadSerializer(GatewayPayloadSerializer):
    locals()["return"] = GetReturnResultSerializer(required=False, allow_null=True)  # 按退货编号查询退货详情


class GetReturnResponseSerializer(GatewayResponseSerializer):
    data = GetReturnPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetReturnResponse if pb else None


# endregion

# region 按换货编号查询换货订单及原退货单


class ReturnExchangeDetailSerializer(ReturnExchangeSerializer):
    exchange_order = OrderSerializer(required=False, allow_null=True)  # 换货订单
    original_return = ReturnDetailSerializer(required=False, allow_null=True)  # 原退货单


class GetReturnExchangeRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetReturnExchangeRequest if pb else None


class GetReturnExchangeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ReturnExchangeDetailSerializer(required=False, allow_null=True)  # 业务数据


class GetReturnExchangePayloadSerializer(GatewayPayloadSerializer):
    return_exchange = GetReturnExchangeResultSerializer(required=False, allow_null=True)  # 按换货编号查询换货订单及原退货单


class GetReturnExchangeResponseSerializer(GatewayResponseSerializer):
    data = GetReturnExchangePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetReturnExchangeResponse if pb else None


# endregion

# region 按订单、仓库、客户、运单号和时间范围查询退货首页


class ReturnDetailEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ReturnDetailSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ReturnDetailConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ReturnDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListReturnsRequestSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始时间
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束时间
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新结束时间
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("date", "updated"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListReturnsRequest if pb else None


class ReturnWithExchangesSerializer(ReturnDetailSerializer):
    exchanges = OrderLinkedExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录


class ReturnWithExchangesEdgeSerializer(ReturnDetailEdgeSerializer):
    node = ReturnWithExchangesSerializer(required=False, allow_null=True)  # 记录


class ReturnWithExchangesConnectionSerializer(ReturnDetailConnectionSerializer):
    edges = ReturnWithExchangesEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListReturnsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ReturnWithExchangesConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListReturnsPayloadSerializer(GatewayPayloadSerializer):
    returns = ListReturnsResultSerializer(required=False, allow_null=True)  # 按订单、仓库、客户、运单号和时间范围查询退货首页


class ListReturnsResponseSerializer(GatewayResponseSerializer):
    data = ListReturnsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListReturnsResponse if pb else None


# endregion


# region 为退货单或退货明细添加附件


class AddReturnAttachmentInputSerializer(MutationInput):
    return_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货编号
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 附件地址
    filename = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件类型
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 描述
    return_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货明细编号

    mandatory = ["return_id","url"]
    formats = {"url":"URL"}


class AddReturnAttachmentRequestSerializer(MutationInput):
    data = AddReturnAttachmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddReturnAttachmentRequest if pb else None


class AddReturnAttachmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    locals()["return"] = ReturnWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class AddReturnAttachmentPayloadSerializer(GatewayPayloadSerializer):
    return_add_attachment = AddReturnAttachmentResultSerializer(required=False, allow_null=True)  # 为退货单或退货明细添加附件


class AddReturnAttachmentResponseSerializer(GatewayResponseSerializer):
    data = AddReturnAttachmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddReturnAttachmentResponse if pb else None


# endregion


# region 创建退货单及明细


class CreateReturnItemExchangeInputSerializer(MutationInput):
    exchange_product_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 换货商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 换货数量

    mandatory = ["exchange_product_sku","quantity"]


class CreateReturnLineItemInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 退货数量
    return_reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货原因
    condition = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品状况
    is_component = serializers.BooleanField(required=False, allow_null=True)  # 组件
    exchange_items = CreateReturnItemExchangeInputSerializer(many=True, required=False, allow_null=True)  # 换货明细

    mandatory = ["sku","quantity","return_reason"]


class CreateReturnInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    return_reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货原因
    label_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 面单费用
    address = AddressInputSerializer(required=False, allow_null=True)  # 地址
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    shipping_carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 物流方式
    line_items = CreateReturnLineItemInputSerializer(many=True, required=False, allow_null=True)  # 退货明细
    email_customer_return_label = serializers.BooleanField(required=False, allow_null=True)  # 邮件发送退货面单
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    create_label = serializers.BooleanField(required=False, allow_null=True)  # 创建面单
    partner_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部编号
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 显示退款
    return_pickup_datetime = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 取件时间
    dont_allocate_exchange_until_return_release = serializers.BooleanField(required=False, allow_null=True)  # 退货释放前暂缓分配换货

    mandatory = ["order_id","warehouse_id","return_reason","label_type","label_cost","address","dimensions","shipping_carrier","shipping_method","line_items"]
    formats = {"return_pickup_datetime":"DateTime"}
    choices = {"label_type":["FREE","PAID","SELF_RETURN","FLAT_RATE","RETURN_TO_SENDER"]}


class CreateReturnRequestSerializer(MutationInput):
    data = CreateReturnInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateReturnRequest if pb else None


class CreateReturnResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    locals()["return"] = ReturnWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class CreateReturnPayloadSerializer(GatewayPayloadSerializer):
    return_create = CreateReturnResultSerializer(required=False, allow_null=True)  # 创建退货单及明细


class CreateReturnResponseSerializer(GatewayResponseSerializer):
    data = CreateReturnPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateReturnResponse if pb else None


# endregion

# region 为退货单创建换货订单


class CreateExchangeItemSerializer(MutationInput):
    return_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货明细编号
    exchange_product_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 换货商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量

    mandatory = ["return_item_id","exchange_product_sku","quantity"]


class CreateReturnExchangeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    return_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货编号
    exchange_items = CreateExchangeItemSerializer(many=True, required=False, allow_null=True)  # 换货明细
    dont_allocate_exchange_until_return_release = serializers.BooleanField(required=False, allow_null=True)  # 延迟分配

    mandatory = ["return_id","exchange_items"]


class CreateReturnExchangeRequestSerializer(MutationInput):
    data = CreateReturnExchangeInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateReturnExchangeRequest if pb else None


class CreateReturnExchangeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    return_exchange = ReturnExchangeDetailSerializer(required=False, allow_null=True)  # 写入结果


class CreateReturnExchangePayloadSerializer(GatewayPayloadSerializer):
    return_create_exchange = CreateReturnExchangeResultSerializer(required=False, allow_null=True)  # 为退货单创建换货订单


class CreateReturnExchangeResponseSerializer(GatewayResponseSerializer):
    data = CreateReturnExchangePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateReturnExchangeResponse if pb else None


# endregion

# region 接收指定退货明细并按参数回补库存


class ReceiveReturnLineItemInputSerializer(MutationInput):
    return_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货编号
    return_line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货明细编号
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 接收数量
    restock_quantity = serializers.IntegerField(required=False, allow_null=True)  # 回补数量
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 收货仓库
    bin_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位编号
    lot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次编号

    mandatory = ["return_id","return_line_item_id","quantity_received","warehouse_id"]


class ReceiveReturnLineItemRequestSerializer(MutationInput):
    data = ReceiveReturnLineItemInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    def validate(self, attrs):
        """官方要求本次接收数量大于零。"""
        attrs = super().validate(attrs)
        if attrs["data"]["quantity_received"] <= 0:
            raise serializers.ValidationError("接收数量必须大于零")
        return attrs

    class Meta:
        proto_class = pb.ReceiveReturnLineItemRequest if pb else None


class ReceiveReturnLineItemResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    locals()["return"] = ReturnWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class ReceiveReturnLineItemPayloadSerializer(GatewayPayloadSerializer):
    return_receive_line_item = ReceiveReturnLineItemResultSerializer(required=False, allow_null=True)  # 接收指定退货明细并按参数回补库存


class ReceiveReturnLineItemResponseSerializer(GatewayResponseSerializer):
    data = ReceiveReturnLineItemPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ReceiveReturnLineItemResponse if pb else None


# endregion

# region 更新退货单状态


class UpdateReturnStatusInputSerializer(MutationInput):
    return_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货单编号
    status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 退货状态

    mandatory = ["return_id","status"]


class UpdateReturnStatusRequestSerializer(MutationInput):
    data = UpdateReturnStatusInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateReturnStatusRequest if pb else None


class UpdateReturnStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    locals()["return"] = ReturnWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class UpdateReturnStatusPayloadSerializer(GatewayPayloadSerializer):
    return_update_status = UpdateReturnStatusResultSerializer(required=False, allow_null=True)  # 更新退货单状态


class UpdateReturnStatusResponseSerializer(GatewayResponseSerializer):
    data = UpdateReturnStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateReturnStatusResponse if pb else None


# endregion
