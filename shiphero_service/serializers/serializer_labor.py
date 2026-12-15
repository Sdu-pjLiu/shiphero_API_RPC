from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""人员绩效接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_lpn import (
    CreatedLpnBoundaryShipmentLineItemSerializer,
    ListLicensePlateNumbersKitComponentSerializer,
    ListLicensePlateNumbersLineItemQuerySpecConnectionSerializer,
    ListLicensePlateNumbersOrderHistorySerializer,
    ListLicensePlateNumbersProductSerializer,
    ListLicensePlateNumbersReturnExchangeSerializer,
    ListLicensePlateNumbersReturnSerializer,
    ListLicensePlateNumbersWarehouse4526029bSerializer,
    ListLicensePlateNumbersWholesaleOrderSerializer,
    LpnBoundaryAddressSerializer,
    LpnBoundaryDimensionsSerializer,
    LpnBoundaryLabelResourceSerializer,
    LpnBoundaryLastMileLabelSerializer,
    LpnBoundaryPageInfoSerializer,
    LpnBoundaryPurchaseOrderEdgeSerializer,
)
from shiphero_service.serializers.serializer_order import (
    AssemblyComponentSerializer,
    AuthorizationSerializer,
    CaseSerializer,
    DangerousGoodsCodeSerializer,
    DimensionsSerializer,
    DoubleField,
    DynamicValueField,
    FbaInventorySerializer,
    FulfilledOrderBoundaryItemLocationSerializer,
    FulfilledOrderBoundaryKitComponentSerializer,
    FulfilledOrderBoundaryLineItemSerializer,
    FulfilledOrderBoundaryLocationSerializer,
    FulfilledOrderBoundaryLotSerializer,
    FulfilledOrderBoundaryOrderSerializer,
    FulfilledOrderBoundaryProductSerializer,
    FulfilledOrderBoundaryShipmentSerializer,
    FulfilledOrderBoundaryTotePickSerializer,
    FulfilledOrderBoundaryWarehouseProductInboundSerializer,
    FulfilledOrderBoundaryWarehouseProductSerializer,
    Int64Field,
    LineItemSerialNumberSerializer,
    LocationTypeSerializer,
    MergedOrderSerializer,
    OrderAddressSerializer,
    OrderAttachmentQuerySpecConnectionSerializer,
    OrderHoldsSerializer,
    OrderThirdPartyShipperSerializer,
    OrderWarehouseAllocationSerializer,
    PageInfoSerializer,
    ProductImageSerializer,
    ProductVendorSerializer,
    RMALabelSerializer,
    RMALabelTypeSerializer,
    ReturnAttachmentSerializer,
    ReturnHistorySerializer,
    ShippedLineItemLotSerializer,
    ShippingLinesSerializer,
    StagedInventoryItemTypeSerializer,
    WholesaleShippingDetailsSerializer,
    pb,
)


# region 查询人工作业任务


class ListLaborJobsRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    first = serializers.IntegerField(required=False, allow_null=True)  # 向后取条数
    cursor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 游标
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('warehouse_id',)

    class Meta:
        proto_class = pb.ListLaborJobsRequest if pb else None


class ListLaborJobsLaborJobReferenceSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    type = serializers.CharField(required=False, allow_null=True)  # 类型


class LaborJobReferenceSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    parent_job = ListLaborJobsLaborJobReferenceSerializer(required=False, allow_null=True)  # 上级任务


class LaborJobSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    activated = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    parent_job = LaborJobReferenceSerializer(required=False, allow_null=True)  # 上级任务
    subjobs = LaborJobReferenceSerializer(many=True, required=False, allow_null=True)  # 子任务列表
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class LaborJobEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LaborJobSerializer(required=False, allow_null=True)  # 明细


class WorkforceHeroPageInfoSerializer(proto_serializers.ProtoSerializer):
    has_next_page = serializers.BooleanField(required=False, allow_null=True)  # 有下一页
    has_previous_page = serializers.BooleanField(required=False, allow_null=True)  # 有上一页
    start_cursor = serializers.CharField(required=False, allow_null=True)  # 起始游标
    end_cursor = serializers.CharField(required=False, allow_null=True)  # 结束游标


class LaborJobPageSerializer(proto_serializers.ProtoSerializer):
    edges = LaborJobEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    page_info = WorkforceHeroPageInfoSerializer(required=False, allow_null=True)  # 分页信息


class ListLaborJobsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LaborJobPageSerializer(required=False, allow_null=True)  # 业务数据


class ListLaborJobsPayloadSerializer(GatewayPayloadSerializer):
    labor_jobs = ListLaborJobsResultSerializer(required=False, allow_null=True)  # 查询人工作业任务


class ListLaborJobsResponseSerializer(GatewayResponseSerializer):
    data = ListLaborJobsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListLaborJobsResponse if pb else None

# endregion


# region 查询人工服务计量单位

class ListLaborUnitsRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.ListLaborUnitsRequest if pb else None


class BillingLaborUnitSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号


class LaborUnitEdgeSerializer(proto_serializers.ProtoSerializer):
    node = BillingLaborUnitSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class LaborUnitConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LaborUnitEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListLaborUnitsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LaborUnitConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListLaborUnitsPayloadSerializer(GatewayPayloadSerializer):
    labor_units = ListLaborUnitsResultSerializer(required=False, allow_null=True)  # 查询人工服务计量单位


class ListLaborUnitsResponseSerializer(GatewayResponseSerializer):
    data = ListLaborUnitsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListLaborUnitsResponse if pb else None

