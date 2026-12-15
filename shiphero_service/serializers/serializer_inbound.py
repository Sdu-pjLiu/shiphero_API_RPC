from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import (
    DetailedPurchaseOrderConnectionSerializer,
    LotPurchaseConnectionSerializer,
)
from shiphero_service.serializers.serializer_order import (
    CatalogWarehouseSerializer,
    Int64Field,
    PageInfoSerializer,
    pb,
)


# region 按公开编号查询入库货件及关联采购单


class InboundShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 货件编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    pro_number = serializers.CharField(required=False, allow_null=True)  # 货运单号
    bol_reference = serializers.CharField(required=False, allow_null=True)  # 提单参考号
    bol_url = serializers.CharField(required=False, allow_null=True)  # 提单链接
    expected_dock = serializers.CharField(required=False, allow_null=True)  # 预计月台
    dock_used = serializers.CharField(required=False, allow_null=True)  # 使用月台
    container_number = serializers.CharField(required=False, allow_null=True)  # 集装箱号
    notes = serializers.CharField(required=False, allow_null=True)  # 备注
    estimated_truck_arrival = serializers.CharField(required=False, allow_null=True)  # 预计到达时间
    truck_arrived_at = serializers.CharField(required=False, allow_null=True)  # 到达时间
    truck_unload_started_at = serializers.CharField(required=False, allow_null=True)  # 卸货开始时间
    truck_unload_finished_at = serializers.CharField(required=False, allow_null=True)  # 卸货完成时间
    truck_departure_at = serializers.CharField(required=False, allow_null=True)  # 离开时间
    booking_contact_email = serializers.CharField(required=False, allow_null=True)  # 预约邮箱
    booking_contact_name = serializers.CharField(required=False, allow_null=True)  # 预约人
    booking_contact_number = serializers.CharField(required=False, allow_null=True)  # 预约电话
    container_size = serializers.CharField(required=False, allow_null=True)  # 集装箱尺寸
    load_type = serializers.CharField(required=False, allow_null=True)  # 装载类型
    shipment_type = serializers.CharField(required=False, allow_null=True)  # 货件类型
    number_carton = serializers.IntegerField(required=False, allow_null=True)  # 箱数
    pallets_quantity = serializers.IntegerField(required=False, allow_null=True)  # 托盘数
    people_for_unload = serializers.IntegerField(required=False, allow_null=True)  # 卸货人数
    people_for_receiving = serializers.IntegerField(required=False, allow_null=True)  # 收货人数
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    scheduled_at = serializers.CharField(required=False, allow_null=True)  # 预约时间
    status_updated_at = serializers.CharField(required=False, allow_null=True)  # 状态变更时间
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库
    purchase_orders = DetailedPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class GetInboundShipmentRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetInboundShipmentRequest if pb else None


class InboundShipmentDetailSerializer(InboundShipmentSerializer):
    purchase_orders = LotPurchaseConnectionSerializer(required=False, allow_null=True)  # 采购单


class GetInboundShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InboundShipmentDetailSerializer(required=False, allow_null=True)  # 业务数据


class GetInboundShipmentPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment = GetInboundShipmentResultSerializer(required=False, allow_null=True)  # 按公开编号查询入库货件及关联采购单


class GetInboundShipmentResponseSerializer(GatewayResponseSerializer):
    data = GetInboundShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetInboundShipmentResponse if pb else None


# endregion

# region 按入库货件编号查询图片列表


class InboundShipmentImageSerializer(proto_serializers.ProtoSerializer):
    url = serializers.CharField(required=False, allow_null=True)  # 链接
    filename = serializers.CharField(required=False, allow_null=True)  # 文件名
    mimetype = serializers.CharField(required=False, allow_null=True)  # 媒体类型
    file_size_bytes = serializers.IntegerField(required=False, allow_null=True)  # 文件字节数
    description = serializers.CharField(required=False, allow_null=True)  # 描述
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class ListInboundShipmentImagesRequestSerializer(proto_serializers.ProtoSerializer):
    inbound_shipment_id = serializers.CharField(required=False, allow_null=True)  # 入库货件编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListInboundShipmentImagesRequest if pb else None


class ListInboundShipmentImagesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InboundShipmentImageSerializer(many=True, required=False, allow_null=True)  # 业务数据


class ListInboundShipmentImagesPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_images = ListInboundShipmentImagesResultSerializer(required=False, allow_null=True)  # 按入库货件编号查询图片列表


