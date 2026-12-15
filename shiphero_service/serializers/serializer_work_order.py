from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import CatalogLocationSerializer
from shiphero_service.serializers.serializer_order import Int64Field, PageInfoSerializer, pb


# region 根据整数编号查询工单及其组装信息和费用


class WorkOrderNotesTypeSerializer(proto_serializers.ProtoSerializer):
    note = serializers.CharField(required=False, allow_null=True)  # 备注
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class WorkOrderAssemblyComponentTypeSerializer(proto_serializers.ProtoSerializer):
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    to_pick_quantity = serializers.IntegerField(required=False, allow_null=True)  # 待拣数
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数
    pick_location_id = serializers.CharField(required=False, allow_null=True)  # 拣货库位编号


class WorkOrderAssemblySkuTypeSerializer(proto_serializers.ProtoSerializer):
    to_create_quantity = serializers.IntegerField(required=False, allow_null=True)  # 计划组装数
    created_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已组装数
    receiving_location = CatalogLocationSerializer(required=False, allow_null=True)  # 收货库位
    staging_location = CatalogLocationSerializer(required=False, allow_null=True)  # 暂存库位
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    components = WorkOrderAssemblyComponentTypeSerializer(many=True, required=False, allow_null=True)  # 组件
    items_to_pick = serializers.IntegerField(required=False, allow_null=True)  # 待拣件数
    items_per_kit = serializers.IntegerField(required=False, allow_null=True)  # 每套件数
    lot_name = serializers.CharField(required=False, allow_null=True)  # 批次名称
    lot_expiration_date = serializers.CharField(required=False, allow_null=True)  # 批次到期日


class WorkOrderFeeTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    unit_rate = serializers.CharField(required=False, allow_null=True)  # 费率
    labor_unit = serializers.CharField(required=False, allow_null=True)  # 工时单位
    quantity = serializers.CharField(required=False, allow_null=True)  # 数量
    description = serializers.CharField(required=False, allow_null=True)  # 说明
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class WorkOrderIdentifiableTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库编号
    name = serializers.CharField(required=False, allow_null=True)  # 工单名称
    configuration = serializers.CharField(required=False, allow_null=True)  # 配置
    type = serializers.CharField(required=False, allow_null=True)  # 类型
    scheduled_date = serializers.CharField(required=False, allow_null=True)  # 排期
    requested_date = serializers.CharField(required=False, allow_null=True)  # 请求日期
    started_at = serializers.CharField(required=False, allow_null=True)  # 开始时间
    ended_at = serializers.CharField(required=False, allow_null=True)  # 结束时间
    ready_to_pick_at = serializers.CharField(required=False, allow_null=True)  # 可拣时间
    assembly_in_progress_at = serializers.CharField(required=False, allow_null=True)  # 组装时间
    completed_at = serializers.CharField(required=False, allow_null=True)  # 完成时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    has_special_project = serializers.BooleanField(required=False, allow_null=True)  # 是否含特殊项目
    priority = serializers.CharField(required=False, allow_null=True)  # 优先级
    notes = WorkOrderNotesTypeSerializer(many=True, required=False, allow_null=True)  # 备注
    assembly_sku = WorkOrderAssemblySkuTypeSerializer(required=False, allow_null=True)  # 组装商品
    fees = WorkOrderFeeTypeSerializer(many=True, required=False, allow_null=True)  # 费用


class GetWorkOrderRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.IntegerField(required=False, allow_null=True)  # 工单整数编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetWorkOrderRequest if pb else None


class GetWorkOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 业务数据


class GetWorkOrderPayloadSerializer(GatewayPayloadSerializer):
    work_order = GetWorkOrderResultSerializer(required=False, allow_null=True)  # 根据整数编号查询工单及其组装信息和费用


class GetWorkOrderResponseSerializer(GatewayResponseSerializer):
    data = GetWorkOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetWorkOrderResponse if pb else None


# endregion

# region 根据工单编号、状态、类型、客户和时间范围查询工单首页


class WorkOrderIdentifiableTypeEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class WorkOrderIdentifiableTypeConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WorkOrderIdentifiableTypeEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListWorkOrdersRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 编号列表
    status = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 状态列表
    wo_type = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 工单类型
    requested_date_from = serializers.CharField(required=False, allow_null=True)  # 请求起始时间
    requested_date_to = serializers.CharField(required=False, allow_null=True)  # 请求结束时间
    updated_at_from = serializers.CharField(required=False, allow_null=True)  # 更新起始时间
    updated_at_to = serializers.CharField(required=False, allow_null=True)  # 更新结束时间
    customer_account_id = serializers.IntegerField(required=False, allow_null=True)  # 客户整数编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验时间上下限并保留原始时区。"""
        for prefix in ("requested_date", "updated_at"):
            bounds = [serializers.DateTimeField().run_validation(attrs[key])
                      for key in (prefix + "_from", prefix + "_to") if attrs.get(key)]
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({prefix: "开始时间不能晚于结束时间"})
        return attrs

    class Meta:
        proto_class = pb.ListWorkOrdersRequest if pb else None


class ListWorkOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WorkOrderIdentifiableTypeConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListWorkOrdersPayloadSerializer(GatewayPayloadSerializer):
    work_orders = ListWorkOrdersResultSerializer(required=False, allow_null=True)  # 根据工单编号、状态、类型、客户和时间范围查询工单首页


class ListWorkOrdersResponseSerializer(GatewayResponseSerializer):
    data = ListWorkOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListWorkOrdersResponse if pb else None


# endregion


# region 自动分配工单拣货库位


class AutoAssignPickLocationsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    work_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工单编号

    mandatory = ["work_order_id"]


class AutoAssignWorkOrderPickLocationsRequestSerializer(MutationInput):
    data = AutoAssignPickLocationsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AutoAssignWorkOrderPickLocationsRequest if pb else None


class AutoAssignWorkOrderPickLocationsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 写入结果
    assigned_component_skus = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 已分配组件编码
    unassigned_component_skus = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 未分配组件编码


class AutoAssignWorkOrderPickLocationsPayloadSerializer(GatewayPayloadSerializer):
    work_order_auto_assign_pick_locations = AutoAssignWorkOrderPickLocationsResultSerializer(required=False, allow_null=True)  # 自动分配工单拣货库位


class AutoAssignWorkOrderPickLocationsResponseSerializer(GatewayResponseSerializer):
    data = AutoAssignWorkOrderPickLocationsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AutoAssignWorkOrderPickLocationsResponse if pb else None


# endregion

# region 完成工单


class CompleteWorkOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    work_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工单编号
    message = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 完成说明
    update_special_project = serializers.BooleanField(required=False, allow_null=True)  # 更新特殊项目

    mandatory = ["work_order_id"]


class CompleteWorkOrderRequestSerializer(MutationInput):
    data = CompleteWorkOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CompleteWorkOrderRequest if pb else None


class CompleteWorkOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 写入结果


class CompleteWorkOrderPayloadSerializer(GatewayPayloadSerializer):
    work_order_complete = CompleteWorkOrderResultSerializer(required=False, allow_null=True)  # 完成工单


class CompleteWorkOrderResponseSerializer(GatewayResponseSerializer):
    data = CompleteWorkOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CompleteWorkOrderResponse if pb else None


# endregion

# region 创建工单


class WorkOrderAttachmentTypeSerializer(MutationInput):
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 附件地址
    filename = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件名

    mandatory = ["url","filename"]


class AssemblySKUTypeSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    receiving_location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 接收库位
    staging_location_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 暂存库位
    lot_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 批次编号

    mandatory = ["sku","quantity"]


class CreateWorkOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    requested_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 请求日期
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    packing_details = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包装详情
    assembly_details = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组装详情
    type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 类型
    instructions = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 操作说明
    create_special_project = serializers.BooleanField(required=False, allow_null=True)  # 创建特殊项目
    priority = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 优先级
    attachments = WorkOrderAttachmentTypeSerializer(many=True, required=False, allow_null=True)  # 附件
    assembly_sku = AssemblySKUTypeSerializer(required=False, allow_null=True)  # 组装商品

    mandatory = ["warehouse_id","requested_date","type"]
    formats = {"requested_date":"DateTime"}
    choices = {"type":["ASSEMBLY","CUSTOM"],"priority":["HIGH","MEDIUM","LOW"]}


