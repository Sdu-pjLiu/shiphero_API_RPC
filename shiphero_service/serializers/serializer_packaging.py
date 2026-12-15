from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
"""包装接口的强类型请求及返回。"""
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_order import (
    DimensionsSerializer,
    Int64Field,
    PageInfoSerializer,
    pb,
)
from shiphero_service.serializers.serializer_product import DimensionsInputSerializer


# region 查询指定承运商包装箱


class GetCarrierBoxRequestSerializer(MutationInput):
    box_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱型编码
    warehouse_identifier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库标识
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ('box_code',)

    class Meta:
        proto_class = pb.GetCarrierBoxRequest if pb else None


class CarrierBoxSerializer(proto_serializers.ProtoSerializer):
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    warehouse_identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    carrier_code = serializers.CharField(required=False, allow_null=True)  # 承运商代码
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    area = serializers.CharField(required=False, allow_null=True)  # 包装面积，保留精确十进制字符串
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸
    international = serializers.BooleanField(required=False, allow_null=True)  # 是否支持国际运输
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码


class GetCarrierBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = CarrierBoxSerializer(required=False, allow_null=True)  # 业务数据


class GetCarrierBoxPayloadSerializer(GatewayPayloadSerializer):
    carrier_box = GetCarrierBoxResultSerializer(required=False, allow_null=True)  # 查询指定承运商包装箱


class GetCarrierBoxResponseSerializer(GatewayResponseSerializer):
    data = GetCarrierBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetCarrierBoxResponse if pb else None

# endregion


# region 查询承运商包装箱列表

class ListCarrierBoxesRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    warehouse_identifier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库标识
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    only_active = serializers.BooleanField(required=False, allow_null=True)  # 仅启用包装
    only_in_stock = serializers.BooleanField(required=False, allow_null=True)  # 仅有库存包装
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.ListCarrierBoxesRequest if pb else None


class CarrierBoxEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CarrierBoxSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CarrierBoxConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CarrierBoxEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListCarrierBoxesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = CarrierBoxConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListCarrierBoxesPayloadSerializer(GatewayPayloadSerializer):
    carrier_boxes = ListCarrierBoxesResultSerializer(required=False, allow_null=True)  # 查询承运商包装箱列表


class ListCarrierBoxesResponseSerializer(GatewayResponseSerializer):
    data = ListCarrierBoxesPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListCarrierBoxesResponse if pb else None

# endregion


# region 查询指定自定义包装箱

class GetCustomBoxRequestSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公共编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.GetCustomBoxRequest if pb else None


class CustomBoxSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    warehouse_identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    packaging_type = serializers.CharField(required=False, allow_null=True)  # 包装类型
    price = serializers.CharField(required=False, allow_null=True)  # 价格


class GetCustomBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = CustomBoxSerializer(required=False, allow_null=True)  # 业务数据


class GetCustomBoxPayloadSerializer(GatewayPayloadSerializer):
    custom_box = GetCustomBoxResultSerializer(required=False, allow_null=True)  # 查询指定自定义包装箱


class GetCustomBoxResponseSerializer(GatewayResponseSerializer):
    data = GetCustomBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.GetCustomBoxResponse if pb else None

# endregion


# region 查询自定义包装箱列表

class ListCustomBoxesRequestSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    only_active = serializers.BooleanField(required=False, allow_null=True)  # 仅启用包装
    only_in_stock = serializers.BooleanField(required=False, allow_null=True)  # 仅有库存包装
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度
    mandatory = ()

    class Meta:
        proto_class = pb.ListCustomBoxesRequest if pb else None


class CustomBoxEdgeSerializer(proto_serializers.ProtoSerializer):
    node = CustomBoxSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class CustomBoxConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = CustomBoxEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class ListCustomBoxesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = CustomBoxConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListCustomBoxesPayloadSerializer(GatewayPayloadSerializer):
    custom_boxes = ListCustomBoxesResultSerializer(required=False, allow_null=True)  # 查询自定义包装箱列表


class ListCustomBoxesResponseSerializer(GatewayResponseSerializer):
    data = ListCustomBoxesPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.ListCustomBoxesResponse if pb else None

# endregion


# region 更新承运商包装箱配置

class UpdateCarrierBoxInputSerializer(MutationInput):
    box_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱型编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    mandatory = ('box_code', 'warehouse_id')
    formats = {'price': 'Decimal'}


class UpdateCarrierBoxRequestSerializer(MutationInput):
    data = UpdateCarrierBoxInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.UpdateCarrierBoxRequest if pb else None


class UpdateCarrierBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    carrier_box = CarrierBoxSerializer(required=False, allow_null=True)  # 查询指定承运商包装箱


class UpdateCarrierBoxPayloadSerializer(GatewayPayloadSerializer):
    carrier_box_update = UpdateCarrierBoxResultSerializer(required=False, allow_null=True)  # 更新承运商包装箱配置


class UpdateCarrierBoxResponseSerializer(GatewayResponseSerializer):
    data = UpdateCarrierBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.UpdateCarrierBoxResponse if pb else None

# endregion


# region 创建自定义包装箱

class CreateCustomBoxInputSerializer(MutationInput):
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    packaging_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包装类型
    mandatory = ('name', 'warehouse_id', 'dimensions')
    formats = {'price': 'Decimal'}


class CreateCustomBoxRequestSerializer(MutationInput):
    data = CreateCustomBoxInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.CreateCustomBoxRequest if pb else None


class CreateCustomBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    custom_box = CustomBoxSerializer(required=False, allow_null=True)  # 查询指定自定义包装箱


class CreateCustomBoxPayloadSerializer(GatewayPayloadSerializer):
    custom_box_create = CreateCustomBoxResultSerializer(required=False, allow_null=True)  # 创建自定义包装箱


class CreateCustomBoxResponseSerializer(GatewayResponseSerializer):
    data = CreateCustomBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.CreateCustomBoxResponse if pb else None

# endregion


# region 删除自定义包装箱

class DeleteCustomBoxInputSerializer(MutationInput):
    custom_box_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 自定义包装箱编号
    mandatory = ('custom_box_id',)


class DeleteCustomBoxRequestSerializer(MutationInput):
    data = DeleteCustomBoxInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.DeleteCustomBoxRequest if pb else None


class DeleteCustomBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    ok = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class DeleteCustomBoxPayloadSerializer(GatewayPayloadSerializer):
    custom_box_delete = DeleteCustomBoxResultSerializer(required=False, allow_null=True)  # 删除自定义包装箱


class DeleteCustomBoxResponseSerializer(GatewayResponseSerializer):
    data = DeleteCustomBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.DeleteCustomBoxResponse if pb else None

# endregion


# region 更新自定义包装箱规格

class UpdateCustomBoxInputSerializer(MutationInput):
    custom_box_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 自定义包装箱编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库公开编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    packaging_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 包装类型
    mandatory = ('custom_box_id',)
    formats = {'price': 'Decimal'}


class UpdateCustomBoxRequestSerializer(MutationInput):
    data = UpdateCustomBoxInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.UpdateCustomBoxRequest if pb else None


class UpdateCustomBoxResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    custom_box = CustomBoxSerializer(required=False, allow_null=True)  # 查询指定自定义包装箱


class UpdateCustomBoxPayloadSerializer(GatewayPayloadSerializer):
    custom_box_update = UpdateCustomBoxResultSerializer(required=False, allow_null=True)  # 更新自定义包装箱规格


class UpdateCustomBoxResponseSerializer(GatewayResponseSerializer):
    data = UpdateCustomBoxPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.UpdateCustomBoxResponse if pb else None

# endregion
