# 订单 RPC 请求与嵌套响应。Ref 片段只展开查询中选择的关联字段。
import sys

from django_socio_grpc import proto_serializers
from django_socio_grpc.protobuf.proto_classes import ProtoMessage
from rest_framework import serializers

# 首次生成或新增 RPC 时，旧桩可能不包含目标消息。运行服务时严格绑定。
if sys.argv[1:2] == ["generateproto"]:
    pb = None
else:
    from shiphero_service.grpc import shiphero_service_pb2 as pb


class Int64Field(serializers.IntegerField):
    """保留超过 int32 范围的历史编号。"""

    proto_type = "int64"


class DynamicValueField(serializers.JSONField):
    """GraphQL 动态标量可以是对象、数组或基本值。"""

    proto_type = ProtoMessage(
        name="google.protobuf.Value", fields=[], imported_from="google/protobuf/struct.proto"
    )


# region [ 0. 单查与列查共用的响应对象 ]


class ShippingLinesSerializer(proto_serializers.ProtoSerializer):
    title = serializers.CharField(required=False, allow_null=True)  # 标题
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    price = serializers.CharField(required=False, allow_null=True)  # 价格


class OrderAddressSerializer(proto_serializers.ProtoSerializer):
    first_name = serializers.CharField(required=False, allow_null=True)  # 名
    last_name = serializers.CharField(required=False, allow_null=True)  # 姓
    company = serializers.CharField(required=False, allow_null=True)  # 公司
    address1 = serializers.CharField(required=False, allow_null=True)  # 地址第一行
    address2 = serializers.CharField(required=False, allow_null=True)  # 地址第二行
    city = serializers.CharField(required=False, allow_null=True)  # 城市
    state = serializers.CharField(required=False, allow_null=True)  # 州省
    state_code = serializers.CharField(required=False, allow_null=True)  # 州省代码
    zip = serializers.CharField(required=False, allow_null=True)  # 邮编
    country = serializers.CharField(required=False, allow_null=True)  # 国家
    country_code = serializers.CharField(required=False, allow_null=True)  # 国家代码
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    phone = serializers.CharField(required=False, allow_null=True)  # 电话


class PageInfoSerializer(proto_serializers.ProtoSerializer):
    hasNextPage = serializers.BooleanField(required=False, allow_null=True)  # 是否有下一页
    hasPreviousPage = serializers.BooleanField(required=False, allow_null=True)  # 是否有上一页
    startCursor = serializers.CharField(required=False, allow_null=True)  # 起始游标
    endCursor = serializers.CharField(required=False, allow_null=True)  # 结束游标


class ShippedLineItemLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    lot_id = serializers.CharField(required=False, allow_null=True)  # 批次ID
    lot_name = serializers.CharField(required=False, allow_null=True)  # 批次名称
    lot_expiration_date = serializers.CharField(required=False, allow_null=True)  # 批次有效期
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class LineItemSerialNumberSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    serial_number = serializers.CharField(required=False, allow_null=True)  # 序列号
    scanned = serializers.BooleanField(required=False, allow_null=True)  # 是否已扫描
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class DimensionsSerializer(proto_serializers.ProtoSerializer):
    weight = serializers.CharField(required=False, allow_null=True)  # 重量
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    length = serializers.CharField(required=False, allow_null=True)  # 长度


class DangerousGoodsCodeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称


class AddressSerializer(proto_serializers.ProtoSerializer):
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    address1 = serializers.CharField(required=False, allow_null=True)  # 地址第一行
    address2 = serializers.CharField(required=False, allow_null=True)  # 地址第二行
    city = serializers.CharField(required=False, allow_null=True)  # 城市
    state = serializers.CharField(required=False, allow_null=True)  # 州省
    country = serializers.CharField(required=False, allow_null=True)  # 国家
    zip = serializers.CharField(required=False, allow_null=True)  # 邮编
    phone = serializers.CharField(required=False, allow_null=True)  # 电话


class ProductRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(required=False, allow_null=True)  # 生产国
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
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
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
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
    tags = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 标签列表


class ProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ProductRefSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class ProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ProductEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class WarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    identifier = serializers.CharField(required=False, allow_null=True)  # 标识符
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    invoice_email = serializers.CharField(required=False, allow_null=True)  # 发票邮箱
    invoice_note = serializers.CharField(required=False, allow_null=True)  # 发票备注
    invoice_logo_url = serializers.CharField(required=False, allow_null=True)  # 发票标志图片地址
    phone_number = serializers.CharField(required=False, allow_null=True)  # 电话号码
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    language = serializers.CharField(required=False, allow_null=True)  # 语言
    manual_order_prefix = serializers.CharField(required=False, allow_null=True)  # 手工订单前缀
    show_phone_on_invoice = serializers.BooleanField(required=False, allow_null=True)  # 发票显示电话
    only_pick_orders_with_required_ship_date_today_or_earlier = serializers.BooleanField(required=False, allow_null=True)  # 仅拣要求今天或更早发货的订单
    exclude_stock_from_available_to_sell = serializers.BooleanField(required=False, allow_null=True)  # 排除出可售库存
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    return_address = AddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = AddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = AddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
    products = ProductConnectionSerializer(required=False, allow_null=True)  # 商品列表


class WarehouseProductInboundSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单ID
    purchase_order_line_item_id = serializers.CharField(required=False, allow_null=True)  # 采购明细ID
    po_date = serializers.CharField(required=False, allow_null=True)  # 采购日期
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量
    sell_ahead = serializers.IntegerField(required=False, allow_null=True)  # 预售数量
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class WarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WarehouseProductInboundSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class WarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LocationTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    daily_storage_cost = serializers.CharField(required=False, allow_null=True)  # 每日仓储费
    category = serializers.CharField(required=False, allow_null=True)  # 类别
    is_lpn_allowed = serializers.BooleanField(required=False, allow_null=True)  # 是否允许容器码


class LocationRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 库区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 是否可拣
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 是否可售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否暂存
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否推车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class LocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LocationRefSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class LocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class PurchaseOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商ID
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    po_date = serializers.CharField(required=False, allow_null=True)  # 采购日期
    date_closed = serializers.CharField(required=False, allow_null=True)  # 关闭日期
    arrived_at = serializers.CharField(required=False, allow_null=True)  # 到货时间
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    po_note = serializers.CharField(required=False, allow_null=True)  # 采购备注
    description = serializers.CharField(required=False, allow_null=True)  # 描述
    partner_order_number = serializers.CharField(required=False, allow_null=True)  # 合作方订单号
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    discount = serializers.CharField(required=False, allow_null=True)  # 折扣
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    tax = serializers.CharField(required=False, allow_null=True)  # 税额
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_price = serializers.CharField(required=False, allow_null=True)  # 运费
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 物流单号
    pdf = serializers.CharField(required=False, allow_null=True)  # PDF文件
    images = serializers.CharField(required=False, allow_null=True)  # 图片
    payment_method = serializers.CharField(required=False, allow_null=True)  # 支付方式
    payment_due_by = serializers.CharField(required=False, allow_null=True)  # 付款截止时间
    payment_note = serializers.CharField(required=False, allow_null=True)  # 付款备注
    locking = serializers.CharField(required=False, allow_null=True)  # 锁定状态
    locked_by_user_id = serializers.CharField(required=False, allow_null=True)  # 锁定人ID
    origin_of_shipment = serializers.CharField(required=False, allow_null=True)  # 发货地
    ship_date = serializers.CharField(required=False, allow_null=True)  # 发货日期


class PurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = PurchaseOrderSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class PurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = PurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 是否有效
    locations = LocationConnectionSerializer(required=False, allow_null=True)  # 库位列表
    purchase_orders = PurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单列表


class LotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LotSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class LotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LotEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    type = LocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 库区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 是否可拣
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 是否可售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否暂存
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否推车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = ProductConnectionSerializer(required=False, allow_null=True)  # 商品列表
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = LotConnectionSerializer(required=False, allow_null=True)  # 效期批次


class OrderRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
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
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    tags = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 标签列表
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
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


class LicensePlateNumberSerializer(proto_serializers.ProtoSerializer):
    container_type = serializers.CharField(required=False, allow_null=True)  # 容器类型
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    lpn_id = serializers.CharField(required=False, allow_null=True)  # 容器码ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    units = serializers.IntegerField(required=False, allow_null=True)  # 件数
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单


class LicensePlateNumberEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LicensePlateNumberSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class LicensePlateNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LicensePlateNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class WarehouseProductRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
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
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用


class ItemLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    loose_quantity = serializers.IntegerField(required=False, allow_null=True)  # 散件数量
    allocated_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    location = LocationSerializer(required=False, allow_null=True)  # 库位
    location_type = LocationTypeSerializer(required=False, allow_null=True)  # 库位类型
    expiration_lot = LotSerializer(required=False, allow_null=True)  # 效期批次
    lpns = LicensePlateNumberConnectionSerializer(required=False, allow_null=True)  # 容器码列表
    product = ProductRefSerializer(required=False, allow_null=True)  # 商品
    warehouse_product = WarehouseProductRefSerializer(required=False, allow_null=True)  # 仓库商品


class ItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ItemLocationSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class ItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class WarehouseProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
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
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
    warehouse = WarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = ProductRefSerializer(required=False, allow_null=True)  # 商品
    inbounds = WarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = ItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位列表


class FbaInventorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    marketplace_id = serializers.CharField(required=False, allow_null=True)  # 市场ID
    merchant_id = serializers.CharField(required=False, allow_null=True)  # 商户ID


class ProductImageSerializer(proto_serializers.ProtoSerializer):
    src = serializers.CharField(required=False, allow_null=True)  # 图片地址
    position = serializers.IntegerField(required=False, allow_null=True)  # 排序位置


class ProductVendorSerializer(proto_serializers.ProtoSerializer):
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商ID
    vendor_sku = serializers.CharField(required=False, allow_null=True)  # 供应商商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格


class KitComponentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    product = ProductRefSerializer(required=False, allow_null=True)  # 商品


class AssemblyComponentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class CaseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    case_barcode = serializers.CharField(required=False, allow_null=True)  # 箱条码
    case_quantity = serializers.IntegerField(required=False, allow_null=True)  # 每箱数量


class ProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    value = serializers.CharField(required=False, allow_null=True)  # 货值
    value_currency = serializers.CharField(required=False, allow_null=True)  # 货值币种
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    country_of_manufacture = serializers.CharField(required=False, allow_null=True)  # 生产国
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = DangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    active = serializers.BooleanField(required=False, allow_null=True)  # 是否启用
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
    warehouse_products = WarehouseProductSerializer(many=True, required=False, allow_null=True)  # 各仓商品信息
    fba_inventory = FbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = ProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 标签列表
    vendors = ProductVendorSerializer(many=True, required=False, allow_null=True)  # 供应商列表
    components = ProductRefSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = KitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = AssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = CaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class LineItemRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 合作方明细ID
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 商品名称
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
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠


class TotePickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    current = serializers.IntegerField(required=False, allow_null=True)  # 当前值
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    line_item = LineItemRefSerializer(required=False, allow_null=True)  # 订单明细
    location = LocationSerializer(required=False, allow_null=True)  # 库位
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class LineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(required=False, allow_null=True)  # 合作方明细ID
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(required=False, allow_null=True)  # 商品名称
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
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    locked_to_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 锁定仓库ID
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    shipped_line_item_lots = ShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = LineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = ProductSerializer(required=False, allow_null=True)  # 商品
    dangerous_goods_code = DangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = TotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class LineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = LineItemSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class LineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = LineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class AuthorizationSerializer(proto_serializers.ProtoSerializer):
    transaction_id = serializers.CharField(required=False, allow_null=True)  # 交易ID
    authorized_amount = serializers.CharField(required=False, allow_null=True)  # 授权金额
    postauthed_amount = serializers.CharField(required=False, allow_null=True)  # 后授权金额
    refunded_amount = serializers.CharField(required=False, allow_null=True)  # 已退款金额
    card_type = serializers.CharField(required=False, allow_null=True)  # 卡类型
    date = serializers.CharField(required=False, allow_null=True)  # 日期


class OrderHoldsSerializer(proto_serializers.ProtoSerializer):
    fraud_hold = serializers.BooleanField(required=False, allow_null=True)  # 欺诈风险暂停
    address_hold = serializers.BooleanField(required=False, allow_null=True)  # 地址异常暂停
    shipping_method_hold = serializers.BooleanField(required=False, allow_null=True)  # 配送方式暂停
    operator_hold = serializers.BooleanField(required=False, allow_null=True)  # 人工暂停
    payment_hold = serializers.BooleanField(required=False, allow_null=True)  # 付款暂停
    client_hold = serializers.BooleanField(required=False, allow_null=True)  # 客户暂停


class ShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = LineItemSerializer(required=False, allow_null=True)  # 订单明细
    lot = LotSerializer(required=False, allow_null=True)  # 批次
    lots = ShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class ShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ShipmentLineItemSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class ShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = ShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class LabelResourceSerializer(proto_serializers.ProtoSerializer):
    pdf_location = serializers.CharField(required=False, allow_null=True)  # PDF地址
    paper_pdf_location = serializers.CharField(required=False, allow_null=True)  # 纸质PDF地址
    thermal_pdf_location = serializers.CharField(required=False, allow_null=True)  # 热敏PDF地址
    image_location = serializers.CharField(required=False, allow_null=True)  # 图片地址


class LastMileLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 物流单号
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接


class ShippingLabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    box_id = serializers.CharField(required=False, allow_null=True)  # 箱ID
    box_name = serializers.CharField(required=False, allow_null=True)  # 包装箱名称
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 物流单号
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
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    packing_slip = serializers.CharField(required=False, allow_null=True)  # 装箱单
    warehouse = serializers.CharField(required=False, allow_null=True)  # 仓库
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    insurance_amount = serializers.CharField(required=False, allow_null=True)  # 保额
    carrier_account_id = serializers.CharField(required=False, allow_null=True)  # 承运商账号ID
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    tracking_url = serializers.CharField(required=False, allow_null=True)  # 物流追踪链接
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    label = LabelResourceSerializer(required=False, allow_null=True)  # 面单
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = ShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = LastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = LineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class ShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = ShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 商品明细
    shipping_labels = ShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = WarehouseSerializer(required=False, allow_null=True)  # 仓库
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class RMALabelTypeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 物流单号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    length = serializers.FloatField(required=False, allow_null=True)  # 长度
    width = serializers.FloatField(required=False, allow_null=True)  # 宽度
    height = serializers.FloatField(required=False, allow_null=True)  # 高度
    weight = serializers.FloatField(required=False, allow_null=True)  # 重量
    to_name = serializers.CharField(required=False, allow_null=True)  # 收件人
    address1 = serializers.CharField(required=False, allow_null=True)  # 地址第一行
    address2 = serializers.CharField(required=False, allow_null=True)  # 地址第二行
    address_city = serializers.CharField(required=False, allow_null=True)  # 城市
    address_state = serializers.CharField(required=False, allow_null=True)  # 州省
    address_zip = serializers.CharField(required=False, allow_null=True)  # 邮编
    address_country = serializers.CharField(required=False, allow_null=True)  # 国家
    pdf_location = serializers.CharField(required=False, allow_null=True)  # PDF地址


class ReturnLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    product_id = serializers.CharField(required=False, allow_null=True)  # 商品ID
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
    line_item = LineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = ProductSerializer(required=False, allow_null=True)  # 商品
    warehouse = WarehouseSerializer(required=False, allow_null=True)  # 仓库


class ReturnExchangeItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    return_item_id = serializers.CharField(required=False, allow_null=True)  # 退货明细ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class ReturnRefSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    partner_id = serializers.CharField(required=False, allow_null=True)  # 合作方ID
    reason = serializers.CharField(required=False, allow_null=True)  # 原因
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    label_type = serializers.CharField(required=False, allow_null=True)  # 面单类型
    label_cost = serializers.CharField(required=False, allow_null=True)  # 面单费用
    cost_to_customer = serializers.CharField(required=False, allow_null=True)  # 客户承担费用
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作


class ReturnExchangeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    exchange_order_id = serializers.CharField(required=False, allow_null=True)  # 换货订单ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    exchange_order = OrderRefSerializer(required=False, allow_null=True)  # 换货订单
    exchange_items = ReturnExchangeItemSerializer(many=True, required=False, allow_null=True)  # 换货明细
    original_return = ReturnRefSerializer(required=False, allow_null=True)  # 原退货单


class ReturnHistorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户ID
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    body = serializers.CharField(required=False, allow_null=True)  # 正文


class ReturnAttachmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    return_item_id = serializers.CharField(required=False, allow_null=True)  # 退货明细ID
    url = serializers.CharField(required=False, allow_null=True)  # 链接
    filename = serializers.CharField(required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(required=False, allow_null=True)  # 文件类型
    description = serializers.CharField(required=False, allow_null=True)  # 描述
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class ReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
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
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    line_items = ReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 商品明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单
    exchanges = ReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = ReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = ReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class RMALabelSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    rma_id = serializers.CharField(required=False, allow_null=True)  # 退货授权ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 物流单号
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    box_code = serializers.CharField(required=False, allow_null=True)  # 箱型编码
    dimensions = DimensionsSerializer(required=False, allow_null=True)  # 尺寸及重量
    address = AddressSerializer(required=False, allow_null=True)  # 地址
    paper_pdf_location = serializers.CharField(required=False, allow_null=True)  # 纸质PDF地址
    thermal_pdf_location = serializers.CharField(required=False, allow_null=True)  # 热敏PDF地址
    pdf_location = serializers.CharField(required=False, allow_null=True)  # PDF地址
    image_location = serializers.CharField(required=False, allow_null=True)  # 图片地址
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    full_size_to_print = serializers.CharField(required=False, allow_null=True)  # 全尺寸打印信息
    partner_fulfillment_id = serializers.CharField(required=False, allow_null=True)  # 合作方履约ID
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class OrderLineItemAllocationSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    allocated_at = serializers.CharField(required=False, allow_null=True)  # 分配时间
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity_allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量
    is_kit_component = serializers.BooleanField(required=False, allow_null=True)  # 是否套装组件
    allocation_reference = serializers.CharField(required=False, allow_null=True)  # 分配参考号


class OrderWarehouseAllocationSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    allocated_at = serializers.CharField(required=False, allow_null=True)  # 分配时间
    allocation_reference = serializers.CharField(required=False, allow_null=True)  # 分配参考号
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    line_items = OrderLineItemAllocationSerializer(many=True, required=False, allow_null=True)  # 商品明细
    is_locked = serializers.BooleanField(required=False, allow_null=True)  # 是否锁定


class OrderThirdPartyShipperSerializer(proto_serializers.ProtoSerializer):
    account_number = serializers.CharField(required=False, allow_null=True)  # 账号
    zip = serializers.CharField(required=False, allow_null=True)  # 邮编
    country = serializers.CharField(required=False, allow_null=True)  # 国家


class OrderHistorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    information = serializers.CharField(required=False, allow_null=True)  # 操作信息
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单


class MergedOrderSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    is_master = serializers.BooleanField(required=False, allow_null=True)  # 是否主单


class OrderAttachmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    description = serializers.CharField(required=False, allow_null=True)  # 描述
    url = serializers.CharField(required=False, allow_null=True)  # 链接
    filename = serializers.CharField(required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(required=False, allow_null=True)  # 文件类型
    file_size = serializers.IntegerField(required=False, allow_null=True)  # 文件大小
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间


class OrderAttachmentQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = OrderAttachmentSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class OrderAttachmentQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderAttachmentQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class WholesaleShippingDetailsSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    account_number = serializers.CharField(required=False, allow_null=True)  # 账号
    scac = serializers.CharField(required=False, allow_null=True)  # 承运商标准代码
    carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    bill_of_lading = serializers.CharField(required=False, allow_null=True)  # 提单
    cost = serializers.CharField(required=False, allow_null=True)  # 成本
    trailer_number = serializers.CharField(required=False, allow_null=True)  # 拖车编号
    pro_number = serializers.CharField(required=False, allow_null=True)  # 货运追踪号
    gs1_company_prefix = serializers.CharField(required=False, allow_null=True)  # GS1企业前缀
    courier = serializers.CharField(required=False, allow_null=True)  # 快递商


class StagedInventoryItemTypeSerializer(proto_serializers.ProtoSerializer):
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    case_type = serializers.CharField(required=False, allow_null=True)  # 箱型
    lot_id = serializers.CharField(required=False, allow_null=True)  # 批次ID
    lot_name = serializers.CharField(required=False, allow_null=True)  # 批次名称
    lot_expiration_date = serializers.CharField(required=False, allow_null=True)  # 批次有效期
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位ID
    location_name = serializers.CharField(required=False, allow_null=True)  # 库位名称


class WholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
    line_item = LineItemSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = StagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class WholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = WholesaleLineItemSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class WholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class WholesaleOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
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
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商ID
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
    order = OrderRefSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = WholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class OrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公开ID
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史ID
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
    account_id = serializers.CharField(required=False, allow_null=True)  # 账号ID
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    gift_note = serializers.CharField(required=False, allow_null=True)  # 礼品留言
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    required_ship_date = serializers.CharField(required=False, allow_null=True)  # 要求发货日期
    shipping_lines = ShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = OrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = OrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 标签列表
    line_items = LineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 商品明细
    authorizations = AuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = OrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = ShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = ReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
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
    order_history = OrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = MergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = OrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = WholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class OrderPageEdgeSerializer(proto_serializers.ProtoSerializer):
    node = OrderSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class OrderPageSerializer(proto_serializers.ProtoSerializer):
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderPageEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


# endregion


# region [ 1. GetOrder 单笔订单查询请求与响应 ]


class GetOrderRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # ShipHero公开ID
    analyze = serializers.BooleanField(default=False, required=False, allow_null=True)  # 是否仅分析查询复杂度

    class Meta:
        proto_class = pb.GetOrderRequest if pb else None


class GetOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 上游请求ID
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = OrderSerializer(required=False, allow_null=True)  # 业务数据


class GetOrderPayloadSerializer(proto_serializers.ProtoSerializer):
    order = GetOrderResultSerializer(required=False, allow_null=True)  # 订单


class GetOrderResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # RPC状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误请求追踪ID
    data = GetOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetOrderResponse if pb else None


# endregion


# region [ 2. ListOrders 订单列表查询请求、分页与响应 ]


class ListOrdersRequestSerializer(proto_serializers.ProtoSerializer):
    """查询条件均可选，布尔值未传和显式 false 的含义不同。"""

    ids = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 订单ID列表
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称
    partner_order_id = serializers.CharField(required=False, allow_null=True)  # 合作方订单ID
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库ID
    allocated_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 已分配仓库ID
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账号ID
    profile = serializers.CharField(required=False, allow_null=True)  # 配置名称
    tag = serializers.CharField(required=False, allow_null=True)  # 标签
    fulfillment_status_not_in = serializers.ListField(
        child=serializers.CharField(max_length=32), max_length=100, required=False, allow_null=True,
    )  # 排除的履约状态
    updated_from = serializers.CharField(required=False, allow_null=True)  # 更新时间下限
    updated_to = serializers.CharField(required=False, allow_null=True)  # 更新时间上限
    order_date_from = serializers.CharField(required=False, allow_null=True)  # 下单时间下限
    order_date_to = serializers.CharField(required=False, allow_null=True)  # 下单时间上限
    created_from = serializers.CharField(required=False, allow_null=True)  # 创建时间下限
    created_to = serializers.CharField(required=False, allow_null=True)  # 创建时间上限
    required_ship_date_from = serializers.CharField(required=False, allow_null=True)  # 要求发货日期下限
    required_ship_date_to = serializers.CharField(required=False, allow_null=True)  # 要求发货日期上限
    allocated_from = serializers.CharField(required=False, allow_null=True)  # 分配时间下限
    allocated_to = serializers.CharField(required=False, allow_null=True)  # 分配时间上限
    has_hold = serializers.BooleanField(required=False, allow_null=True)  # 是否暂停
    operator_hold = serializers.BooleanField(required=False, allow_null=True)  # 人工暂停
    address_hold = serializers.BooleanField(required=False, allow_null=True)  # 地址异常暂停
    payment_hold = serializers.BooleanField(required=False, allow_null=True)  # 付款暂停
    fraud_hold = serializers.BooleanField(required=False, allow_null=True)  # 欺诈风险暂停
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    has_backorder = serializers.BooleanField(required=False, allow_null=True)  # 是否存在缺货
    is_wholesale_order = serializers.BooleanField(required=False, allow_null=True)  # 是否批发订单
    pause_shipping = serializers.BooleanField(required=False, allow_null=True)  # 是否暂停发货
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 是否仅分析查询复杂度

    class Meta:
        proto_class = pb.ListOrdersRequest if pb else None

    def validate(self, attrs):
        # 保留原始 ISO 时间及偏移，避免序列化 datetime 对象。
        for prefix in ("updated", "order_date", "created", "required_ship_date", "allocated"):
            bounds = []
            for suffix in ("from", "to"):
                key = f"{prefix}_{suffix}"
                if attrs.get(key) is not None:
                    try:
                        bounds.append(serializers.DateTimeField().run_validation(attrs[key]))
                    except serializers.ValidationError as exc:
                        raise serializers.ValidationError({key: exc.detail}) from exc
            if len(bounds) == 2 and bounds[0] > bounds[1]:
                raise serializers.ValidationError({key: "结束时间不能早于开始时间"})
        return attrs


class ListOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 上游请求ID
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = OrderPageSerializer(required=False, allow_null=True)  # 业务数据


class ListOrdersPayloadSerializer(proto_serializers.ProtoSerializer):
    orders = ListOrdersResultSerializer(required=False, allow_null=True)  # 订单列表


class ListOrdersResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # RPC状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误请求追踪ID
    data = ListOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListOrdersResponse if pb else None


# endregion
