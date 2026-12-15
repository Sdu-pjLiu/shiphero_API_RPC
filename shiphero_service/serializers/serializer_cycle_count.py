from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""盘点任务的强类型输入和响应。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    Int64Field,
    PageInfoSerializer,
    pb,
)


class CycleCountProgressSerializer(proto_serializers.ProtoSerializer):
    total = serializers.IntegerField(required=False, allow_null=True)  # 待盘总数
    counted = serializers.IntegerField(required=False, allow_null=True)  # 已盘数量


class CycleCountBatchSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 任务编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 盘点名称
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    count_type = serializers.CharField(required=False, allow_null=True)  # 盘点类型
    queue_status = serializers.CharField(required=False, allow_null=True)  # 队列状态
    status = serializers.CharField(required=False, allow_null=True)  # 盘点状态
    progress = serializers.IntegerField(required=False, allow_null=True)  # 进度百分比
    counted = serializers.IntegerField(required=False, allow_null=True)  # 已盘数量
    uncounted = serializers.IntegerField(required=False, allow_null=True)  # 未盘数量
    due_date = serializers.CharField(required=False, allow_null=True)  # 到期时间
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间
    ended_at = serializers.CharField(required=False, allow_null=True)  # 结束时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    locations = CycleCountProgressSerializer(required=False, allow_null=True)  # 库位盘点进度
    skus = CycleCountProgressSerializer(required=False, allow_null=True)  # 商品盘点进度


class ItemFilterInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    location = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位名称
    mandatory = ("sku", "location")


class ExclusionFiltersInputSerializer(MutationInput):
    exclusion_parameters = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 排除条件名称
    exclude_location_type_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 排除库位类型编号
    last_n_days = serializers.IntegerField(required=False, allow_null=True)  # 排除近期已盘天数


# region 按商品创建盘点任务
class CreateItemsCycleCountInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 盘点名称
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    due_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 到期时间
    sort_by = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 任务排序方式
    max_items = serializers.IntegerField(required=False, allow_null=True)  # 最大商品数
    assigned_user_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 分配用户编号
    skus = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 指定商品编码
    item_filters = ItemFilterInputSerializer(many=True, required=False, allow_null=True)  # 商品和库位配对条件，一层数组
    client_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 客户编号
    vendor_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 供应商编号
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 商品标签
    exclusion_filters = ExclusionFiltersInputSerializer(required=False, allow_null=True)  # 排除条件
    mandatory = ("name", "warehouse_id")
    formats = {"due_date": "ISODateTime"}
    choices = {"sort_by": ("QUANTITY_ASC", "QUANTITY_DESC", "LOCATION_NAME_ASC", "LOCATION_NAME_DESC", "LAST_COUNTED_ASC", "LAST_COUNTED_DESC", "ITEM_NAME_ASC", "ITEM_NAME_DESC")}

    def validate(self, attrs):
        """商品编码列表与商品库位配对条件互斥。"""
        attrs = super().validate(attrs)
        if attrs.get("skus") is not None and attrs.get("item_filters") is not None:
            raise serializers.ValidationError("skus 与 item_filters 不能同时提供")
        return attrs

# endregion


# region 按商品和筛选条件异步创建盘点任务
class CreateItemsCycleCountRequestSerializer(MutationInput):
    data = CreateItemsCycleCountInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateItemsCycleCountRequest if pb else None


class CreateItemsCycleCountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    cycle_count = CycleCountBatchSerializer(required=False, allow_null=True)  # 新建盘点任务及进度


class CreateItemsCycleCountPayloadSerializer(GatewayPayloadSerializer):
    cycle_count_items_create = CreateItemsCycleCountResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateItemsCycleCountResponseSerializer(GatewayResponseSerializer):
    data = CreateItemsCycleCountPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateItemsCycleCountResponse if pb else None

# endregion


class CreateLocationsCycleCountInputSerializer(CreateItemsCycleCountInputSerializer):
    skus = None  # 库位盘点不接受商品编码列表
    item_filters = None  # 库位盘点不接受商品库位配对条件
    vendor_ids = None  # 库位盘点不接受供应商条件
    tags = None  # 库位盘点不接受标签条件
    prefixes = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 库位名称前缀
    location_type_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 库位类型编号
    choices = {"sort_by": ("QUANTITY_ASC", "QUANTITY_DESC", "LOCATION_NAME_ASC", "LOCATION_NAME_DESC")}


# region 按库位前缀和类型异步创建盘点任务
class CreateLocationsCycleCountRequestSerializer(MutationInput):
    data = CreateLocationsCycleCountInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateLocationsCycleCountRequest if pb else None


class CreateLocationsCycleCountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    cycle_count = CycleCountBatchSerializer(required=False, allow_null=True)  # 盘点任务及进度


class CreateLocationsCycleCountPayloadSerializer(GatewayPayloadSerializer):
    cycle_count_locations_create = CreateLocationsCycleCountResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateLocationsCycleCountResponseSerializer(GatewayResponseSerializer):
    data = CreateLocationsCycleCountPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateLocationsCycleCountResponse if pb else None

# endregion


class CreateRecountCycleCountInputSerializer(CreateItemsCycleCountInputSerializer):
    item_filters = None  # 复盘不接受商品库位配对条件
    exclusion_filters = None  # 复盘只接受排除库位类型编号
    exclude_location_type_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 排除库位类型编号


# region 为之前盘点存在差异的商品异步创建复盘任务
class CreateRecountCycleCountRequestSerializer(MutationInput):
    data = CreateRecountCycleCountInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateRecountCycleCountRequest if pb else None


class CreateRecountCycleCountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    cycle_count = CycleCountBatchSerializer(required=False, allow_null=True)  # 盘点任务及进度


class CreateRecountCycleCountPayloadSerializer(GatewayPayloadSerializer):
    cycle_count_recount_create = CreateRecountCycleCountResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class CreateRecountCycleCountResponseSerializer(GatewayResponseSerializer):
    data = CreateRecountCycleCountPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.CreateRecountCycleCountResponse if pb else None

# endregion


# region 查询指定循环盘点任务

class GetCycleCountRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('id',)

    class Meta:
        proto_class = pb.GetCycleCountRequest if pb else None


class CycleCountProgressTypeSerializer(CycleCountProgressSerializer):
    """复用 CycleCountProgressSerializer 的同构字段。"""


class GetCycleCountCycleCountBatchSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    count_type = serializers.CharField(required=False, allow_null=True)  # 盘点类型
    queue_status = serializers.CharField(required=False, allow_null=True)  # 队列状态
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    progress = serializers.IntegerField(required=False, allow_null=True)  # 进度百分比
    counted = serializers.IntegerField(required=False, allow_null=True)  # 已盘数量
    uncounted = serializers.IntegerField(required=False, allow_null=True)  # 未盘数量
    due_date = serializers.CharField(required=False, allow_null=True)  # 到期时间
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间
    ended_at = serializers.CharField(required=False, allow_null=True)  # 结束时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    locations = CycleCountProgressTypeSerializer(required=False, allow_null=True)  # 库位盘点进度
    skus = CycleCountProgressTypeSerializer(required=False, allow_null=True)  # 商品盘点进度


class GetCycleCountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = GetCycleCountCycleCountBatchSerializer(required=False, allow_null=True)  # 业务数据


class GetCycleCountPayloadSerializer(GatewayPayloadSerializer):
    cycle_count = GetCycleCountResultSerializer(required=False, allow_null=True)  # 查询指定循环盘点任务


class GetCycleCountResponseSerializer(GatewayResponseSerializer):
    data = GetCycleCountPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetCycleCountResponse if pb else None

# endregion


# region 查询循环盘点任务列表

class ListCycleCountsRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    status = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 状态
    count_type = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False, allow_null=True), required=False, allow_null=True)  # 盘点类型
    date_from = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 结束日期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('warehouse_id',)
    formats = {'date_from': 'ISODateTime', 'date_to': 'ISODateTime'}
    choices = {'status': ['uncounted', 'in_progress', 'closed'], 'count_type': ['PRODUCTS', 'LOCATIONS', 'RECOUNT']}

    def validate(self, attrs):
        """校验官方状态值和创建时间范围，保留原始时间字符串。"""
        attrs = super().validate(attrs)
        if attrs.get("date_from") is not None and attrs.get("date_to") is not None:
            lower = serializers.DateTimeField().run_validation(attrs["date_from"])
            upper = serializers.DateTimeField().run_validation(attrs["date_to"])
            if lower > upper:
                raise serializers.ValidationError({"date_to": "结束时间不能早于开始时间"})
        return attrs

    class Meta:
        proto_class = pb.ListCycleCountsRequest if pb else None


class CycleCountBatchEdgeSerializer(proto_serializers.ProtoSerializer):
    node = GetCycleCountCycleCountBatchSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CycleCountBatchConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CycleCountBatchEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class ListCycleCountsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = CycleCountBatchConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListCycleCountsPayloadSerializer(GatewayPayloadSerializer):
    cycle_counts = ListCycleCountsResultSerializer(required=False, allow_null=True)  # 查询循环盘点任务列表


class ListCycleCountsResponseSerializer(GatewayResponseSerializer):
    data = ListCycleCountsPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListCycleCountsResponse if pb else None

# endregion
