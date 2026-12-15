from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput
from shiphero_service.serializers.serializer_inventory import ProductWithLocationsSerializer
from shiphero_service.serializers.serializer_order import (
    Int64Field,
    PageInfoSerializer,
    ProductSerializer,
    WarehouseCatalogSerializer,
    pb,
)


# region 按商品编号、商品编码或条码查询商品


class GetProductRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 商品编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetProductRequest if pb else None


class GetProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ProductSerializer(required=False, allow_null=True)  # 业务数据


class GetProductPayloadSerializer(GatewayPayloadSerializer):
    product = GetProductResultSerializer(required=False, allow_null=True)  # 按商品编号、商品编码或条码查询商品


class GetProductResponseSerializer(GatewayResponseSerializer):
    data = GetProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetProductResponse if pb else None


# endregion

# region 查询商品计费分类首页


class ProductProfileSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 分类编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 分类名称
    archived = serializers.BooleanField(required=False, allow_null=True)  # 已归档
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class ProductProfileEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ProductProfileSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ProductProfileConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ProductProfileEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListProductProfilesRequestSerializer(proto_serializers.ProtoSerializer):
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListProductProfilesRequest if pb else None


class ListProductProfilesResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ProductProfileConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListProductProfilesPayloadSerializer(GatewayPayloadSerializer):
    product_profiles = ListProductProfilesResultSerializer(required=False, allow_null=True)  # 查询商品计费分类首页


class ListProductProfilesResponseSerializer(GatewayResponseSerializer):
    data = ListProductProfilesPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListProductProfilesResponse if pb else None


# endregion

# region 按商品编码查询已关联店铺首页


class ProductStoreSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 店铺编号
    channel = serializers.CharField(required=False, allow_null=True)  # 渠道
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    eligible_for_inventory_management = serializers.BooleanField(required=False, allow_null=True)  # 是否支持库存管理
    manage_inventory = serializers.BooleanField(required=False, allow_null=True)  # 库存管理状态


class ProductStoreEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ProductStoreSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class ProductStoreConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ProductStoreEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListProductStoresRequestSerializer(proto_serializers.ProtoSerializer):
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListProductStoresRequest if pb else None


class ListProductStoresResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = ProductStoreConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListProductStoresPayloadSerializer(GatewayPayloadSerializer):
    product_stores = ListProductStoresResultSerializer(required=False, allow_null=True)  # 按商品编码查询已关联店铺首页


class ListProductStoresResponseSerializer(GatewayResponseSerializer):
    data = ListProductStoresPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListProductStoresResponse if pb else None


# endregion


# region 按商品、时间、客户和标签查询商品首页


class ListProductsRequestSerializer(proto_serializers.ProtoSerializer):
    ids = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 商品编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_from = serializers.CharField(required=False, allow_null=True)  # 创建起始时间
    created_to = serializers.CharField(required=False, allow_null=True)  # 创建结束时间
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新起始时间
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新结束时间
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户编号
    has_kits = serializers.BooleanField(required=False, allow_null=True)  # 是否有套件
    tag = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 包含标签
    tag_not_in = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 排除标签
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
        proto_class = pb.ListProductsRequest if pb else None


class ListProductsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = WarehouseCatalogSerializer(required=False, allow_null=True)  # 业务数据


class ListProductsPayloadSerializer(GatewayPayloadSerializer):
    products = ListProductsResultSerializer(required=False, allow_null=True)  # 按商品、时间、客户和标签查询商品首页


class ListProductsResponseSerializer(GatewayResponseSerializer):
    data = ListProductsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListProductsResponse if pb else None


# endregion


# region 为已有商品关联仓库


class AddProductToWarehouseInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 库存数
    inventory_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位
    inventory_overstock_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 溢出库位
    reserve_inventory = serializers.IntegerField(required=False, allow_null=True)  # 预留库存
    replenishment_level = serializers.IntegerField(required=False, allow_null=True)  # 补货水位
    replenishment_max_level = serializers.IntegerField(required=False, allow_null=True)  # 补货上限
    replenishment_increment = serializers.IntegerField(required=False, allow_null=True)  # 补货增量
    reorder_level = serializers.IntegerField(required=False, allow_null=True)  # 订货水位
    reorder_amount = serializers.IntegerField(required=False, allow_null=True)  # 订货数量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值
    value_currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值币种
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用

    mandatory = ["sku","warehouse_id"]