# endregion


# region 查询仓库作业人员

class ListLaborWorkersRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    first = serializers.IntegerField(required=False, allow_null=True)  # 向后取条数
    cursor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 游标
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('warehouse_id',)

    class Meta:
        proto_class = pb.ListLaborWorkersRequest if pb else None


class LaborWorkerAlertSerializer(proto_serializers.ProtoSerializer):
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class LaborSpecialProjectSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间


class LaborShiftSerializer(proto_serializers.ProtoSerializer):
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间
    finished_at = serializers.CharField(required=False, allow_null=True)  # 结束时间


class LaborShiftManagementSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称


class LaborCurrentActivitySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间
    finished_at = serializers.CharField(required=False, allow_null=True)  # 结束时间
    last_activity_at = serializers.CharField(required=False, allow_null=True)  # 最后活动时间
    job = LaborJobReferenceSerializer(required=False, allow_null=True)  # 任务信息
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签


class LaborAssignedJobInfoSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    job = LaborJobReferenceSerializer(required=False, allow_null=True)  # 任务信息


class LaborWorkerSerializer(proto_serializers.ProtoSerializer):
    worker_id = serializers.CharField(required=False, allow_null=True)  # 工人编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    user_id = serializers.IntegerField(required=False, allow_null=True)  # 用户公开编号
    position = serializers.CharField(required=False, allow_null=True)  # 职位
    profile_image = serializers.CharField(required=False, allow_null=True)  # 头像
    alerts = LaborWorkerAlertSerializer(many=True, required=False, allow_null=True)  # 告警列表
    special_project = LaborSpecialProjectSerializer(required=False, allow_null=True)  # 特殊项目
    current_shift = LaborShiftSerializer(required=False, allow_null=True)  # 当前班次
    shifts_management = LaborShiftManagementSerializer(many=True, required=False, allow_null=True)  # 排班管理列表
    current_activity = LaborCurrentActivitySerializer(required=False, allow_null=True)  # 当前活动
    assigned_job_info = LaborAssignedJobInfoSerializer(required=False, allow_null=True)  # 已分配任务信息


class LaborWorkerEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LaborWorkerSerializer(required=False, allow_null=True)  # 明细


class LaborWorkerPageSerializer(proto_serializers.ProtoSerializer):
    edges = LaborWorkerEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    page_info = WorkforceHeroPageInfoSerializer(required=False, allow_null=True)  # 分页信息


class ListLaborWorkersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LaborWorkerPageSerializer(required=False, allow_null=True)  # 业务数据


class ListLaborWorkersPayloadSerializer(GatewayPayloadSerializer):
    labor_workers = ListLaborWorkersResultSerializer(required=False, allow_null=True)  # 查询仓库作业人员


class ListLaborWorkersResponseSerializer(GatewayResponseSerializer):
    data = ListLaborWorkersPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListLaborWorkersResponse if pb else None

# endregion


# region 查询打包人员绩效统计

class GetPackersPerformanceDashboardRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    first = serializers.IntegerField(required=False, allow_null=True)  # 向后取条数
    cursor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 游标
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('warehouse_id',)
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.GetPackersPerformanceDashboardRequest if pb else None


class PackerPerformanceStatsSerializer(proto_serializers.ProtoSerializer):
    user_id = serializers.IntegerField(required=False, allow_null=True)  # 用户公开编号
    worker_name = serializers.CharField(required=False, allow_null=True)  # 员工姓名
    shipments = serializers.IntegerField(required=False, allow_null=True)  # 发货记录
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    total_packing_seconds = DoubleField(required=False, allow_null=True)  # 装箱总时长（秒）
    time_in_job = DoubleField(required=False, allow_null=True)  # 在岗时长（秒）
    alerted_time = DoubleField(required=False, allow_null=True)  # 告警时长（秒）
    score = DoubleField(required=False, allow_null=True)  # 绩效评分
    productivity = DoubleField(required=False, allow_null=True)  # 生产率


class PackerPerformanceEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PackerPerformanceStatsSerializer(required=False, allow_null=True)  # 明细


class PackerPerformancePageSerializer(proto_serializers.ProtoSerializer):
    edges = PackerPerformanceEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    page_info = WorkforceHeroPageInfoSerializer(required=False, allow_null=True)  # 分页信息


class GetPackersPerformanceDashboardResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PackerPerformancePageSerializer(required=False, allow_null=True)  # 业务数据


class GetPackersPerformanceDashboardPayloadSerializer(GatewayPayloadSerializer):
    packers_performance_dashboard = GetPackersPerformanceDashboardResultSerializer(required=False, allow_null=True)  # 查询打包人员绩效统计


class GetPackersPerformanceDashboardResponseSerializer(GatewayResponseSerializer):
    data = GetPackersPerformanceDashboardPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetPackersPerformanceDashboardResponse if pb else None

# endregion


# region 查询每日打包数量

class ListPacksPerDayRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    user_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 用户公开编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单ID
    order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单号
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.ListPacksPerDayRequest if pb else None


class PacksBoundaryShippedLineItemLotSerializer(ShippedLineItemLotSerializer):
    """复用 ShippedLineItemLotSerializer 的同构字段。"""


class PacksBoundaryLineItemSerialNumberSerializer(LineItemSerialNumberSerializer):
    """复用 LineItemSerialNumberSerializer 的同构字段。"""


class PacksBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class PacksBoundaryDangerousGoodsCodeSerializer(DangerousGoodsCodeSerializer):
    """复用 DangerousGoodsCodeSerializer 的同构字段。"""