class ListInboundShipmentImagesResponseSerializer(GatewayResponseSerializer):
    data = ListInboundShipmentImagesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInboundShipmentImagesResponse if pb else None


# endregion

# region 按货件和归属筛选查询库位汇总


class InboundShipmentSummaryBinSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 库位编号
    location = serializers.CharField(required=False, allow_null=True)  # 库位名
    zone = serializers.CharField(required=False, allow_null=True)  # 分区


class InboundShipmentSummaryProductInfoSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 商品编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    name = serializers.CharField(required=False, allow_null=True)  # 名称


class InboundShipmentSummaryLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 批次编号
    name = serializers.CharField(required=False, allow_null=True)  # 批次名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码


class InboundShipmentSummaryLineItemSerializer(proto_serializers.ProtoSerializer):
    id = Int64Field(required=False, allow_null=True)  # 明细编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量


class InboundShipmentLocationSummaryItemSerializer(proto_serializers.ProtoSerializer):
    product_info = InboundShipmentSummaryProductInfoSerializer(required=False, allow_null=True)  # 商品
    lot = InboundShipmentSummaryLotSerializer(required=False, allow_null=True)  # 批次
    eaches_quantity = serializers.IntegerField(required=False, allow_null=True)  # 单件数
    uom = serializers.CharField(required=False, allow_null=True)  # 单位
    is_unexpected = serializers.BooleanField(required=False, allow_null=True)  # 是否计划外
    inbound_shipment_line_item = InboundShipmentSummaryLineItemSerializer(required=False, allow_null=True)  # 入库明细


class InboundShipmentLocationSummaryLocationSerializer(proto_serializers.ProtoSerializer):
    location = InboundShipmentSummaryBinSerializer(required=False, allow_null=True)  # 库位
    items_at_location = InboundShipmentLocationSummaryItemSerializer(many=True, required=False, allow_null=True)  # 库位明细


class InboundShipmentLocationSummaryDataSerializer(proto_serializers.ProtoSerializer):
    locations = InboundShipmentLocationSummaryLocationSerializer(many=True, required=False, allow_null=True)  # 库位列表


class GetInboundShipmentLocationSummaryRequestSerializer(proto_serializers.ProtoSerializer):
    inbound_shipment_id = serializers.CharField(required=False, allow_null=True)  # 入库货件编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    owned_by_user = serializers.BooleanField(required=False, allow_null=True)  # 是否归当前用户所有

    class Meta:
        proto_class = pb.GetInboundShipmentLocationSummaryRequest if pb else None


class GetInboundShipmentLocationSummaryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InboundShipmentLocationSummaryDataSerializer(required=False, allow_null=True)  # 业务数据


class GetInboundShipmentLocationSummaryPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_location_summary = GetInboundShipmentLocationSummaryResultSerializer(required=False, allow_null=True)  # 按货件和归属筛选查询库位汇总


class GetInboundShipmentLocationSummaryResponseSerializer(GatewayResponseSerializer):
    data = GetInboundShipmentLocationSummaryPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetInboundShipmentLocationSummaryResponse if pb else None


# endregion

# region 按货件、容器及收货条件查询入库汇总


class InboundShipmentSummaryStatsSerializer(proto_serializers.ProtoSerializer):
    unpalletized_boxes_count = serializers.IntegerField(required=False, allow_null=True)  # 未码托箱数
    pallets_count = serializers.IntegerField(required=False, allow_null=True)  # 托盘数


class InboundShipmentSummaryLPNSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 编号
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型


class InboundShipmentSummaryLPNContainerSerializer(proto_serializers.ProtoSerializer):
    lpn = InboundShipmentSummaryLPNSerializer(required=False, allow_null=True)  # 容器
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量


class InboundShipmentSummaryWorkerSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 编号
    first_name = serializers.CharField(required=False, allow_null=True)  # 名
    last_name = serializers.CharField(required=False, allow_null=True)  # 姓


class InboundShipmentSummaryContentSerializer(proto_serializers.ProtoSerializer):
    product_info = InboundShipmentSummaryProductInfoSerializer(required=False, allow_null=True)  # 商品
    lot = InboundShipmentSummaryLotSerializer(required=False, allow_null=True)  # 批次
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_loose = serializers.IntegerField(required=False, allow_null=True)  # 散件数
    is_unexpected = serializers.BooleanField(required=False, allow_null=True)  # 计划外
    inbound_shipment_line_item = InboundShipmentSummaryLineItemSerializer(required=False, allow_null=True)  # 明细
    containers = InboundShipmentSummaryLPNContainerSerializer(many=True, required=False, allow_null=True)  # 容器列表
    receiving_location = InboundShipmentSummaryBinSerializer(required=False, allow_null=True)  # 收货库位
    receiving_workers = InboundShipmentSummaryWorkerSerializer(many=True, required=False, allow_null=True)  # 收货人员