class AddProductToWarehouseRequestSerializer(MutationInput):
    data = AddProductToWarehouseInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddProductToWarehouseRequest if pb else None


class AddProductToWarehouseResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 写入结果


class AddProductToWarehousePayloadSerializer(GatewayPayloadSerializer):
    product_add_to_warehouse = AddProductToWarehouseResultSerializer(required=False, allow_null=True)  # 为已有商品关联仓库


class AddProductToWarehouseResponseSerializer(GatewayResponseSerializer):
    data = AddProductToWarehousePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddProductToWarehouseResponse if pb else None


# endregion

# region 创建商品并关联仓库


class DimensionsInputSerializer(MutationInput):
    weight = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 重量
    height = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 高
    width = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 宽
    length = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 长

    mandatory = []


class CreateWarehouseProductInputSerializer(MutationInput):
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 库存数
    inventory_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位
    inventory_overstock_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 溢出库位
    reserve_inventory = serializers.IntegerField(required=False, allow_null=True)  # 预留库存
    replenishment_level = serializers.IntegerField(required=False, allow_null=True)  # 补货水位
    replenishment_max_level = serializers.IntegerField(required=False, allow_null=True)  # 补货上限
    replenishment_increment = serializers.IntegerField(required=False, allow_null=True)  # 补货增量
    reorder_level = serializers.IntegerField(required=False, allow_null=True)  # 订货水位
    reorder_amount = serializers.IntegerField(required=False, allow_null=True)  # 订货数量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    custom = serializers.BooleanField(required=False, allow_null=True)  # 自定义
    warehouse = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库
    value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值
    value_currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值币种

    mandatory = ["warehouse_id","on_hand"]


class CreateProductImageInputSerializer(MutationInput):
    src = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址
    position = serializers.IntegerField(required=False, allow_null=True)  # 顺序

    mandatory = ["src"]


class CreateProductVendorInputSerializer(MutationInput):
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    vendor_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商商品编码
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格

    mandatory = ["vendor_id","vendor_sku"]


class CreateProductCaseInputSerializer(MutationInput):
    case_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱条码
    case_quantity = serializers.IntegerField(required=False, allow_null=True)  # 箱内数量

    mandatory = ["case_barcode","case_quantity"]


class CreateProductInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 品名
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 货值
    warehouse_products = CreateWarehouseProductInputSerializer(many=True, required=False, allow_null=True)  # 仓库商品
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 生产国
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税则号
    product_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注
    kit = serializers.BooleanField(required=False, allow_null=True)  # 套件
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 套件组装
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    final_sale = serializers.BooleanField(required=False, allow_null=True)  # 最终销售
    customs_value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关价值
    customs_description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关说明
    not_owned = serializers.BooleanField(required=False, allow_null=True)  # 非自有
    ignore_on_customs = serializers.BooleanField(required=False, allow_null=True)  # 报关忽略
    ignore_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票忽略
    dropship = serializers.BooleanField(required=False, allow_null=True)  # 代发
    needs_serial_number = serializers.BooleanField(required=False, allow_null=True)  # 需要序列号
    virtual = serializers.BooleanField(required=False, allow_null=True)  # 虚拟商品
    needs_lot_tracking = serializers.BooleanField(required=False, allow_null=True)  # 跟踪批次
    packer_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 打包备注
    is_assembly = serializers.BooleanField(required=False, allow_null=True)  # 组装商品
    size = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 尺码
    style = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 款式
    merchant_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商户商品编号
    non_standard_manufacturer_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 非标制造商编号
    standard_manufacturer_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 制造商编号
    vendor_part_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商件号
    consumer_package_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 消费包装码
    buyer_part_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 买方件号
    buyer_style_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 买方款号
    auto_pack = serializers.BooleanField(required=False, allow_null=True)  # 自动包装
    images = CreateProductImageInputSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签
    vendors = CreateProductVendorInputSerializer(many=True, required=False, allow_null=True)  # 供应商
    cases = CreateProductCaseInputSerializer(many=True, required=False, allow_null=True)  # 箱规

    mandatory = ["name","sku","warehouse_products"]