class CreateWorkOrderRequestSerializer(MutationInput):
    data = CreateWorkOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    def validate(self, attrs):
        attrs = super().validate(attrs)
        data = attrs["data"]
        if data["type"] == "ASSEMBLY" and not data.get("assembly_sku"):
            raise serializers.ValidationError({"assembly_sku": "组装工单必须提供组装商品"})
        return attrs

    class Meta:
        proto_class = pb.CreateWorkOrderRequest if pb else None


class CreateWorkOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 写入结果


class CreateWorkOrderPayloadSerializer(GatewayPayloadSerializer):
    work_order_create = CreateWorkOrderResultSerializer(required=False, allow_null=True)  # 创建工单


class CreateWorkOrderResponseSerializer(GatewayResponseSerializer):
    data = CreateWorkOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateWorkOrderResponse if pb else None


# endregion

# region 移除工单费用


class RemoveWorkOrderFeeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    work_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工单编号
    fees = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 费用编号列表

    mandatory = ["work_order_id","fees"]


class RemoveWorkOrderFeesRequestSerializer(MutationInput):
    data = RemoveWorkOrderFeeInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveWorkOrderFeesRequest if pb else None


class RemoveWorkOrderFeesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 写入结果


class RemoveWorkOrderFeesPayloadSerializer(GatewayPayloadSerializer):
    work_order_remove_fees = RemoveWorkOrderFeesResultSerializer(required=False, allow_null=True)  # 移除工单费用


class RemoveWorkOrderFeesResponseSerializer(GatewayResponseSerializer):
    data = RemoveWorkOrderFeesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.RemoveWorkOrderFeesResponse if pb else None


# endregion

# region 更新工单费用


class UpdateFeeInputTypeSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费用编号
    labor_unit = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 计费单位
    unit_rate = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 费率
    quantity = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 数量
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 说明

    mandatory = ["id"]
    formats = {"unit_rate":"Decimal","quantity":"Decimal"}
    choices = {"labor_unit":["HOURS","UNITS","ORDERS","TRACKED_HOURS","TRACKED_MINUTES"]}


class UpdateWorkOrderFeeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    work_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工单编号
    fees = UpdateFeeInputTypeSerializer(many=True, required=False, allow_null=True)  # 费用列表

    mandatory = ["work_order_id","fees"]


class UpdateWorkOrderFeesRequestSerializer(MutationInput):
    data = UpdateWorkOrderFeeInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWorkOrderFeesRequest if pb else None


class UpdateWorkOrderFeesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 写入结果


class UpdateWorkOrderFeesPayloadSerializer(GatewayPayloadSerializer):
    work_order_update_fees = UpdateWorkOrderFeesResultSerializer(required=False, allow_null=True)  # 更新工单费用


class UpdateWorkOrderFeesResponseSerializer(GatewayResponseSerializer):
    data = UpdateWorkOrderFeesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateWorkOrderFeesResponse if pb else None


# endregion


# region 添加工单费用输入
class AddFeeInputTypeSerializer(UpdateFeeInputTypeSerializer):
    """新增费用不接收历史费用编号，金额及数量保持十进制字符串。"""
    id = None
    mandatory = ("labor_unit", "unit_rate", "quantity")


class AddWorkOrderFeeInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    work_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 工单公开编号
    fees = AddFeeInputTypeSerializer(many=True, required=False, allow_null=True)  # 新增费用列表
    mandatory = ("work_order_id", "fees")
# endregion


# region 添加工单费用
class AddWorkOrderFeesRequestSerializer(MutationInput):
    data = AddWorkOrderFeeInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddWorkOrderFeesRequest if pb else None


class AddWorkOrderFeesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    work_order = WorkOrderIdentifiableTypeSerializer(required=False, allow_null=True)  # 工单及费用


class AddWorkOrderFeesPayloadSerializer(GatewayPayloadSerializer):
    work_order_add_fees = AddWorkOrderFeesResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AddWorkOrderFeesResponseSerializer(GatewayResponseSerializer):
    data = AddWorkOrderFeesPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AddWorkOrderFeesResponse if pb else None

# endregion
