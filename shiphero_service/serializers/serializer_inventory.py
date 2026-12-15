from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
# region 按SKU或采购单公开编号查询有效期批次首页
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import (
    AddressInputSerializer,
    MutationInput,
)
from shiphero_service.serializers.serializer_order import (
    AddressSerializer,
    CatalogWarehouseSerializer,
    FulfillOrderPurchaseOrderTrackingNumberSerializer,
    Int64Field,
    ItemLocationConnectionSerializer,
    ItemLocationEdgeSerializer,
    ItemLocationSerializer,
    LicensePlateNumberConnectionSerializer,
    LicensePlateNumberEdgeSerializer,
    LicensePlateNumberSerializer,
    LocationSerializer,
    LotConnectionSerializer,
    LotSerializer,
    OrderSerializer,
    PageInfoSerializer,
    ProductSerializer,
    PurchaseOrderSerializer,
    WarehouseCatalogSerializer,
    WarehouseProductSerializer,
    WarehouseSerializer,
    pb,
)


class VendorSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    account_number = serializers.CharField(required=False, allow_null=True)  # 账户号码
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    currency = serializers.CharField(required=False, allow_null=True)  # 币种
    internal_note = serializers.CharField(required=False, allow_null=True)  # 内部备注
    default_po_note = serializers.CharField(required=False, allow_null=True)  # 采购默认备注
    logo = serializers.CharField(required=False, allow_null=True)  # 标志
    partner_vendor_id = serializers.IntegerField(required=False, allow_null=True)  # 外部供应商编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class PurchaseOrderLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 明细编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    vendor_sku = serializers.CharField(required=False, allow_null=True)  # 供应商编码
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    variant_id = serializers.IntegerField(required=False, allow_null=True)  # 规格编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 收货数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(required=False, allow_null=True)  # 规格名称
    expected_weight_in_lbs = serializers.CharField(required=False, allow_null=True)  # 预计磅重
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 外部明细编号
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    vendor = VendorSerializer(required=False, allow_null=True)  # 供应商
    product = WarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品
    expiration_lots = LotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class PurchaseOrderLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PurchaseOrderLineItemSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PurchaseOrderLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class PurchaseOrderAttachmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 附件编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    url = serializers.CharField(required=False, allow_null=True)  # 链接
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_li_sku = serializers.CharField(required=False, allow_null=True)  # 明细商品编码
    description = serializers.CharField(required=False, allow_null=True)  # 描述
    filename = serializers.CharField(required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(required=False, allow_null=True)  # 类型
    file_size = serializers.IntegerField(required=False, allow_null=True)  # 大小
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class PurchaseOrderAttachmentEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PurchaseOrderAttachmentSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PurchaseOrderAttachmentConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderAttachmentEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class PurchaseOrderTrackingNumberSerializer(FulfillOrderPurchaseOrderTrackingNumberSerializer):
    """复用 FulfillOrderPurchaseOrderTrackingNumberSerializer 的同构字段。"""


class PurchaseOrderTrackingNumberEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PurchaseOrderTrackingNumberSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class PurchaseOrderTrackingNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderTrackingNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class DetailedPurchaseOrderSerializer(PurchaseOrderSerializer):
    line_items = PurchaseOrderLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    attachments = PurchaseOrderAttachmentConnectionSerializer(required=False, allow_null=True)  # 附件
    vendor = VendorSerializer(required=False, allow_null=True)  # 供应商
    warehouse = WarehouseSerializer(required=False, allow_null=True)  # 仓库
    tracking_numbers = PurchaseOrderTrackingNumberConnectionSerializer(required=False, allow_null=True)  # 运单


class DetailedPurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = DetailedPurchaseOrderSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class DetailedPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = DetailedPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LotPurchaseSerializer(DetailedPurchaseOrderSerializer):
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库


class LotPurchaseEdgeSerializer(DetailedPurchaseOrderEdgeSerializer):
    node = LotPurchaseSerializer(required=False, allow_null=True)  # 记录


class LotPurchaseConnectionSerializer(DetailedPurchaseOrderConnectionSerializer):
    edges = LotPurchaseEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class CatalogLocationSerializer(LocationSerializer):
    products = WarehouseCatalogSerializer(required=False, allow_null=True)  # 商品分页


class CatalogLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CatalogLocationSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CatalogLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CatalogLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ExpirationLotSerializer(LotSerializer):
    locations = CatalogLocationConnectionSerializer(required=False, allow_null=True)  # 库位
    purchase_orders = DetailedPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class ExpirationLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ExpirationLotSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ExpirationLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ExpirationLotEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListExpirationLotsRequestSerializer(proto_serializers.ProtoSerializer):
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListExpirationLotsRequest if pb else None


class ListExpirationLotsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ExpirationLotConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListExpirationLotsPayloadSerializer(GatewayPayloadSerializer):
    expiration_lots = ListExpirationLotsResultSerializer(required=False, allow_null=True)  # 按SKU或采购单公开编号查询有效期批次首页


class ListExpirationLotsResponseSerializer(GatewayResponseSerializer):
    data = ListExpirationLotsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListExpirationLotsResponse if pb else None


# endregion


# region 按商品、仓库、库位和时间范围查询库存变更首页


class InventoryChangeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 变更编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    previous_on_hand = serializers.IntegerField(required=False, allow_null=True)  # 变更前库存
    change_in_on_hand = serializers.IntegerField(required=False, allow_null=True)  # 变更数量
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    cycle_counted = serializers.BooleanField(required=False, allow_null=True)  # 是否盘点
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    lot_id = serializers.CharField(required=False, allow_null=True)  # 批次编号
    lot_name = serializers.CharField(required=False, allow_null=True)  # 批次名
    lot_expiration = serializers.CharField(required=False, allow_null=True)  # 到期日
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    product = ProductSerializer(required=False, allow_null=True)  # 商品
    location = CatalogLocationSerializer(required=False, allow_null=True)  # 库位


class InventoryChangeEdgeSerializer(proto_serializers.ProtoSerializer):
    node = InventoryChangeSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class InventoryChangeConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = InventoryChangeEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListInventoryChangesRequestSerializer(proto_serializers.ProtoSerializer):
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    location_name = serializers.CharField(required=False, allow_null=True)  # 库位名
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始时间
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束时间
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    reason = serializers.CharField(required=False, allow_null=True)  # 变更原因
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间范围，保留调用方原始时区。"""
        bounds = [serializers.DateTimeField().run_validation(attrs[key])
                  for key in ("date_from", "date_to") if attrs.get(key)]
        if len(bounds) == 2 and bounds[0] > bounds[1]:
            raise serializers.ValidationError("开始时间不能晚于结束时间")
        return attrs

    class Meta:
        proto_class = pb.ListInventoryChangesRequest if pb else None


class ListInventoryChangesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InventoryChangeConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListInventoryChangesPayloadSerializer(GatewayPayloadSerializer):
    inventory_changes = ListInventoryChangesResultSerializer(required=False, allow_null=True)  # 按商品、仓库、库位和时间范围查询库存变更首页


class ListInventoryChangesResponseSerializer(GatewayResponseSerializer):
    data = ListInventoryChangesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInventoryChangesResponse if pb else None


# endregion

# region 按快照编号查询库存快照


class InventorySnapshotSerializer(proto_serializers.ProtoSerializer):
    snapshot_id = serializers.CharField(required=False, allow_null=True)  # 快照编号
    job_user_id = serializers.CharField(required=False, allow_null=True)  # 任务用户编号
    job_account_id = serializers.CharField(required=False, allow_null=True)  # 任务账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    notification_email = serializers.CharField(required=False, allow_null=True)  # 通知邮箱
    email_error = serializers.CharField(required=False, allow_null=True)  # 邮件错误
    post_url = serializers.CharField(required=False, allow_null=True)  # 回调地址
    post_error = serializers.CharField(required=False, allow_null=True)  # 回调错误
    post_url_pre_check = serializers.BooleanField(required=False, allow_null=True)  # 是否预检
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    error = serializers.CharField(required=False, allow_null=True)  # 错误
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    enqueued_at = serializers.CharField(required=False, allow_null=True)  # 入队时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    snapshot_url = serializers.CharField(required=False, allow_null=True)  # 快照地址
    snapshot_expiration = serializers.CharField(required=False, allow_null=True)  # 过期时间
    new_format = serializers.BooleanField(required=False, allow_null=True)  # 是否新格式


class GetInventorySnapshotRequestSerializer(proto_serializers.ProtoSerializer):
    snapshot_id = serializers.CharField(required=False, allow_null=True)  # 快照编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetInventorySnapshotRequest if pb else None


class GetInventorySnapshotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InventorySnapshotSerializer(required=False, allow_null=True)  # 业务数据
    snapshot = InventorySnapshotSerializer(required=False, allow_null=True)  # 官方快照对象


class GetInventorySnapshotPayloadSerializer(GatewayPayloadSerializer):
    inventory_snapshot = GetInventorySnapshotResultSerializer(required=False, allow_null=True)  # 按快照编号查询库存快照


class GetInventorySnapshotResponseSerializer(GatewayResponseSerializer):
    data = GetInventorySnapshotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetInventorySnapshotResponse if pb else None


# endregion

# region 按仓库、客户和状态查询库存快照首页


class InventorySnapshotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = InventorySnapshotSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class InventorySnapshotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = InventorySnapshotEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListInventorySnapshotsRequestSerializer(proto_serializers.ProtoSerializer):
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    status = serializers.CharField(required=False, allow_null=True)  # 状态筛选
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListInventorySnapshotsRequest if pb else None


class ListInventorySnapshotsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InventorySnapshotConnectionSerializer(required=False, allow_null=True)  # 业务数据
    snapshots = InventorySnapshotConnectionSerializer(required=False, allow_null=True)  # 快照分页


class ListInventorySnapshotsPayloadSerializer(GatewayPayloadSerializer):
    inventory_snapshots = ListInventorySnapshotsResultSerializer(required=False, allow_null=True)  # 按仓库、客户和状态查询库存快照首页


class ListInventorySnapshotsResponseSerializer(GatewayResponseSerializer):
    data = ListInventorySnapshotsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInventorySnapshotsResponse if pb else None


# endregion


# region 根据商品和库位筛选库存关联记录首页


class DetailedItemLocationSerializer(ItemLocationSerializer):
    location = CatalogLocationSerializer(required=False, allow_null=True)  # 库位
    product = ProductSerializer(required=False, allow_null=True)  # 商品
    warehouse_product = WarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class DetailedItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = DetailedItemLocationSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class DetailedItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = DetailedItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListItemLocationsRequestSerializer(proto_serializers.ProtoSerializer):
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    sku = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 商品编码
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    location_name = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 库位名
    location_name_prefix = serializers.CharField(required=False, allow_null=True)  # 库位名前缀
    has_inventory = serializers.BooleanField(required=False, allow_null=True)  # 是否有库存
    location_type_id = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 库位类型编号
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    created_from = serializers.CharField(required=False, allow_null=True)  # 创建起始时间
    created_to = serializers.CharField(required=False, allow_null=True)  # 创建结束时间
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新结束时间
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("created", "updated"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListItemLocationsRequest if pb else None


class LinkedLicensePlateSerializer(LicensePlateNumberSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单


class LinkedLicensePlateEdgeSerializer(LicensePlateNumberEdgeSerializer):
    node = LinkedLicensePlateSerializer(required=False, allow_null=True)  # 关联对象


class LinkedLicensePlateConnectionSerializer(LicensePlateNumberConnectionSerializer):
    edges = LinkedLicensePlateEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LinkedWarehouseProductSerializer(WarehouseProductSerializer):
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = ProductSerializer(required=False, allow_null=True)  # 商品


class InventoryItemLocationSerializer(DetailedItemLocationSerializer):
    expiration_lot = ExpirationLotSerializer(required=False, allow_null=True)  # 效期批次
    lpns = LinkedLicensePlateConnectionSerializer(required=False, allow_null=True)  # 容器码列表
    warehouse_product = LinkedWarehouseProductSerializer(required=False, allow_null=True)  # 仓库商品


class InventoryItemLocationEdgeSerializer(DetailedItemLocationEdgeSerializer):
    node = InventoryItemLocationSerializer(required=False, allow_null=True)  # 记录


class InventoryItemLocationConnectionSerializer(DetailedItemLocationConnectionSerializer):
    edges = InventoryItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListItemLocationsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = InventoryItemLocationConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListItemLocationsPayloadSerializer(GatewayPayloadSerializer):
    item_locations = ListItemLocationsResultSerializer(required=False, allow_null=True)  # 根据商品和库位筛选库存关联记录首页


class ListItemLocationsResponseSerializer(GatewayResponseSerializer):
    data = ListItemLocationsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListItemLocationsResponse if pb else None


# endregion

# region 按公开编号或名称查询库位


class DetailedLocationSerializer(CatalogLocationSerializer):
    expiration_lots = ExpirationLotConnectionSerializer(required=False, allow_null=True)  # 有效期批次


class GetLocationRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    name = serializers.CharField(required=False, allow_null=True)  # 库位名称
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetLocationRequest if pb else None


class GetLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = DetailedLocationSerializer(required=False, allow_null=True)  # 业务数据


class GetLocationPayloadSerializer(GatewayPayloadSerializer):
    location = GetLocationResultSerializer(required=False, allow_null=True)  # 按公开编号或名称查询库位


class GetLocationResponseSerializer(GatewayResponseSerializer):
    data = GetLocationPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetLocationResponse if pb else None


# endregion

# region 按库位编号、仓库、商品、名称、类型及可用状态查询库位首页


class DetailedLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = DetailedLocationSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class DetailedLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = DetailedLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListLocationsRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 库位编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    name = serializers.CharField(required=False, allow_null=True)  # 库位名
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    location_type_id = serializers.CharField(required=False, allow_null=True)  # 库位类型编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListLocationsRequest if pb else None


class ListLocationsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = DetailedLocationConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListLocationsPayloadSerializer(GatewayPayloadSerializer):
    locations = ListLocationsResultSerializer(required=False, allow_null=True)  # 按库位编号、仓库、商品、名称、类型及可用状态查询库位首页


class ListLocationsResponseSerializer(GatewayResponseSerializer):
    data = ListLocationsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListLocationsResponse if pb else None


# endregion

# region 查询供应商首页及地址


class VendorEdgeSerializer(proto_serializers.ProtoSerializer):
    node = VendorSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class VendorConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = VendorEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListVendorsRequestSerializer(proto_serializers.ProtoSerializer):
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListVendorsRequest if pb else None


class ListVendorsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = VendorConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListVendorsPayloadSerializer(GatewayPayloadSerializer):
    vendors = ListVendorsResultSerializer(required=False, allow_null=True)  # 查询供应商首页及地址


class ListVendorsResponseSerializer(GatewayResponseSerializer):
    data = ListVendorsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListVendorsResponse if pb else None


# endregion


# region 按仓库、商品、客户及变更时间查询仓库商品首页


class WarehouseProductDetailSerializer(WarehouseProductSerializer):
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = ProductSerializer(required=False, allow_null=True)  # 商品


class WarehouseProductDetailEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WarehouseProductDetailSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class WarehouseProductDetailConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WarehouseProductDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListWarehouseProductsRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 编号列表
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    created_from = serializers.CharField(required=False, allow_null=True)  # 创建时间下限
    created_to = serializers.CharField(required=False, allow_null=True)  # 创建时间上限
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新时间下限
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新时间上限
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("created", "updated"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListWarehouseProductsRequest if pb else None


class ProductStockLocationSerializer(ItemLocationSerializer):
    product = ProductSerializer(required=False, allow_null=True)  # 商品


class ProductStockLocationEdgeSerializer(ItemLocationEdgeSerializer):
    node = ProductStockLocationSerializer(required=False, allow_null=True)  # 关联对象


class ProductStockLocationConnectionSerializer(ItemLocationConnectionSerializer):
    edges = ProductStockLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class StockedProductSerializer(WarehouseProductDetailSerializer):
    locations = ProductStockLocationConnectionSerializer(required=False, allow_null=True)  # 库位列表


class StockedProductEdgeSerializer(WarehouseProductDetailEdgeSerializer):
    node = StockedProductSerializer(required=False, allow_null=True)  # 记录


class StockedProductConnectionSerializer(WarehouseProductDetailConnectionSerializer):
    edges = StockedProductEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListWarehouseProductsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = StockedProductConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListWarehouseProductsPayloadSerializer(GatewayPayloadSerializer):
    warehouse_products = ListWarehouseProductsResultSerializer(required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页


class ListWarehouseProductsResponseSerializer(GatewayResponseSerializer):
    data = ListWarehouseProductsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListWarehouseProductsResponse if pb else None


# endregion


# region 取消生成中的库存快照


class InventoryAbortSnapshotInputSerializer(MutationInput):
    snapshot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 快照编号
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 取消原因

    mandatory = ["snapshot_id"]


class AbortInventorySnapshotRequestSerializer(MutationInput):
    data = InventoryAbortSnapshotInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AbortInventorySnapshotRequest if pb else None


class AbortInventorySnapshotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    snapshot = InventorySnapshotSerializer(required=False, allow_null=True)  # 写入结果


class AbortInventorySnapshotPayloadSerializer(GatewayPayloadSerializer):
    inventory_abort_snapshot = AbortInventorySnapshotResultSerializer(required=False, allow_null=True)  # 取消生成中的库存快照


class AbortInventorySnapshotResponseSerializer(GatewayResponseSerializer):
    data = AbortInventorySnapshotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AbortInventorySnapshotResponse if pb else None


# endregion

# region 提交库存快照生成任务


class InventoryGenerateSnapshotInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    notification_email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 通知邮箱
    post_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 回调地址
    post_url_pre_check = serializers.BooleanField(required=False, allow_null=True)  # 回调预检
    new_format = serializers.BooleanField(required=False, allow_null=True)  # 新版格式
    updated_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 更新时间下限
    has_inventory = serializers.BooleanField(required=False, allow_null=True)  # 是否有库存

    mandatory = []
    formats = {"updated_from":"ISODateTime"}


class GenerateInventorySnapshotRequestSerializer(MutationInput):
    data = InventoryGenerateSnapshotInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.GenerateInventorySnapshotRequest if pb else None


class GenerateInventorySnapshotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    snapshot = InventorySnapshotSerializer(required=False, allow_null=True)  # 写入结果


class GenerateInventorySnapshotPayloadSerializer(GatewayPayloadSerializer):
    inventory_generate_snapshot = GenerateInventorySnapshotResultSerializer(required=False, allow_null=True)  # 提交库存快照生成任务


class GenerateInventorySnapshotResponseSerializer(GatewayResponseSerializer):
    data = GenerateInventorySnapshotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GenerateInventorySnapshotResponse if pb else None


# endregion

# region 按商品编码创建批次


class CreateLotInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次名称
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    expires_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 到期时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用

    mandatory = ["name","sku"]
    formats = {"expires_at":"ISODateTime"}


class CreateLotRequestSerializer(MutationInput):
    data = CreateLotInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateLotRequest if pb else None


class LotWithPurchasesSerializer(ExpirationLotSerializer):
    purchase_orders = LotPurchaseConnectionSerializer(required=False, allow_null=True)  # 采购单


class CreateLotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    lot = LotWithPurchasesSerializer(required=False, allow_null=True)  # 写入结果


class CreateLotPayloadSerializer(GatewayPayloadSerializer):
    lot_create = CreateLotResultSerializer(required=False, allow_null=True)  # 按商品编码创建批次


class CreateLotResponseSerializer(GatewayResponseSerializer):
    data = CreateLotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateLotResponse if pb else None


# endregion

# region 按公开编号删除批次


class DeleteLotInputSerializer(MutationInput):
    lot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次编号

    mandatory = ["lot_id"]


class DeleteLotRequestSerializer(MutationInput):
    data = DeleteLotInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteLotRequest if pb else None


class DeleteLotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    lot = LotWithPurchasesSerializer(required=False, allow_null=True)  # 写入结果


class DeleteLotPayloadSerializer(GatewayPayloadSerializer):
    lot_delete = DeleteLotResultSerializer(required=False, allow_null=True)  # 按公开编号删除批次


class DeleteLotResponseSerializer(GatewayResponseSerializer):
    data = DeleteLotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteLotResponse if pb else None


# endregion

# region 按公开编号更新批次


class UpdateLotInputSerializer(MutationInput):
    lot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次名称
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 上游忽略该值
    expires_at = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 到期时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用

    mandatory = ["lot_id"]
    formats = {"expires_at":"ISODateTime"}


class UpdateLotRequestSerializer(MutationInput):
    data = UpdateLotInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateLotRequest if pb else None


class UpdateLotResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    lot = LotWithPurchasesSerializer(required=False, allow_null=True)  # 写入结果


class UpdateLotPayloadSerializer(GatewayPayloadSerializer):
    lot_update = UpdateLotResultSerializer(required=False, allow_null=True)  # 按公开编号更新批次


class UpdateLotResponseSerializer(GatewayResponseSerializer):
    data = UpdateLotPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateLotResponse if pb else None


# endregion

# region 批量更新批次启用状态


class UpdateLotsInputSerializer(MutationInput):
    lots_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 批次编号
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用

    mandatory = ["lots_ids"]


class UpdateLotsRequestSerializer(MutationInput):
    data = UpdateLotsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateLotsRequest if pb else None


class UpdateLotsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class UpdateLotsPayloadSerializer(GatewayPayloadSerializer):
    lots_update = UpdateLotsResultSerializer(required=False, allow_null=True)  # 批量更新批次启用状态


class UpdateLotsResponseSerializer(GatewayResponseSerializer):
    data = UpdateLotsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateLotsResponse if pb else None


# endregion

# region 为供应商关联商品


class AddProductToVendorInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    manufacturer_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 制造商编码
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格

    mandatory = ["vendor_id","sku"]


class AddVendorProductRequestSerializer(MutationInput):
    data = AddProductToVendorInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddVendorProductRequest if pb else None


class AddVendorProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class AddVendorProductPayloadSerializer(GatewayPayloadSerializer):
    vendor_add_product = AddVendorProductResultSerializer(required=False, allow_null=True)  # 为供应商关联商品


class AddVendorProductResponseSerializer(GatewayResponseSerializer):
    data = AddVendorProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddVendorProductResponse if pb else None


# endregion


# region 创建供应商


class CreateVendorInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮箱
    account_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 账户号码
    address = AddressInputSerializer(required=False, allow_null=True)  # 地址
    currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 币种
    internal_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 内部备注
    default_po_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 采购备注
    logo = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 标志
    partner_vendor_id = serializers.IntegerField(required=False, allow_null=True)  # 外部供应商编号

    mandatory = ["name","email"]


class CreateVendorRequestSerializer(MutationInput):
    data = CreateVendorInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateVendorRequest if pb else None


class CreateVendorResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    vendor = VendorSerializer(required=False, allow_null=True)  # 写入结果


class CreateVendorPayloadSerializer(GatewayPayloadSerializer):
    vendor_create = CreateVendorResultSerializer(required=False, allow_null=True)  # 创建供应商


class CreateVendorResponseSerializer(GatewayResponseSerializer):
    data = CreateVendorPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateVendorResponse if pb else None


# endregion

# region 按编号删除供应商


class DeleteVendorInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号

    mandatory = ["vendor_id"]


class DeleteVendorRequestSerializer(MutationInput):
    data = DeleteVendorInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteVendorRequest if pb else None


class DeleteVendorResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class DeleteVendorPayloadSerializer(GatewayPayloadSerializer):
    vendor_delete = DeleteVendorResultSerializer(required=False, allow_null=True)  # 按编号删除供应商


class DeleteVendorResponseSerializer(GatewayResponseSerializer):
    data = DeleteVendorPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteVendorResponse if pb else None


# endregion

# region 解除供应商和商品关联


class RemoveProductFromVendorInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码

    mandatory = ["vendor_id","sku"]


class RemoveVendorProductRequestSerializer(MutationInput):
    data = RemoveProductFromVendorInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveVendorProductRequest if pb else None


class RemoveVendorProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class RemoveVendorProductPayloadSerializer(GatewayPayloadSerializer):
    vendor_remove_product = RemoveVendorProductResultSerializer(required=False, allow_null=True)  # 解除供应商和商品关联


class RemoveVendorProductResponseSerializer(GatewayResponseSerializer):
    data = RemoveVendorProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.RemoveVendorProductResponse if pb else None


# endregion


class StockLocationDetailSerializer(ItemLocationSerializer):
    location = CatalogLocationSerializer(required=False, allow_null=True)  # 库位
    expiration_lot = ExpirationLotSerializer(required=False, allow_null=True)  # 效期批次
    lpns = LinkedLicensePlateConnectionSerializer(required=False, allow_null=True)  # 容器码列表
    product = ProductSerializer(required=False, allow_null=True)  # 商品


class StockLocationDetailEdgeSerializer(ItemLocationEdgeSerializer):
    node = StockLocationDetailSerializer(required=False, allow_null=True)  # 关联对象


class StockLocationDetailConnectionSerializer(ItemLocationConnectionSerializer):
    edges = StockLocationDetailEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ProductWithLocationsSerializer(WarehouseProductDetailSerializer):
    locations = StockLocationDetailConnectionSerializer(required=False, allow_null=True)  # 库位列表


# region 库存同步明细状态


class InventorySyncItemStatusSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 明细编号
    row = serializers.IntegerField(required=False, allow_null=True)  # 源文件行号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    action = serializers.CharField(required=False, allow_null=True)  # 库存操作
    reason = serializers.CharField(required=False, allow_null=True)  # 操作原因
    location = serializers.CharField(required=False, allow_null=True)  # 库位
    status = serializers.CharField(required=False, allow_null=True)  # 处理状态
    error = serializers.CharField(required=False, allow_null=True)  # 错误信息
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class InventorySyncItemStatusEdgeSerializer(proto_serializers.ProtoSerializer):
    node = InventorySyncItemStatusSerializer(required=False, allow_null=True)  # 同步明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 明细游标


class InventorySyncItemStatusPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = InventorySyncItemStatusEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页明细


class ListInventorySyncItemsStatusRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 同步任务编号
    status = serializers.CharField(required=False, allow_null=True)  # 逗号组合或感叹号排除的状态表达式
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """同步明细查询要求提供任务公开编号。"""
        if not attrs.get("id"):
            raise serializers.ValidationError({"id": "请提供同步任务编号"})
        return attrs

    class Meta:
        proto_class = pb.ListInventorySyncItemsStatusRequest if pb else None


class ListInventorySyncItemsStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = InventorySyncItemStatusPageSerializer(required=False, allow_null=True)  # 同步明细当前页


class ListInventorySyncItemsStatusPayloadSerializer(GatewayPayloadSerializer):
    inventory_sync_items_status = ListInventorySyncItemsStatusResultSerializer(required=False, allow_null=True)  # 查询根节点


class ListInventorySyncItemsStatusResponseSerializer(GatewayResponseSerializer):
    data = ListInventorySyncItemsStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInventorySyncItemsStatusResponse if pb else None

# endregion


# region 同步任务状态单查


class InventorySyncStatusSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 任务编号
    url = serializers.CharField(required=False, allow_null=True)  # 源文件地址
    user_id = serializers.CharField(required=False, allow_null=True)  # 操作用户编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 总行数
    status = serializers.CharField(required=False, allow_null=True)  # 同步状态
    error = serializers.CharField(required=False, allow_null=True)  # 任务错误
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    success_count = serializers.IntegerField(required=False, allow_null=True)  # 成功数量
    error_count = serializers.IntegerField(required=False, allow_null=True)  # 失败数量
    finished_count = serializers.IntegerField(required=False, allow_null=True)  # 完成数量


class GetInventorySyncStatusRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 任务编号，官方允许省略
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetInventorySyncStatusRequest if pb else None


class GetInventorySyncStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = InventorySyncStatusSerializer(required=False, allow_null=True)  # 同步任务状态


class GetInventorySyncStatusPayloadSerializer(GatewayPayloadSerializer):
    inventory_sync_status = GetInventorySyncStatusResultSerializer(required=False, allow_null=True)  # 查询根节点


class GetInventorySyncStatusResponseSerializer(GatewayResponseSerializer):
    data = GetInventorySyncStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetInventorySyncStatusResponse if pb else None

# endregion


# region 同步任务状态列查
class InventorySyncStatusEdgeSerializer(proto_serializers.ProtoSerializer):
    node = InventorySyncStatusSerializer(required=False, allow_null=True)  # 同步任务
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前任务游标


class InventorySyncStatusPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = InventorySyncStatusEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页任务


class ListInventorySyncStatusesRequestSerializer(proto_serializers.ProtoSerializer):
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户公开编号
    status = serializers.CharField(required=False, allow_null=True)  # 逗号组合及感叹号排除表达式
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListInventorySyncStatusesRequest if pb else None


class ListInventorySyncStatusesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = InventorySyncStatusPageSerializer(required=False, allow_null=True)  # 当前页


class ListInventorySyncStatusesPayloadSerializer(GatewayPayloadSerializer):
    inventory_sync_statuses = ListInventorySyncStatusesResultSerializer(required=False, allow_null=True)  # 查询根节点


class ListInventorySyncStatusesResponseSerializer(GatewayResponseSerializer):
    data = ListInventorySyncStatusesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListInventorySyncStatusesResponse if pb else None

# endregion


# region 库存写入共用输入
class UpdateInventoryInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 库存数量，保留零
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库存变更原因
    location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标库位编号
    lpn_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标物流容器编号
    mandatory = ("sku", "warehouse_id", "quantity")

    def validate(self, attrs):
        """库存写入必须选择库位或物流容器。"""
        attrs = super().validate(attrs)
        if not (attrs.get("location_id") or attrs.get("lpn_id")):
            raise serializers.ValidationError("请提供 location_id 或 lpn_id")
        return attrs


class ReplaceInventoryInputSerializer(UpdateInventoryInputSerializer):
    includes_non_sellable = serializers.BooleanField(required=False, allow_null=True)  # 是否包含不可销售库存


class InventorySyncInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库存文件地址
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    mandatory = ("url", "warehouse_id")
    formats = {"url": "URL"}


class AbortInventorySyncInputSerializer(MutationInput):
    sync_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 同步任务编号
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 中止原因
    mandatory = ("sync_id",)


class TransferInventoryInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 同一仓库编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 转移数量
    location_from_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 来源库位编号
    location_to_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标库位编号
    lpn_from_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 来源物流容器编号
    lpn_to_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标物流容器编号
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 转移原因
    mandatory = ("sku", "warehouse_id", "quantity")

    def validate(self, attrs):
        """转移必须同时指定来源和目标库位或物流容器。"""
        attrs = super().validate(attrs)
        if not (attrs.get("location_from_id") or attrs.get("lpn_from_id")):
            raise serializers.ValidationError("请提供库存转移来源")
        if not (attrs.get("location_to_id") or attrs.get("lpn_to_id")):
            raise serializers.ValidationError("请提供库存转移目标")
        return attrs


class DeleteItemLocationInputSerializer(MutationInput):
    ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 待删除商品库位关联编号
    mandatory = ("ids",)

# endregion


# region 向库位或物流容器增加库存
class AddInventoryRequestSerializer(MutationInput):
    data = UpdateInventoryInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddInventoryRequest if pb else None


class AddInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 仓库商品及完整关联


class AddInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_add = AddInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AddInventoryResponseSerializer(GatewayResponseSerializer):
    data = AddInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AddInventoryResponse if pb else None

# endregion


# region 从库位或物流容器移除库存
class RemoveInventoryRequestSerializer(MutationInput):
    data = UpdateInventoryInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveInventoryRequest if pb else None


class RemoveInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 仓库商品及完整关联


class RemoveInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_remove = RemoveInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class RemoveInventoryResponseSerializer(GatewayResponseSerializer):
    data = RemoveInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.RemoveInventoryResponse if pb else None

# endregion


# region 替换库位或物流容器的库存数量
class ReplaceInventoryRequestSerializer(MutationInput):
    data = ReplaceInventoryInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.ReplaceInventoryRequest if pb else None


class ReplaceInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 仓库商品及完整关联


class ReplaceInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_replace = ReplaceInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class ReplaceInventoryResponseSerializer(GatewayResponseSerializer):
    data = ReplaceInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.ReplaceInventoryResponse if pb else None

# endregion


# region 扣减库位或物流容器库存
class SubtractInventoryRequestSerializer(MutationInput):
    data = UpdateInventoryInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.SubtractInventoryRequest if pb else None


class SubtractInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 仓库商品及完整关联


class SubtractInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_subtract = SubtractInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class SubtractInventoryResponseSerializer(GatewayResponseSerializer):
    data = SubtractInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.SubtractInventoryResponse if pb else None

# endregion


# region 从文件地址启动后台库存同步
class SyncInventoryRequestSerializer(MutationInput):
    data = InventorySyncInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.SyncInventoryRequest if pb else None


class SyncInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    sync_id = serializers.CharField(required=False, allow_null=True)  # 同步任务编号


class SyncInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_sync = SyncInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class SyncInventoryResponseSerializer(GatewayResponseSerializer):
    data = SyncInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.SyncInventoryResponse if pb else None

# endregion


# region 中止待处理或执行中的库存同步
class AbortInventorySyncRequestSerializer(MutationInput):
    data = AbortInventorySyncInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AbortInventorySyncRequest if pb else None


class AbortInventorySyncResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    sync = InventorySyncStatusSerializer(required=False, allow_null=True)  # 中止后的同步任务


class AbortInventorySyncPayloadSerializer(GatewayPayloadSerializer):
    inventory_sync_abort = AbortInventorySyncResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AbortInventorySyncResponseSerializer(GatewayResponseSerializer):
    data = AbortInventorySyncPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AbortInventorySyncResponse if pb else None

# endregion


# region 在同一仓库的库位或物流容器间转移库存
class TransferInventoryRequestSerializer(MutationInput):
    data = TransferInventoryInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.TransferInventoryRequest if pb else None


class TransferInventoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 是否转移成功


class TransferInventoryPayloadSerializer(GatewayPayloadSerializer):
    inventory_transfer = TransferInventoryResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class TransferInventoryResponseSerializer(GatewayResponseSerializer):
    data = TransferInventoryPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.TransferInventoryResponse if pb else None

# endregion


# region 删除库存数量为零的商品库位关联
class DeleteItemLocationsRequestSerializer(MutationInput):
    data = DeleteItemLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteItemLocationsRequest if pb else None


class DeleteItemLocationsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 是否删除成功
    deleted_ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 已删除关联编号


class DeleteItemLocationsPayloadSerializer(GatewayPayloadSerializer):
    item_location_delete = DeleteItemLocationsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class DeleteItemLocationsResponseSerializer(GatewayResponseSerializer):
    data = DeleteItemLocationsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.DeleteItemLocationsResponse if pb else None

# endregion


class LocationDimensionsInputSerializer(MutationInput):
    weight = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 重量，官方为字符串
    height = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 高度
    width = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 宽度
    length = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 长度


class CreateLocationInputSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位名称
    zone = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库区
    location_type_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位类型编号
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 是否可拣
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 是否可销售
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = LocationDimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    temperature = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 温度
    mandatory = ("warehouse_id", "name", "zone")


class DeleteLocationInputSerializer(MutationInput):
    location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位编号
    mandatory = ("location_id",)


class UpdateLocationInputSerializer(CreateLocationInputSerializer):
    warehouse_id = None  # 更新接口不接受仓库编号
    name = None  # 更新接口不接受名称
    staging = None  # 更新接口不接受暂存区标志
    location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 待更新库位编号
    mandatory = ("location_id",)


class AssignLotToLocationInputSerializer(MutationInput):
    lot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次编号
    location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位编号
    mandatory = ("lot_id", "location_id")


# region 创建仓库库位
class CreateLocationRequestSerializer(MutationInput):
    data = CreateLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateLocationRequest if pb else None


class CreateLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    location = DetailedLocationSerializer(required=False, allow_null=True)  # 完整库位及有限关联


class CreateLocationPayloadSerializer(GatewayPayloadSerializer):
    location_create = CreateLocationResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateLocationResponseSerializer(GatewayResponseSerializer):
    data = CreateLocationPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateLocationResponse if pb else None

# endregion


# region 删除未存放商品的库位
class DeleteLocationRequestSerializer(MutationInput):
    data = DeleteLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteLocationRequest if pb else None


class DeleteLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度


class DeleteLocationPayloadSerializer(GatewayPayloadSerializer):
    location_delete = DeleteLocationResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class DeleteLocationResponseSerializer(GatewayResponseSerializer):
    data = DeleteLocationPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.DeleteLocationResponse if pb else None

# endregion


# region 更新库位属性与尺寸
class UpdateLocationRequestSerializer(MutationInput):
    data = UpdateLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateLocationRequest if pb else None


class UpdateLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    location = DetailedLocationSerializer(required=False, allow_null=True)  # 完整库位及有限关联


class UpdateLocationPayloadSerializer(GatewayPayloadSerializer):
    location_update = UpdateLocationResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class UpdateLocationResponseSerializer(GatewayResponseSerializer):
    data = UpdateLocationPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.UpdateLocationResponse if pb else None

# endregion


# region 将批次分配给库位
class AssignLotToLocationRequestSerializer(MutationInput):
    data = AssignLotToLocationInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AssignLotToLocationRequest if pb else None


class AssignLotToLocationResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 仓库商品及有限关联


class AssignLotToLocationPayloadSerializer(GatewayPayloadSerializer):
    lot_assign_to_location = AssignLotToLocationResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AssignLotToLocationResponseSerializer(GatewayResponseSerializer):
    data = AssignLotToLocationPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AssignLotToLocationResponse if pb else None

# endregion


# region 批量创建库位

class LocationNameSegmentInputSerializer(MutationInput):
    literal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 固定命名段
    values = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 显式命名段值列表
    locals()['from'] = serializers.IntegerField(required=False, allow_null=True)  # 区间起始值（含）
    to = serializers.IntegerField(required=False, allow_null=True)  # 区间终止值（含）
    step = serializers.IntegerField(required=False, allow_null=True)  # 区间步长
    padding = serializers.IntegerField(required=False, allow_null=True)  # 数字补零位数
    mandatory = ()

    def validate(self, attrs):
        """固定值、显式值列表、数值区间三种命名段互斥。"""
        attrs = super().validate(attrs)
        literal = attrs.get('literal') is not None
        values = attrs.get('values') is not None
        ranged = attrs.get('from') is not None or attrs.get('to') is not None
        if sum((literal, values, ranged)) != 1:
            raise serializers.ValidationError('命名段必须且只能选择 literal、values 或 from/to')
        if values and not attrs['values']:
            raise serializers.ValidationError({'values': '命名段值列表不能为空'})
        if ranged:
            if attrs.get('from') is None or attrs.get('to') is None:
                raise serializers.ValidationError('数值区间必须同时提供 from 和 to')
            step = attrs['step'] if attrs.get('step') is not None else 1
            if step == 0 or (attrs['to'] - attrs['from']) * step < 0:
                raise serializers.ValidationError({'step': '步长不能为 0，且须与区间方向一致'})
            if attrs.get('padding') is not None and attrs['padding'] < 0:
                raise serializers.ValidationError({'padding': '填充位数不能为负数'})
        return attrs


class BulkCreateLocationsDimensionsInputSerializer(MutationInput):
    weight = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 重量，官方为字符串
    height = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 高度
    width = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 宽度
    length = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 长度
    mandatory = ()


class CreateLocationsBulkInputSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    zone = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 分区
    location_type_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位类型编号
    location_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位类型
    segments = LocationNameSegmentInputSerializer(many=True, required=False, allow_null=True)  # 库位命名段列表
    names = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 库位名称列表
    separator = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 命名段连接符
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = BulkCreateLocationsDimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    temperature = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 温度
    mandatory = ('warehouse_id',)

    def validate(self, attrs):
        """校验二选一命名来源、位置类型互斥及 1300 个名称的官方上限。"""
        attrs = super().validate(attrs)
        if attrs.get('location_type_id') is not None and attrs.get('location_type') is not None:
            raise serializers.ValidationError('location_type_id 与 location_type 不能同时提供')
        names = attrs.get('names')
        segments = attrs.get('segments')
        if (names is not None) == (segments is not None):
            raise serializers.ValidationError('必须且只能提供 names 或 segments')
        if names is not None:
            if not 1 <= len(names) <= 1300 or len(set(names)) != len(names):
                raise serializers.ValidationError({'names': '须包含 1 至 1300 个互不重复的名称'})
            if any(not name.strip() for name in names):
                raise serializers.ValidationError({'names': '库位名称不能为空'})
        else:
            if not segments:
                raise serializers.ValidationError({'segments': '至少需要一个命名段'})
            count = 1
            for segment in segments:
                if segment.get('literal') is not None:
                    size = 1
                elif segment.get('values') is not None:
                    size = len(segment['values'])
                else:
                    step = segment['step'] if segment.get('step') is not None else 1
                    size = abs(segment['to'] - segment['from']) // abs(step) + 1
                count *= size
                if count > 1300:
                    raise serializers.ValidationError({'segments': '组合后名称数量不能超过 1300'})
            if count < 1:
                raise serializers.ValidationError({'segments': '组合后至少需要一个名称'})
        return attrs


class BulkCreateLocationsRequestSerializer(MutationInput):
    data = CreateLocationsBulkInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.BulkCreateLocationsRequest if pb else None


class BulkCreateLocationsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    created_count = serializers.IntegerField(required=False, allow_null=True)  # 本次创建的库位数量
    skipped_count = serializers.IntegerField(required=False, allow_null=True)  # 跳过的已有库位数量
    skipped_names = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 跳过的库位名称列表


class BulkCreateLocationsPayloadSerializer(GatewayPayloadSerializer):
    location_bulk_create = BulkCreateLocationsResultSerializer(required=False, allow_null=True)  # 批量创建库位


class BulkCreateLocationsResponseSerializer(GatewayResponseSerializer):
    data = BulkCreateLocationsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.BulkCreateLocationsResponse if pb else None

# endregion