class PacksBoundaryTotePickSerializer(FulfilledOrderBoundaryTotePickSerializer):
    """复用 FulfilledOrderBoundaryTotePickSerializer 的同构字段。"""


class ListPacksPerDayLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数量
    quantity_shipped = serializers.IntegerField(required=False, allow_null=True)  # 已发货数量
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    quantity_allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    backorder_quantity = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补数量
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 是否可退货
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = PacksBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = PacksBoundaryTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class PacksBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class PacksBoundaryLocationSerializer(FulfilledOrderBoundaryLocationSerializer):
    """复用 FulfilledOrderBoundaryLocationSerializer 的同构字段。"""


class ListPacksPerDayLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PacksBoundaryLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PacksBoundaryLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class PacksBoundaryPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LpnBoundaryPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    locations = PacksBoundaryLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = PacksBoundaryPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class ListPacksPerDayShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = ListPacksPerDayLineItemSerializer(required=False, allow_null=True)  # 订单明细
    lot = ListPacksPerDayLotSerializer(required=False, allow_null=True)  # 批次
    lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class ListPacksPerDayShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class PacksBoundaryShipmentSerializer(FulfilledOrderBoundaryShipmentSerializer):
    """复用 FulfilledOrderBoundaryShipmentSerializer 的同构字段。"""


class ListPacksPerDayOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(required=False, allow_null=True)  # 下单时间
    total_tax = serializers.CharField(required=False, allow_null=True)  # 税额合计
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(required=False, allow_null=True)  # 折扣合计
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货面单
    custom_invoice_url = serializers.CharField(required=False, allow_null=True)  # 自定义发票地址
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = ShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = OrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = OrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = ListLicensePlateNumbersLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = PacksBoundaryShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListLicensePlateNumbersReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = OrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = OrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 要求签收
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 要求成人签收
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 是否含酒精
    expected_weight_in_oz = serializers.CharField(required=False, allow_null=True)  # 预计重量（盎司）
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 是否投保
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    has_dry_ice = serializers.BooleanField(required=False, allow_null=True)  # 是否含干冰
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆单
    hold_until_date = serializers.CharField(required=False, allow_null=True)  # 暂停截止日期
    incoterms = serializers.CharField(required=False, allow_null=True)  # 国际贸易术语
    tax_id = serializers.CharField(required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(required=False, allow_null=True)  # 税种
    dry_ice_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 干冰重量（磅）
    ftr_exemption = serializers.CharField(required=False, allow_null=True)  # 外贸申报豁免
    ftr_exemption_value = serializers.CharField(required=False, allow_null=True)  # 豁免值
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 是否商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(required=False, allow_null=True)  # 服务点ID
    partner_source_name = serializers.CharField(required=False, allow_null=True)  # 合作方来源名称
    order_history = ListLicensePlateNumbersOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = MergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = OrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = ListLicensePlateNumbersWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class PacksBoundaryLineItemSerializer(FulfilledOrderBoundaryLineItemSerializer):
    """复用 FulfilledOrderBoundaryLineItemSerializer 的同构字段。"""


class PacksBoundaryLotSerializer(FulfilledOrderBoundaryLotSerializer):
    """复用 FulfilledOrderBoundaryLotSerializer 的同构字段。"""


class ListPacksPerDayShipmentLineItem363e0b40Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = PacksBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    lot = PacksBoundaryLotSerializer(required=False, allow_null=True)  # 批次
    lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class ListPacksPerDayShipmentLineItemEdgee33371f1Serializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayShipmentLineItem363e0b40Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayShipmentLineItemConnectiona3a845afSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayShipmentLineItemEdgee33371f1Serializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayShippingLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    box_id = serializers.CharField(required=False, allow_null=True)  # 箱ID
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    alternate_tracking_id = serializers.CharField(required=False, allow_null=True)  # 备用物流追踪ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    order_account_id = serializers.CharField(required=False, allow_null=True)  # 订单账号ID
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    device_id = serializers.CharField(required=False, allow_null=True)  # 设备ID
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    packing_slip = serializers.CharField(required=False, allow_null=True)  # 装箱单
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    carrier_account_id = serializers.CharField(required=False, allow_null=True)  # 承运商账号ID
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    dimensions = LpnBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = ListPacksPerDayOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ListPacksPerDayShipmentLineItemConnectiona3a845afSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LpnBoundaryLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class PacksBoundaryDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class PacksBoundaryWarehouseProductSerializer(FulfilledOrderBoundaryWarehouseProductSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductSerializer 的同构字段。"""


class PacksBoundaryFbaInventorySerializer(FbaInventorySerializer):
    """复用 FbaInventorySerializer 的同构字段。"""


class PacksBoundaryProductImageSerializer(ProductImageSerializer):
    """复用 ProductImageSerializer 的同构字段。"""


class PacksBoundaryProductVendorSerializer(ProductVendorSerializer):
    """复用 ProductVendorSerializer 的同构字段。"""


class PacksBoundaryKitComponentSerializer(FulfilledOrderBoundaryKitComponentSerializer):
    """复用 FulfilledOrderBoundaryKitComponentSerializer 的同构字段。"""


class PacksBoundaryAssemblyComponentSerializer(AssemblyComponentSerializer):
    """复用 AssemblyComponentSerializer 的同构字段。"""


class PacksBoundaryCaseSerializer(CaseSerializer):
    """复用 CaseSerializer 的同构字段。"""


class ListPacksPerDayProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(required=False, allow_null=True)  # 生产国
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    final_sale = serializers.BooleanField(required=False, allow_null=True)  # 最终销售
    product_profile_id = serializers.CharField(required=False, allow_null=True)  # 商品配置ID
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    customs_description = serializers.CharField(required=False, allow_null=True)  # 报关描述
    not_owned = serializers.BooleanField(required=False, allow_null=True)  # 是否非自有
    dropship = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    needs_serial_number = serializers.BooleanField(required=False, allow_null=True)  # 是否需要序列号
    thumbnail = serializers.CharField(required=False, allow_null=True)  # 缩略图
    large_thumbnail = serializers.CharField(required=False, allow_null=True)  # 大缩略图
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    product_note = serializers.CharField(required=False, allow_null=True)  # 商品备注
    virtual = serializers.BooleanField(required=False, allow_null=True)  # 是否虚拟商品
    ignore_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票中忽略
    ignore_on_customs = serializers.BooleanField(required=False, allow_null=True)  # 报关时忽略
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    needs_lot_tracking = serializers.BooleanField(required=False, allow_null=True)  # 是否跟踪批次
    is_assembly = serializers.BooleanField(required=False, allow_null=True)  # 是否组装品
    packer_note = serializers.CharField(required=False, allow_null=True)  # 打包员备注
    size = serializers.CharField(required=False, allow_null=True)  # 尺码
    style = serializers.CharField(required=False, allow_null=True)  # 款式
    merchant_product_id = serializers.CharField(required=False, allow_null=True)  # 商家商品ID
    non_standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 非标准制造商商品ID
    standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 标准制造商商品ID
    vendor_part_number = serializers.CharField(required=False, allow_null=True)  # 供应商零件号
    consumer_package_code = serializers.CharField(required=False, allow_null=True)  # 消费包装代码
    buyer_part_number = serializers.CharField(required=False, allow_null=True)  # 买方零件号
    buyer_style_number = serializers.CharField(required=False, allow_null=True)  # 买方款号
    auto_pack = serializers.BooleanField(required=False, allow_null=True)  # 自动打包
    must_ship_alone = serializers.BooleanField(required=False, allow_null=True)  # 必须单独发货
    warehouse_products = PacksBoundaryWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = PacksBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = PacksBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = PacksBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = PacksBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = PacksBoundaryKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = PacksBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = PacksBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class ListPacksPerDayProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayProductEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayWarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = ListPacksPerDayProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class ListPacksPerDayLineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListPacksPerDayReturnLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    restock = serializers.IntegerField(required=False, allow_null=True)  # 重新入库数量
    condition = serializers.CharField(required=False, allow_null=True)  # 商品状况
    is_component = serializers.BooleanField(required=False, allow_null=True)  # 是否组件
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    line_item = ListPacksPerDayLineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = ListPacksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库


class PacksBoundaryOrderSerializer(FulfilledOrderBoundaryOrderSerializer):
    """复用 FulfilledOrderBoundaryOrderSerializer 的同构字段。"""


class ListPacksPerDayReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    labels = RMALabelTypeSerializer(many=True, required=False, allow_null=True)  # 面单列表
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = ListPacksPerDayReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ListLicensePlateNumbersReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class PacksBoundaryWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位


class ListPacksPerDayWholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PacksBoundaryWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayWholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayWholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListPacksPerDayWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    version = serializers.CharField(required=False, allow_null=True)  # 版本
    fulfillment_flow = serializers.CharField(required=False, allow_null=True)  # 履约流程
    shipping_option = serializers.CharField(required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位ID
    picking_flow = serializers.CharField(required=False, allow_null=True)  # 拣货流程
    outbound_progress = serializers.CharField(required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(required=False, allow_null=True)  # 提货日期
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    status_message = serializers.CharField(required=False, allow_null=True)  # 状态说明
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    preparation_date = serializers.CharField(required=False, allow_null=True)  # 备货日期
    is_packed_externally = serializers.BooleanField(required=False, allow_null=True)  # 是否外部打包
    packing_layout = DynamicValueField(required=False, allow_null=True)  # 装箱布局
    order_type = serializers.CharField(required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 是否需要GS1标签
    trading_partner_id = serializers.CharField(required=False, allow_null=True)  # 交易伙伴ID
    trading_partner_name = serializers.CharField(required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(required=False, allow_null=True)  # 门店编号
    store_address1 = serializers.CharField(required=False, allow_null=True)  # 门店地址
    store_city = serializers.CharField(required=False, allow_null=True)  # 门店城市
    store_country = serializers.CharField(required=False, allow_null=True)  # 门店国家
    store_state = serializers.CharField(required=False, allow_null=True)  # 门店州省
    store_zip = serializers.CharField(required=False, allow_null=True)  # 门店邮编
    distribution_center = serializers.CharField(required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(required=False, allow_null=True)  # 最早发货日期
    ship_no_later_than_date = serializers.CharField(required=False, allow_null=True)  # 最晚发货日期
    depositor_order_number = serializers.CharField(required=False, allow_null=True)  # 货主订单号
    department = serializers.CharField(required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(required=False, allow_null=True)  # 事业部
    service_level = serializers.CharField(required=False, allow_null=True)  # 服务等级
    internal_supplier_number = serializers.CharField(required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(required=False, allow_null=True)  # 报价单号
    sales_requirement_code = serializers.CharField(required=False, allow_null=True)  # 销售要求代码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考字段
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = ListPacksPerDayWholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class ListPacksPerDayOrder33afcdd3Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(required=False, allow_null=True)  # 下单时间
    total_tax = serializers.CharField(required=False, allow_null=True)  # 税额合计
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(required=False, allow_null=True)  # 折扣合计
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货面单
    custom_invoice_url = serializers.CharField(required=False, allow_null=True)  # 自定义发票地址
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = ShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = OrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = OrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = ListPacksPerDayLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = PacksBoundaryShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListPacksPerDayReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = OrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = OrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 要求签收
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 要求成人签收
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 是否含酒精
    expected_weight_in_oz = serializers.CharField(required=False, allow_null=True)  # 预计重量（盎司）
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 是否投保
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    has_dry_ice = serializers.BooleanField(required=False, allow_null=True)  # 是否含干冰
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆单
    hold_until_date = serializers.CharField(required=False, allow_null=True)  # 暂停截止日期
    incoterms = serializers.CharField(required=False, allow_null=True)  # 国际贸易术语
    tax_id = serializers.CharField(required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(required=False, allow_null=True)  # 税种
    dry_ice_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 干冰重量（磅）
    ftr_exemption = serializers.CharField(required=False, allow_null=True)  # 外贸申报豁免
    ftr_exemption_value = serializers.CharField(required=False, allow_null=True)  # 豁免值
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 是否商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(required=False, allow_null=True)  # 服务点ID
    partner_source_name = serializers.CharField(required=False, allow_null=True)  # 合作方来源名称
    order_history = ListLicensePlateNumbersOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = MergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = OrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = ListPacksPerDayWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class ListPacksPerDayShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = ListPacksPerDayShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ListPacksPerDayShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListPacksPerDayWarehouseSerializer(required=False, allow_null=True)  # 仓库
    order = ListPacksPerDayOrder33afcdd3Serializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class ListPacksPerDayTotePickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    current = serializers.IntegerField(required=False, allow_null=True)  # 当前值
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    line_item = PacksBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = PacksBoundaryLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class ListPacksPerDayLineItem7e5d806fSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数量
    quantity_shipped = serializers.IntegerField(required=False, allow_null=True)  # 已发货数量
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    quantity_allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    backorder_quantity = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补数量
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 是否可退货
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = ListPacksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = ListPacksPerDayTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class ListPacksPerDayLineItemQuerySpecEdgee1b0e329Serializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayLineItem7e5d806fSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayLineItemQuerySpecConnection8d1f5c3dSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayLineItemQuerySpecEdgee1b0e329Serializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class PacksBoundaryShipmentLineItemSerializer(CreatedLpnBoundaryShipmentLineItemSerializer):
    """复用 CreatedLpnBoundaryShipmentLineItemSerializer 的同构字段。"""


class ListPacksPerDayShipmentLineItemEdge6e71b463Serializer(proto_serializers.ProtoSerializer):
    node = PacksBoundaryShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayShipmentLineItemConnection717f06ccSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayShipmentLineItemEdge6e71b463Serializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayShippingLabela3927c44Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    box_id = serializers.CharField(required=False, allow_null=True)  # 箱ID
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    alternate_tracking_id = serializers.CharField(required=False, allow_null=True)  # 备用物流追踪ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    order_account_id = serializers.CharField(required=False, allow_null=True)  # 订单账号ID
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    device_id = serializers.CharField(required=False, allow_null=True)  # 设备ID
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    packing_slip = serializers.CharField(required=False, allow_null=True)  # 装箱单
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    carrier_account_id = serializers.CharField(required=False, allow_null=True)  # 承运商账号ID
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = LpnBoundaryLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ListPacksPerDayShipmentLineItemConnection717f06ccSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LpnBoundaryLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class ListPacksPerDayProductEdged469495fSerializer(proto_serializers.ProtoSerializer):
    node = PacksBoundaryProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayProductConnection66c8029bSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayProductEdged469495fSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayWarehouse1ba27625Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志链接
    phone_number = serializers.CharField(required=False, allow_null=True)  # 联系电话
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣选今日或之前要求发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除可售库存
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = ListPacksPerDayProductConnection66c8029bSerializer(required=False, allow_null=True)  # 仓库商品分页


class ListPacksPerDayShipmentf2d3647fSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = ListPacksPerDayShipmentLineItemConnectiona3a845afSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = ListPacksPerDayShippingLabela3927c44Serializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = ListPacksPerDayWarehouse1ba27625Serializer(required=False, allow_null=True)  # 仓库
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class ListPacksPerDayReturnLineItemf7462c17Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    restock = serializers.IntegerField(required=False, allow_null=True)  # 重新入库数量
    condition = serializers.CharField(required=False, allow_null=True)  # 商品状况
    is_component = serializers.BooleanField(required=False, allow_null=True)  # 是否组件
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    line_item = ListPacksPerDayLineItem7e5d806fSerializer(required=False, allow_null=True)  # 订单明细
    product = ListLicensePlateNumbersProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库


class ListPacksPerDayReturn377f9656Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    labels = RMALabelTypeSerializer(many=True, required=False, allow_null=True)  # 面单列表
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = LpnBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = ListPacksPerDayReturnLineItemf7462c17Serializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = ListLicensePlateNumbersReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class PacksBoundaryStagedInventoryItemTypeSerializer(StagedInventoryItemTypeSerializer):
    """复用 StagedInventoryItemTypeSerializer 的同构字段。"""


class ListPacksPerDayWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item = PacksBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = PacksBoundaryStagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class ListPacksPerDayWholesaleLineItemsQuerySpecEdgee2ebf425Serializer(proto_serializers.ProtoSerializer):
    node = ListPacksPerDayWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPacksPerDayWholesaleLineItemsQuerySpecConnectioncac0c57dSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPacksPerDayWholesaleLineItemsQuerySpecEdgee2ebf425Serializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListPacksPerDayWholesaleOrder842ddbd7Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    version = serializers.CharField(required=False, allow_null=True)  # 版本
    fulfillment_flow = serializers.CharField(required=False, allow_null=True)  # 履约流程
    shipping_option = serializers.CharField(required=False, allow_null=True)  # 配送选项
    staging_location_id = serializers.IntegerField(required=False, allow_null=True)  # 暂存库位ID
    picking_flow = serializers.CharField(required=False, allow_null=True)  # 拣货流程
    outbound_progress = serializers.CharField(required=False, allow_null=True)  # 出库进度
    pickup_date = serializers.CharField(required=False, allow_null=True)  # 提货日期
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    status_message = serializers.CharField(required=False, allow_null=True)  # 状态说明
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    preparation_date = serializers.CharField(required=False, allow_null=True)  # 备货日期
    is_packed_externally = serializers.BooleanField(required=False, allow_null=True)  # 是否外部打包
    packing_layout = DynamicValueField(required=False, allow_null=True)  # 装箱布局
    order_type = serializers.CharField(required=False, allow_null=True)  # 订单类型
    gs1_labels_required = serializers.BooleanField(required=False, allow_null=True)  # 是否需要GS1标签
    trading_partner_id = serializers.CharField(required=False, allow_null=True)  # 交易伙伴ID
    trading_partner_name = serializers.CharField(required=False, allow_null=True)  # 交易伙伴名称
    store_location_number = serializers.CharField(required=False, allow_null=True)  # 门店编号
    store_address1 = serializers.CharField(required=False, allow_null=True)  # 门店地址
    store_city = serializers.CharField(required=False, allow_null=True)  # 门店城市
    store_country = serializers.CharField(required=False, allow_null=True)  # 门店国家
    store_state = serializers.CharField(required=False, allow_null=True)  # 门店州省
    store_zip = serializers.CharField(required=False, allow_null=True)  # 门店邮编
    distribution_center = serializers.CharField(required=False, allow_null=True)  # 配送中心
    distribution_center_number = serializers.CharField(required=False, allow_null=True)  # 配送中心编号
    purchase_order_type = serializers.CharField(required=False, allow_null=True)  # 采购单类型
    vendor = serializers.CharField(required=False, allow_null=True)  # 供应商
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    requested_delivery_date = serializers.CharField(required=False, allow_null=True)  # 要求送达日期
    ship_not_before_date = serializers.CharField(required=False, allow_null=True)  # 最早发货日期
    ship_no_later_than_date = serializers.CharField(required=False, allow_null=True)  # 最晚发货日期
    depositor_order_number = serializers.CharField(required=False, allow_null=True)  # 货主订单号
    department = serializers.CharField(required=False, allow_null=True)  # 部门
    department_number = serializers.CharField(required=False, allow_null=True)  # 部门编号
    customer_po_number = serializers.CharField(required=False, allow_null=True)  # 客户采购单号
    division = serializers.CharField(required=False, allow_null=True)  # 事业部
    service_level = serializers.CharField(required=False, allow_null=True)  # 服务等级
    internal_supplier_number = serializers.CharField(required=False, allow_null=True)  # 内部供应商编号
    terms_of_sale = serializers.CharField(required=False, allow_null=True)  # 销售条款
    retailer_notes = serializers.CharField(required=False, allow_null=True)  # 零售商备注
    quote_number = serializers.CharField(required=False, allow_null=True)  # 报价单号
    sales_requirement_code = serializers.CharField(required=False, allow_null=True)  # 销售要求代码
    reference_fields = DynamicValueField(required=False, allow_null=True)  # 参考字段
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order = PacksBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = ListPacksPerDayWholesaleLineItemsQuerySpecConnectioncac0c57dSerializer(required=False, allow_null=True)  # 批发商品明细


class ListPacksPerDayOrder4fa34c3fSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(required=False, allow_null=True)  # 下单时间
    total_tax = serializers.CharField(required=False, allow_null=True)  # 税额合计
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(required=False, allow_null=True)  # 折扣合计
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货面单
    custom_invoice_url = serializers.CharField(required=False, allow_null=True)  # 自定义发票地址
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = ShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = OrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = OrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = ListPacksPerDayLineItemQuerySpecConnection8d1f5c3dSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = ListPacksPerDayShipmentf2d3647fSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ListPacksPerDayReturn377f9656Serializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = OrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = OrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 要求签收
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 要求成人签收
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 是否含酒精
    expected_weight_in_oz = serializers.CharField(required=False, allow_null=True)  # 预计重量（盎司）
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 是否投保
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    has_dry_ice = serializers.BooleanField(required=False, allow_null=True)  # 是否含干冰
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆单
    hold_until_date = serializers.CharField(required=False, allow_null=True)  # 暂停截止日期
    incoterms = serializers.CharField(required=False, allow_null=True)  # 国际贸易术语
    tax_id = serializers.CharField(required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(required=False, allow_null=True)  # 税种
    dry_ice_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 干冰重量（磅）
    ftr_exemption = serializers.CharField(required=False, allow_null=True)  # 外贸申报豁免
    ftr_exemption_value = serializers.CharField(required=False, allow_null=True)  # 豁免值
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 是否商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(required=False, allow_null=True)  # 服务点ID
    partner_source_name = serializers.CharField(required=False, allow_null=True)  # 合作方来源名称
    order_history = ListLicensePlateNumbersOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = MergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = OrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = ListPacksPerDayWholesaleOrder842ddbd7Serializer(required=False, allow_null=True)  # 批发订单


class PackageSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    user_first_name = serializers.CharField(required=False, allow_null=True)  # 操作人员名字
    user_last_name = serializers.CharField(required=False, allow_null=True)  # 操作人员姓氏
    total_items = serializers.IntegerField(required=False, allow_null=True)  # 商品总数
    unique_items = serializers.IntegerField(required=False, allow_null=True)  # 不同商品数量
    barcodes_scanned = serializers.IntegerField(required=False, allow_null=True)  # 已扫描条码数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    shipment = ListPacksPerDayShipmentSerializer(required=False, allow_null=True)  # 按货件公开编号查询发货详情
    order = ListPacksPerDayOrder4fa34c3fSerializer(required=False, allow_null=True)  # 订单


class PackageEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PackageSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PackageConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = LpnBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PackageEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPacksPerDayResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PackageConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListPacksPerDayPayloadSerializer(GatewayPayloadSerializer):
    packs_per_day = ListPacksPerDayResultSerializer(required=False, allow_null=True)  # 查询每日打包数量


class ListPacksPerDayResponseSerializer(GatewayResponseSerializer):
    data = ListPacksPerDayPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListPacksPerDayResponse if pb else None

# endregion


# region 查询拣货人员绩效统计

class GetPickersPerformanceDashboardRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    first = serializers.IntegerField(required=False, allow_null=True)  # 向后取条数
    cursor = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 游标
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('warehouse_id',)
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.GetPickersPerformanceDashboardRequest if pb else None


class PickerPerformanceStatsSerializer(proto_serializers.ProtoSerializer):
    user_id = serializers.IntegerField(required=False, allow_null=True)  # 用户公开编号
    worker_name = serializers.CharField(required=False, allow_null=True)  # 员工姓名
    batches = serializers.IntegerField(required=False, allow_null=True)  # 批次数
    orders = serializers.IntegerField(required=False, allow_null=True)  # 订单数量
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    total_picking_seconds = DoubleField(required=False, allow_null=True)  # 拣货总时长（秒）
    transition_time = DoubleField(required=False, allow_null=True)  # 活动转换时长（秒）
    time_in_job = DoubleField(required=False, allow_null=True)  # 在岗时长（秒）
    alerted_time = DoubleField(required=False, allow_null=True)  # 告警时长（秒）
    score = DoubleField(required=False, allow_null=True)  # 绩效评分
    productivity = DoubleField(required=False, allow_null=True)  # 生产率


class PickerPerformanceEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PickerPerformanceStatsSerializer(required=False, allow_null=True)  # 明细


class PickerPerformancePageSerializer(proto_serializers.ProtoSerializer):
    edges = PickerPerformanceEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    page_info = WorkforceHeroPageInfoSerializer(required=False, allow_null=True)  # 分页信息


class GetPickersPerformanceDashboardResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PickerPerformancePageSerializer(required=False, allow_null=True)  # 业务数据


class GetPickersPerformanceDashboardPayloadSerializer(GatewayPayloadSerializer):
    pickers_performance_dashboard = GetPickersPerformanceDashboardResultSerializer(required=False, allow_null=True)  # 查询拣货人员绩效统计


class GetPickersPerformanceDashboardResponseSerializer(GatewayResponseSerializer):
    data = GetPickersPerformanceDashboardPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetPickersPerformanceDashboardResponse if pb else None

# endregion


# region 查询每日拣货数量

class ListPicksPerDayRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}

    def validate(self, attrs):
        """省略字段保留上游默认值，非空字段拒绝显式 null。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.ListPicksPerDayRequest if pb else None


class PicksBoundaryProductSerializer(FulfilledOrderBoundaryProductSerializer):
    """复用 FulfilledOrderBoundaryProductSerializer 的同构字段。"""


class PicksBoundaryWarehouseProductInboundSerializer(FulfilledOrderBoundaryWarehouseProductInboundSerializer):
    """复用 FulfilledOrderBoundaryWarehouseProductInboundSerializer 的同构字段。"""


class ListPicksPerDayWarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PicksBoundaryWarehouseProductInboundSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPicksPerDayWarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPicksPerDayWarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class PicksBoundaryItemLocationSerializer(FulfilledOrderBoundaryItemLocationSerializer):
    """复用 FulfilledOrderBoundaryItemLocationSerializer 的同构字段。"""


class ListPicksPerDayItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PicksBoundaryItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPicksPerDayItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPicksPerDayItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPicksPerDayWarehouseProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    warehouse_identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    inventory_overstock_bin = serializers.CharField(required=False, allow_null=True)  # 溢出库存货位
    reserve_inventory = serializers.IntegerField(required=False, allow_null=True)  # 预留库存
    replenishment_level = serializers.IntegerField(required=False, allow_null=True)  # 补货水位
    replenishment_max_level = serializers.IntegerField(required=False, allow_null=True)  # 补货上限
    replenishment_increment = serializers.IntegerField(required=False, allow_null=True)  # 补货增量
    reorder_amount = serializers.IntegerField(required=False, allow_null=True)  # 再订购数量
    reorder_level = serializers.IntegerField(required=False, allow_null=True)  # 再订购水位
    backorder = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补量
    allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配量
    available = serializers.IntegerField(required=False, allow_null=True)  # 可用量
    non_sellable_quantity = serializers.IntegerField(required=False, allow_null=True)  # 不可售数量
    in_tote = serializers.IntegerField(required=False, allow_null=True)  # 周转箱内数量
    custom = serializers.BooleanField(required=False, allow_null=True)  # 是否自定义
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    warehouse = ListLicensePlateNumbersWarehouse4526029bSerializer(required=False, allow_null=True)  # 仓库
    product = PicksBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = ListPicksPerDayWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = ListPicksPerDayItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class ListPicksPerDayProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(required=False, allow_null=True)  # 生产国
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    final_sale = serializers.BooleanField(required=False, allow_null=True)  # 最终销售
    product_profile_id = serializers.CharField(required=False, allow_null=True)  # 商品配置ID
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    customs_description = serializers.CharField(required=False, allow_null=True)  # 报关描述
    not_owned = serializers.BooleanField(required=False, allow_null=True)  # 是否非自有
    dropship = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    needs_serial_number = serializers.BooleanField(required=False, allow_null=True)  # 是否需要序列号
    thumbnail = serializers.CharField(required=False, allow_null=True)  # 缩略图
    large_thumbnail = serializers.CharField(required=False, allow_null=True)  # 大缩略图
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    product_note = serializers.CharField(required=False, allow_null=True)  # 商品备注
    virtual = serializers.BooleanField(required=False, allow_null=True)  # 是否虚拟商品
    ignore_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票中忽略
    ignore_on_customs = serializers.BooleanField(required=False, allow_null=True)  # 报关时忽略
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    needs_lot_tracking = serializers.BooleanField(required=False, allow_null=True)  # 是否跟踪批次
    is_assembly = serializers.BooleanField(required=False, allow_null=True)  # 是否组装品
    packer_note = serializers.CharField(required=False, allow_null=True)  # 打包员备注
    size = serializers.CharField(required=False, allow_null=True)  # 尺码
    style = serializers.CharField(required=False, allow_null=True)  # 款式
    merchant_product_id = serializers.CharField(required=False, allow_null=True)  # 商家商品ID
    non_standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 非标准制造商商品ID
    standard_manufacturer_product_id = serializers.CharField(required=False, allow_null=True)  # 标准制造商商品ID
    vendor_part_number = serializers.CharField(required=False, allow_null=True)  # 供应商零件号
    consumer_package_code = serializers.CharField(required=False, allow_null=True)  # 消费包装代码
    buyer_part_number = serializers.CharField(required=False, allow_null=True)  # 买方零件号
    buyer_style_number = serializers.CharField(required=False, allow_null=True)  # 买方款号
    auto_pack = serializers.BooleanField(required=False, allow_null=True)  # 自动打包
    must_ship_alone = serializers.BooleanField(required=False, allow_null=True)  # 必须单独发货
    warehouse_products = ListPicksPerDayWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = PacksBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = PacksBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = PacksBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = PicksBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = ListLicensePlateNumbersKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = PacksBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = PacksBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class PicksBoundaryLineItemSerializer(FulfilledOrderBoundaryLineItemSerializer):
    """复用 FulfilledOrderBoundaryLineItemSerializer 的同构字段。"""


class PicksBoundaryLotSerializer(FulfilledOrderBoundaryLotSerializer):
    """复用 FulfilledOrderBoundaryLotSerializer 的同构字段。"""


class ListPicksPerDayLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PicksBoundaryLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ListPicksPerDayLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ListPicksPerDayLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPicksPerDayLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = LocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = PacksBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = ListPacksPerDayProductConnection66c8029bSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = ListPicksPerDayLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class ListPicksPerDayTotePickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    current = serializers.IntegerField(required=False, allow_null=True)  # 当前值
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    line_item = PicksBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = ListPicksPerDayLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class ListPicksPerDayLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数量
    quantity_shipped = serializers.IntegerField(required=False, allow_null=True)  # 已发货数量
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    quantity_allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    backorder_quantity = serializers.IntegerField(required=False, allow_null=True)  # 缺货待补数量
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 是否可退货
    customs_value = serializers.CharField(required=False, allow_null=True)  # 报关价值
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipped_line_item_lots = PacksBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = PacksBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = ListPicksPerDayProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = PacksBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = ListPicksPerDayTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class PickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    pending_shipment_line_item_id = serializers.CharField(required=False, allow_null=True)  # 待发货明细编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    user_first_name = serializers.CharField(required=False, allow_null=True)  # 操作人员名字
    user_last_name = serializers.CharField(required=False, allow_null=True)  # 操作人员姓氏
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    pick_type = serializers.CharField(required=False, allow_null=True)  # 拣货类型
    barcode_scanned = serializers.CharField(required=False, allow_null=True)  # 是否已扫描条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    line_item = ListPicksPerDayLineItemSerializer(required=False, allow_null=True)  # 订单明细
    order = ListPacksPerDayOrder4fa34c3fSerializer(required=False, allow_null=True)  # 订单


class PickEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PickSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PickConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PacksBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PickEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListPicksPerDayResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = PickConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListPicksPerDayPayloadSerializer(GatewayPayloadSerializer):
    picks_per_day = ListPicksPerDayResultSerializer(required=False, allow_null=True)  # 查询每日拣货数量


class ListPicksPerDayResponseSerializer(GatewayResponseSerializer):
    data = ListPicksPerDayPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListPicksPerDayResponse if pb else None

# endregion