class InboundShipmentSummaryInLPNSerializer(proto_serializers.ProtoSerializer):
    lpn = InboundShipmentSummaryLPNSerializer(required=False, allow_null=True)  # 容器
    content = InboundShipmentSummaryContentSerializer(many=True, required=False, allow_null=True)  # 内容
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_loose = serializers.IntegerField(required=False, allow_null=True)  # 散件数量
    received_location = InboundShipmentSummaryBinSerializer(required=False, allow_null=True)  # 收货库位


class InboundShipmentSummaryDataSerializer(proto_serializers.ProtoSerializer):
    stats = InboundShipmentSummaryStatsSerializer(required=False, allow_null=True)  # 统计
    in_lpns = InboundShipmentSummaryInLPNSerializer(many=True, required=False, allow_null=True)  # 容器列表


class GetInboundShipmentSummaryRequestSerializer(proto_serializers.ProtoSerializer):
    inbound_shipment_id = serializers.CharField(required=False, allow_null=True)  # 入库货件编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    only_owned_by_user = serializers.BooleanField(required=False, allow_null=True)  # 仅当前用户
    only_boxes_non_palletized = serializers.BooleanField(required=False, allow_null=True)  # 仅未码托箱
    filter_by_location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    lpn_id = serializers.CharField(required=False, allow_null=True)  # 容器编号
    sort_by = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 排序条件
    include_rejected = serializers.BooleanField(required=False, allow_null=True)  # 包含拒收记录

    class Meta:
        proto_class = pb.GetInboundShipmentSummaryRequest if pb else None


class GetInboundShipmentSummaryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InboundShipmentSummaryDataSerializer(required=False, allow_null=True)  # 业务数据


class GetInboundShipmentSummaryPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_summary = GetInboundShipmentSummaryResultSerializer(required=False, allow_null=True)  # 按货件、容器及收货条件查询入库汇总


class GetInboundShipmentSummaryResponseSerializer(GatewayResponseSerializer):
    data = GetInboundShipmentSummaryPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetInboundShipmentSummaryResponse if pb else None


# endregion

# region 按客户、仓库、状态和时间区间查询入库货件首页


class InboundShipmentEdgeSerializer(proto_serializers.ProtoSerializer):
    node = InboundShipmentSerializer(required=False, allow_null=True)  # 入库货件
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class InboundShipmentConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = InboundShipmentEdgeSerializer(many=True, required=False, allow_null=True)  # 货件列表
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 货件总数


