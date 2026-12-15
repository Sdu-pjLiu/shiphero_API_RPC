from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import (
    DetailedPurchaseOrderSerializer,
    LinkedWarehouseProductSerializer,
    PurchaseOrderAttachmentSerializer,
    PurchaseOrderLineItemConnectionSerializer,
    PurchaseOrderLineItemEdgeSerializer,
    PurchaseOrderLineItemSerializer,
)
from shiphero_service.serializers.serializer_order import (
    CatalogWarehouseSerializer,
    PageInfoSerializer,
    pb,
)


# region 按公开编号或采购单号查询采购详情


class PurchaseOrderDetailSerializer(DetailedPurchaseOrderSerializer):
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 采购仓库


class GetPurchaseOrderRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetPurchaseOrderRequest if pb else None


class PurchaseItemDetailSerializer(PurchaseOrderLineItemSerializer):
    product = LinkedWarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class PurchaseItemDetailEdgeSerializer(PurchaseOrderLineItemEdgeSerializer):
    node = PurchaseItemDetailSerializer(required=False, allow_null=True)  # 记录


class PurchaseItemDetailConnectionSerializer(PurchaseOrderLineItemConnectionSerializer):
    edges = PurchaseItemDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class PurchaseWithItemsSerializer(PurchaseOrderDetailSerializer):
    line_items = PurchaseItemDetailConnectionSerializer(required=False, allow_null=True)  # 采购明细


class GetPurchaseOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 业务数据


class GetPurchaseOrderPayloadSerializer(GatewayPayloadSerializer):
    purchase_order = GetPurchaseOrderResultSerializer(required=False, allow_null=True)  # 按公开编号或采购单号查询采购详情


class GetPurchaseOrderResponseSerializer(GatewayResponseSerializer):
    data = GetPurchaseOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetPurchaseOrderResponse if pb else None


# endregion

# region 按采购单号、商品、仓库及时间范围查询采购单首页


class PurchaseOrderDetailEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PurchaseOrderDetailSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PurchaseOrderDetailConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListPurchaseOrdersRequestSerializer(proto_serializers.ProtoSerializer):
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    created_from = serializers.CharField(required=False, allow_null=True)  # 创建起始时间
    created_to = serializers.CharField(required=False, allow_null=True)  # 创建结束时间
    updated_from = serializers.CharField(required=False, allow_null=True)  # 明细更新起始时间
    updated_to = serializers.CharField(required=False, allow_null=True)  # 明细更新结束时间
    po_date_from = serializers.CharField(required=False, allow_null=True)  # 预计起始日期
    po_date_to = serializers.CharField(required=False, allow_null=True)  # 预计结束日期
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    date_closed_from = serializers.CharField(required=False, allow_null=True)  # 关闭起始时间
    date_closed_to = serializers.CharField(required=False, allow_null=True)  # 关闭结束时间
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("created", "updated", "po_date", "date_closed"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListPurchaseOrdersRequest if pb else None


class PurchaseWithItemsEdgeSerializer(PurchaseOrderDetailEdgeSerializer):
    node = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 记录


class PurchaseWithItemsConnectionSerializer(PurchaseOrderDetailConnectionSerializer):
    edges = PurchaseWithItemsEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListPurchaseOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PurchaseWithItemsConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListPurchaseOrdersPayloadSerializer(GatewayPayloadSerializer):
    purchase_orders = ListPurchaseOrdersResultSerializer(required=False, allow_null=True)  # 按采购单号、商品、仓库及时间范围查询采购单首页


class ListPurchaseOrdersResponseSerializer(GatewayResponseSerializer):
    data = ListPurchaseOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListPurchaseOrdersResponse if pb else None


# endregion


# region 上传采购单附件


class AddPurchaseOrderAttachmentInputSerializer(MutationInput):
    po_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单编号
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 附件地址
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明
    filename = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件类型

    mandatory = ["po_id","url"]


class AddPurchaseOrderAttachmentRequestSerializer(MutationInput):
    data = AddPurchaseOrderAttachmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddPurchaseOrderAttachmentRequest if pb else None


class AddPurchaseOrderAttachmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    attachment = PurchaseOrderAttachmentSerializer(required=False, allow_null=True)  # 写入结果


class AddPurchaseOrderAttachmentPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_add_attachment = AddPurchaseOrderAttachmentResultSerializer(required=False, allow_null=True)  # 上传采购单附件


class AddPurchaseOrderAttachmentResponseSerializer(GatewayResponseSerializer):
    data = AddPurchaseOrderAttachmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddPurchaseOrderAttachmentResponse if pb else None


# endregion

# region 取消采购单


class CancelPurchaseOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    po_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单编号

    mandatory = ["po_id"]


class CancelPurchaseOrderRequestSerializer(MutationInput):
    data = CancelPurchaseOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CancelPurchaseOrderRequest if pb else None


class CancelPurchaseOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    purchase_order = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class CancelPurchaseOrderPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_cancel = CancelPurchaseOrderResultSerializer(required=False, allow_null=True)  # 取消采购单


class CancelPurchaseOrderResponseSerializer(GatewayResponseSerializer):
    data = CancelPurchaseOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CancelPurchaseOrderResponse if pb else None


# endregion

# region 关闭采购单


class ClosePurchaseOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    po_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单编号

    mandatory = ["po_id"]


class ClosePurchaseOrderRequestSerializer(MutationInput):
    data = ClosePurchaseOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.ClosePurchaseOrderRequest if pb else None


class ClosePurchaseOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    purchase_order = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class ClosePurchaseOrderPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_close = ClosePurchaseOrderResultSerializer(required=False, allow_null=True)  # 关闭采购单


class ClosePurchaseOrderResponseSerializer(GatewayResponseSerializer):
    data = ClosePurchaseOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ClosePurchaseOrderResponse if pb else None


# endregion

# region 创建采购单及采购明细


class CreatePurchaseOrderLineItemInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    expected_weight_in_lbs = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预计磅重
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    vendor_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商商品编码
    variant_id = serializers.IntegerField(required=False, allow_null=True)  # 规格编号
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数
    product_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品名
    option_title = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 规格
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数
    note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注
    partner_line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部明细编号

    mandatory = ["sku","quantity","expected_weight_in_lbs","price"]


class CreatePurchaseOrderAttachmentInputSerializer(MutationInput):
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 描述
    filename = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 类型

    mandatory = ["url"]


class CreatePurchaseOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    po_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单号
    subtotal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 小计
    shipping_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运费
    total_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 总价
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    line_items = CreatePurchaseOrderLineItemInputSerializer(many=True, required=False, allow_null=True)  # 明细
    po_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购日期
    ship_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货日期
    po_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购备注
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    discount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 折扣
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    warehouse = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库
    packing_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包装备注
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明
    partner_order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部订单号
    tax = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    attachments = CreatePurchaseOrderAttachmentInputSerializer(many=True, required=False, allow_null=True)  # 附件
    origin_of_shipment = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货地

    mandatory = ["po_number","subtotal","shipping_price","total_price","warehouse_id","line_items"]
    formats = {"po_date":"ISODateTime","ship_date":"ISODateTime"}


class CreatePurchaseOrderRequestSerializer(MutationInput):
    data = CreatePurchaseOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreatePurchaseOrderRequest if pb else None


class CreatePurchaseOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    purchase_order = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class CreatePurchaseOrderPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_create = CreatePurchaseOrderResultSerializer(required=False, allow_null=True)  # 创建采购单及采购明细


class CreatePurchaseOrderResponseSerializer(GatewayResponseSerializer):
    data = CreatePurchaseOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreatePurchaseOrderResponse if pb else None


# endregion

# region 设置采购单履约状态


class SetPurchaseOrderFulfillmentStatusInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    po_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单编号
    status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 状态

    mandatory = ["po_id","status"]


class SetPurchaseOrderFulfillmentStatusRequestSerializer(MutationInput):
    data = SetPurchaseOrderFulfillmentStatusInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.SetPurchaseOrderFulfillmentStatusRequest if pb else None


class SetPurchaseOrderFulfillmentStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    purchase_order = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class SetPurchaseOrderFulfillmentStatusPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_set_fulfillment_status = SetPurchaseOrderFulfillmentStatusResultSerializer(required=False, allow_null=True)  # 设置采购单履约状态


class SetPurchaseOrderFulfillmentStatusResponseSerializer(GatewayResponseSerializer):
    data = SetPurchaseOrderFulfillmentStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.SetPurchaseOrderFulfillmentStatusResponse if pb else None


# endregion

# region 更新采购单和明细


class UpdatePurchaseOrderLineItemInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注

    mandatory = ["sku"]


class UpdatePurchaseOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    po_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购单编号
    packing_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包装备注
    po_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购备注
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明
    partner_order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部订单号
    discount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 折扣
    tax = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税
    line_items = UpdatePurchaseOrderLineItemInputSerializer(many=True, required=False, allow_null=True)  # 明细
    shipping_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输名称
    shipping_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运费
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    pdf = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文档
    payment_method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 付款方式
    payment_due_by = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 付款期限
    payment_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 付款备注
    po_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购日期
    clear_po_date = serializers.BooleanField(required=False, allow_null=True)  # 清除采购日期
    ship_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货日期
    clear_ship_date = serializers.BooleanField(required=False, allow_null=True)  # 清除发货日期

    mandatory = ["po_id"]
    formats = {"po_date":"ISODateTime","ship_date":"ISODateTime"}


class UpdatePurchaseOrderRequestSerializer(MutationInput):
    data = UpdatePurchaseOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdatePurchaseOrderRequest if pb else None


class UpdatePurchaseOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    purchase_order = PurchaseWithItemsSerializer(required=False, allow_null=True)  # 写入结果


class UpdatePurchaseOrderPayloadSerializer(GatewayPayloadSerializer):
    purchase_order_update = UpdatePurchaseOrderResultSerializer(required=False, allow_null=True)  # 更新采购单和明细


class UpdatePurchaseOrderResponseSerializer(GatewayResponseSerializer):
    data = UpdatePurchaseOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdatePurchaseOrderResponse if pb else None


# endregion