class CreateProductRequestSerializer(MutationInput):
    data = CreateProductInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateProductRequest if pb else None


class CreateProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 写入结果


class CreateProductPayloadSerializer(GatewayPayloadSerializer):
    product_create = CreateProductResultSerializer(required=False, allow_null=True)  # 创建商品并关联仓库


class CreateProductResponseSerializer(GatewayResponseSerializer):
    data = CreateProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateProductResponse if pb else None


# endregion

# region 删除商品并从所有仓库移除


class DeleteProductInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码

    mandatory = ["sku"]


class DeleteProductRequestSerializer(MutationInput):
    data = DeleteProductInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteProductRequest if pb else None


class DeleteProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度


class DeleteProductPayloadSerializer(GatewayPayloadSerializer):
    product_delete = DeleteProductResultSerializer(required=False, allow_null=True)  # 删除商品并从所有仓库移除


class DeleteProductResponseSerializer(GatewayResponseSerializer):
    data = DeleteProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteProductResponse if pb else None


# endregion

# region 按商品编码和图片路径删除单张图片


class DeleteProductImageInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    src = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 图片地址

    mandatory = ["sku","src"]


class DeleteProductImageRequestSerializer(MutationInput):
    data = DeleteProductImageInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.DeleteProductImageRequest if pb else None


class DeleteProductImageResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    removed = serializers.BooleanField(required=False, allow_null=True)  # 写入结果


class DeleteProductImagePayloadSerializer(GatewayPayloadSerializer):
    product_delete_image = DeleteProductImageResultSerializer(required=False, allow_null=True)  # 按商品编码和图片路径删除单张图片


class DeleteProductImageResponseSerializer(GatewayResponseSerializer):
    data = DeleteProductImagePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.DeleteProductImageResponse if pb else None


# endregion

# region 按商品编码更新商品资料


class UpdateProductVendorInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    vendor_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编号
    vendor_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商编码
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格

    mandatory = ["vendor_id"]


class UpdateProductCaseInputSerializer(MutationInput):
    case_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱条码
    case_quantity = serializers.IntegerField(required=False, allow_null=True)  # 箱内数量

    mandatory = ["case_barcode","case_quantity"]


class UpdateProductImageInputSerializer(MutationInput):
    src = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 图片地址
    position = serializers.IntegerField(required=False, allow_null=True)  # 顺序

    mandatory = ["src"]


class UpdateProductInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    manage_inventory = serializers.BooleanField(required=False, allow_null=True)  # 库存推送
    manage_inventory_stores = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 推送店铺编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 品名
    dimensions = DimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税则号
    product_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注
    country_of_manufacture = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 生产国
    needs_serial_number = serializers.BooleanField(required=False, allow_null=True)  # 需要序列号
    dropship = serializers.BooleanField(required=False, allow_null=True)  # 代发
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    customs_description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关说明
    ignore_on_customs = serializers.BooleanField(required=False, allow_null=True)  # 报关忽略
    ignore_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票忽略
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签
    vendors = UpdateProductVendorInputSerializer(many=True, required=False, allow_null=True)  # 供应商
    final_sale = serializers.BooleanField(required=False, allow_null=True)  # 最终销售
    virtual = serializers.BooleanField(required=False, allow_null=True)  # 虚拟商品
    needs_lot_tracking = serializers.BooleanField(required=False, allow_null=True)  # 跟踪批次
    images = UpdateProductImageInputSerializer(many=True, required=False, allow_null=True)  # 图片
    cases = UpdateProductCaseInputSerializer(many=True, required=False, allow_null=True)  # 箱规
    packer_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 打包备注
    is_assembly = serializers.BooleanField(required=False, allow_null=True)  # 组装商品
    size = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 尺码
    style = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 款式
    merchant_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商户商品编号
    non_standard_manufacturer_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 非标制造商编号
    standard_manufacturer_product_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 制造商编号
    vendor_part_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 供应商件号
    consumer_package_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 消费包装码
    buyer_part_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 买方件号
    buyer_style_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 买方款号
    auto_pack = serializers.BooleanField(required=False, allow_null=True)  # 自动包装
    must_ship_alone = serializers.BooleanField(required=False, allow_null=True)  # 单独发货

    mandatory = ["sku"]