class ListInboundShipmentsRequestSerializer(proto_serializers.ProtoSerializer):
    customer_ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 客户编号
    statuses = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 状态集合
    warehouse_ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 仓库编号
    search_term = serializers.CharField(required=False, allow_null=True)  # 搜索词
    dates_from = serializers.CharField(required=False, allow_null=True)  # 开始时间
    dates_to = serializers.CharField(required=False, allow_null=True)  # 结束时间
    estimated_truck_arrival_from = serializers.CharField(required=False, allow_null=True)  # 预计到达时间下限
    estimated_truck_arrival_to = serializers.CharField(required=False, allow_null=True)  # 预计到达时间上限
    status_updated_at_from = serializers.CharField(required=False, allow_null=True)  # 状态更新时间下限
    status_updated_at_to = serializers.CharField(required=False, allow_null=True)  # 状态更新时间上限
    require_fai = serializers.BooleanField(required=False, allow_null=True)  # 是否要求首件检查
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """分别校验三个独立的时间区间。"""
        for prefix in ("dates", "estimated_truck_arrival", "status_updated_at"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListInboundShipmentsRequest if pb else None


class ListInboundShipmentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InboundShipmentConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListInboundShipmentsPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipments = ListInboundShipmentsResultSerializer(required=False, allow_null=True)  # 按客户、仓库、状态和时间区间查询入库货件首页


class ListInboundShipmentsResponseSerializer(GatewayResponseSerializer):
    data = ListInboundShipmentsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInboundShipmentsResponse if pb else None


# endregion


# region 创建入库货件并返回关联采购单


class CreateInboundShipmentInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    purchase_order_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 采购单编号
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    pro_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货运单号
    bol_reference = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提单编号
    bol_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 提单链接
    expected_dock = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预计月台
    dock_used = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 使用月台
    container_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 集装箱号
    notes = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注
    estimated_truck_arrival = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预计到达时间
    scheduled_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预约时间
    truck_arrived_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 到达时间
    truck_unload_started_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始卸货时间
    truck_unload_finished_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束卸货时间
    truck_departure_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 离开时间
    booking_contact_email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 联系人邮箱
    booking_contact_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 联系人姓名
    booking_contact_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 联系电话
    container_size = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 集装箱尺寸
    load_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 装载类型
    shipment_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输类型
    number_carton = serializers.IntegerField(required=False, allow_null=True)  # 箱数
    pallets_quantity = serializers.IntegerField(required=False, allow_null=True)  # 托盘数
    people_for_unload = serializers.IntegerField(required=False, allow_null=True)  # 卸货人数
    people_for_receiving = serializers.IntegerField(required=False, allow_null=True)  # 收货人数

    mandatory = ["warehouse_id"]
    formats = {"estimated_truck_arrival":"ISODateTime","scheduled_at":"ISODateTime","truck_arrived_at":"ISODateTime","truck_unload_started_at":"ISODateTime","truck_unload_finished_at":"ISODateTime","truck_departure_at":"ISODateTime"}


class CreateInboundShipmentRequestSerializer(MutationInput):
    data = CreateInboundShipmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateInboundShipmentRequest if pb else None


class CreateInboundShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    inbound_shipment = InboundShipmentDetailSerializer(required=False, allow_null=True)  # 写入结果


class CreateInboundShipmentPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_create = CreateInboundShipmentResultSerializer(required=False, allow_null=True)  # 创建入库货件并返回关联采购单


class CreateInboundShipmentResponseSerializer(GatewayResponseSerializer):
    data = CreateInboundShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateInboundShipmentResponse if pb else None


# endregion

# region 删除待到达或已到达的入库货件


class DeleteInboundShipmentInputSerializer(MutationInput):
    inbound_shipment_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货件编号

    mandatory = ["inbound_shipment_id"]


class DeleteInboundShipmentRequestSerializer(MutationInput):
    data = DeleteInboundShipmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteInboundShipmentRequest if pb else None


class DeleteInboundShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    inbound_shipment = InboundShipmentDetailSerializer(required=False, allow_null=True)  # 写入结果


class DeleteInboundShipmentPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_delete = DeleteInboundShipmentResultSerializer(required=False, allow_null=True)  # 删除待到达或已到达的入库货件


class DeleteInboundShipmentResponseSerializer(GatewayResponseSerializer):
    data = DeleteInboundShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteInboundShipmentResponse if pb else None


# endregion

# region 更新入库货件的仓库、采购单和运输信息


class UpdateInboundShipmentInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    inbound_shipment_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货件编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    purchase_orders_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 采购单编号
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    estimated_truck_arrival = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预计到达时间
    booking_contact_email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预约邮箱
    booking_contact_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 预约联系人
    booking_contact_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 联系电话
    container_size = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 集装箱尺寸
    load_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 装载类型
    number_carton = serializers.IntegerField(required=False, allow_null=True)  # 箱数
    pallets_quantity = serializers.IntegerField(required=False, allow_null=True)  # 托盘数
    pro_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货运单号
    shipment_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输类型
    truck_arrived_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 到达时间

    mandatory = ["inbound_shipment_id","warehouse_id","purchase_orders_ids"]
    formats = {"estimated_truck_arrival":"ISODateTime","truck_arrived_at":"ISODateTime"}


class UpdateInboundShipmentRequestSerializer(MutationInput):
    data = UpdateInboundShipmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateInboundShipmentRequest if pb else None


class UpdateInboundShipmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    inbound_shipment = InboundShipmentDetailSerializer(required=False, allow_null=True)  # 写入结果


class UpdateInboundShipmentPayloadSerializer(GatewayPayloadSerializer):
    inbound_shipment_update = UpdateInboundShipmentResultSerializer(required=False, allow_null=True)  # 更新入库货件的仓库、采购单和运输信息


class UpdateInboundShipmentResponseSerializer(GatewayResponseSerializer):
    data = UpdateInboundShipmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateInboundShipmentResponse if pb else None


# endregion
