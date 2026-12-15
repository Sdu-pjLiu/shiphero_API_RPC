from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""通用接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    Int64Field,
    pb,
)


# region 查询按全局 ID 获取节点对象


class GetNodeRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    mandatory = ('id',)

    class Meta:
        proto_class = pb.GetNodeRequest if pb else None


class GetNodeResultSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号


class GetNodePayloadSerializer(GatewayPayloadSerializer):
    node = GetNodeResultSerializer(required=False, allow_null=True)  # 查询按全局 ID 获取节点对象


class GetNodeResponseSerializer(GatewayResponseSerializer):
    data = GetNodePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetNodeResponse if pb else None

# endregion


# region 查询旧版 ID 对应的全局标识

class GetUuidRequestSerializer(MutationInput):
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    entity = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 实体类型枚举
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('legacy_id', 'entity')
    choices = {'entity': ['Account', 'User', 'Warehouse', 'PurchaseOrder', 'Order', 'LineItem', 'Return', 'Product', 'Bin', 'LocationType', 'PurchaseOrderLineItem', 'ReturnItem', 'Shipment', 'ShippedLineItem', 'WarehouseProduct', 'Vendor', 'Tote']}

    class Meta:
        proto_class = pb.GetUuidRequest if pb else None


class LegacyIdSerializer(proto_serializers.ProtoSerializer):
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号


class GetUuidResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = LegacyIdSerializer(required=False, allow_null=True)  # 业务数据


class GetUuidPayloadSerializer(GatewayPayloadSerializer):
    uuid = GetUuidResultSerializer(required=False, allow_null=True)  # 查询旧版 ID 对应的全局标识


class GetUuidResponseSerializer(GatewayResponseSerializer):
    data = GetUuidPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetUuidResponse if pb else None

# endregion


# region 按全局 ID 返回节点；不代表通用更新操作

class GetMutationNodeRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    mandatory = ('id',)

    class Meta:
        proto_class = pb.GetMutationNodeRequest if pb else None


class GetMutationNodeResultSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号


class GetMutationNodePayloadSerializer(GatewayPayloadSerializer):
    node = GetMutationNodeResultSerializer(required=False, allow_null=True)  # 按全局 ID 返回节点；不代表通用更新操作


class GetMutationNodeResponseSerializer(GatewayResponseSerializer):
    data = GetMutationNodePayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetMutationNodeResponse if pb else None

# endregion