class UpdateProductRequestSerializer(MutationInput):
    data = UpdateProductInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    def validate(self, attrs):
        """限制目标店铺时必须同时指定库存推送状态。"""
        attrs = super().validate(attrs)
        data = attrs["data"]
        if "manage_inventory_stores" in data and data.get("manage_inventory") is None:
            raise serializers.ValidationError("指定店铺时请提供 manage_inventory")
        return attrs

    class Meta:
        proto_class = pb.UpdateProductRequest if pb else None


class UpdateProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 写入结果


class UpdateProductPayloadSerializer(GatewayPayloadSerializer):
    product_update = UpdateProductResultSerializer(required=False, allow_null=True)  # 按商品编码更新商品资料


class UpdateProductResponseSerializer(GatewayResponseSerializer):
    data = UpdateProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateProductResponse if pb else None


# endregion

# region 更新单个仓库中的商品配置


class UpdateWarehouseProductInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 库存数
    inventory_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 库位
    inventory_overstock_bin = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 溢出库位
    reserve_inventory = serializers.IntegerField(required=False, allow_null=True)  # 预留库存
    replenishment_level = serializers.IntegerField(required=False, allow_null=True)  # 补货水位
    replenishment_max_level = serializers.IntegerField(required=False, allow_null=True)  # 补货上限
    replenishment_increment = serializers.IntegerField(required=False, allow_null=True)  # 补货增量
    reorder_level = serializers.IntegerField(required=False, allow_null=True)  # 订货水位
    reorder_amount = serializers.IntegerField(required=False, allow_null=True)  # 订货数量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值
    value_currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价值币种
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用
    customs_value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关价值

    mandatory = ["sku","warehouse_id"]
    formats = {"price":"Decimal","customs_value":"Decimal"}


class UpdateWarehouseProductRequestSerializer(MutationInput):
    data = UpdateWarehouseProductInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateWarehouseProductRequest if pb else None


class UpdateWarehouseProductResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    warehouse_product = ProductWithLocationsSerializer(required=False, allow_null=True)  # 写入结果


class UpdateWarehouseProductPayloadSerializer(GatewayPayloadSerializer):
    warehouse_product_update = UpdateWarehouseProductResultSerializer(required=False, allow_null=True)  # 更新单个仓库中的商品配置


class UpdateWarehouseProductResponseSerializer(GatewayResponseSerializer):
    data = UpdateWarehouseProductPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateWarehouseProductResponse if pb else None


# endregion


class AddAssemblyComponentsComponentInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组件商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 组件数量
    mandatory = ("sku", "quantity")


class AddAssemblyComponentsInputSerializer(MutationInput):
    assembly_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组装商品编码
    components = AddAssemblyComponentsComponentInputSerializer(many=True, required=False, allow_null=True, allow_empty=False)  # 一个或多个组件
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    mandatory = ("assembly_sku", "components")


# region 为组装商品添加一个或多个组件
class AddAssemblyComponentsRequestSerializer(MutationInput):
    data = AddAssemblyComponentsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddAssemblyComponentsRequest if pb else None


class AddAssemblyComponentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限展开关联


class AddAssemblyComponentsPayloadSerializer(GatewayPayloadSerializer):
    assembly_add_components = AddAssemblyComponentsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class AddAssemblyComponentsResponseSerializer(GatewayResponseSerializer):
    data = AddAssemblyComponentsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.AddAssemblyComponentsResponse if pb else None

# endregion


class ClearAssemblyComponentsInputSerializer(MutationInput):
    assembly_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组装商品编码
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    mandatory = ("assembly_sku",)


# region 清空组装商品组件
class ClearAssemblyComponentsRequestSerializer(MutationInput):
    data = ClearAssemblyComponentsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.ClearAssemblyComponentsRequest if pb else None


class ClearAssemblyComponentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限展开关联


class ClearAssemblyComponentsPayloadSerializer(GatewayPayloadSerializer):
    assembly_clear_components = ClearAssemblyComponentsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class ClearAssemblyComponentsResponseSerializer(GatewayResponseSerializer):
    data = ClearAssemblyComponentsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.ClearAssemblyComponentsResponse if pb else None

# endregion


class RemoveAssemblyComponentsComponentInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 待移除组件编码
    mandatory = ("sku",)


class RemoveAssemblyComponentsInputSerializer(MutationInput):
    assembly_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组装商品编码
    components = RemoveAssemblyComponentsComponentInputSerializer(many=True, required=False, allow_null=True, allow_empty=False)  # 待移除组件数组
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    mandatory = ("assembly_sku", "components")


# region 移除指定组装组件
class RemoveAssemblyComponentsRequestSerializer(MutationInput):
    data = RemoveAssemblyComponentsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveAssemblyComponentsRequest if pb else None


class RemoveAssemblyComponentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限展开关联


class RemoveAssemblyComponentsPayloadSerializer(GatewayPayloadSerializer):
    assembly_remove_components = RemoveAssemblyComponentsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class RemoveAssemblyComponentsResponseSerializer(GatewayResponseSerializer):
    data = RemoveAssemblyComponentsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.RemoveAssemblyComponentsResponse if pb else None

# endregion


class UpdateAssemblyComponentsComponentInputSerializer(AddAssemblyComponentsComponentInputSerializer):
    """按编码设置组件数量，字段及必填条件与官方更新输入一致。"""


class UpdateAssemblyComponentsInputSerializer(AddAssemblyComponentsInputSerializer):
    components = UpdateAssemblyComponentsComponentInputSerializer(many=True, required=False, allow_null=True, allow_empty=False)  # 更新组件数组


# region 更新组装组件数量
class UpdateAssemblyComponentsRequestSerializer(MutationInput):
    data = UpdateAssemblyComponentsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateAssemblyComponentsRequest if pb else None


class UpdateAssemblyComponentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限展开关联


class UpdateAssemblyComponentsPayloadSerializer(GatewayPayloadSerializer):
    assembly_update_components = UpdateAssemblyComponentsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class UpdateAssemblyComponentsResponseSerializer(GatewayResponseSerializer):
    data = UpdateAssemblyComponentsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.UpdateAssemblyComponentsResponse if pb else None

# endregion


class BuildKitComponentInputSerializer(AddAssemblyComponentsComponentInputSerializer):
    """组合商品组件编码与数量。"""


class BuildKitInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组合商品编码
    components = BuildKitComponentInputSerializer(many=True, required=False, allow_null=True)  # 组件数组
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否构建库存
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 官方保留的仓库参数
    mandatory = ("sku", "components")


# region 为已有商品添加组合商品组件
class BuildKitRequestSerializer(MutationInput):
    data = BuildKitInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.BuildKitRequest if pb else None


class BuildKitResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限关联


class BuildKitPayloadSerializer(GatewayPayloadSerializer):
    kit_build = BuildKitResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class BuildKitResponseSerializer(GatewayResponseSerializer):
    data = BuildKitPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.BuildKitResponse if pb else None

# endregion


class ClearKitInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 组合商品编码
    mandatory = ("sku",)


# region 清空组合商品在所有仓库中的组件
class ClearKitRequestSerializer(MutationInput):
    data = ClearKitInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.ClearKitRequest if pb else None


class ClearKitResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度


class ClearKitPayloadSerializer(GatewayPayloadSerializer):
    kit_clear = ClearKitResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class ClearKitResponseSerializer(GatewayResponseSerializer):
    data = ClearKitPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.ClearKitResponse if pb else None

# endregion


class RemoveKitComponentInputSerializer(ClearKitInputSerializer):
    """移除组件的客户上下文和商品编码。"""


class RemoveKitComponentsInputSerializer(ClearKitInputSerializer):
    components = RemoveKitComponentInputSerializer(many=True, required=False, allow_null=True)  # 待移除组件数组
    mandatory = ("sku", "components")


# region 移除组合商品的指定组件
class RemoveKitComponentsRequestSerializer(MutationInput):
    data = RemoveKitComponentsInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveKitComponentsRequest if pb else None


class RemoveKitComponentsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    product = ProductSerializer(required=False, allow_null=True)  # 完整商品及有限关联


class RemoveKitComponentsPayloadSerializer(GatewayPayloadSerializer):
    kit_remove_components = RemoveKitComponentsResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class RemoveKitComponentsResponseSerializer(GatewayResponseSerializer):
    data = RemoveKitComponentsPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.RemoveKitComponentsResponse if pb else None

# endregion
