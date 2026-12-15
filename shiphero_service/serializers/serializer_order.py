from shiphero_service.serializers.serializer_fields import Int64Field, DoubleField, DynamicValueField
from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
# 订单 RPC 请求与嵌套响应。Ref 片段只展开查询中选择的关联字段。
import sys

from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.mutation_input import MutationInput


# 首次生成或新增 RPC 时，旧桩可能不包含目标消息。运行服务时严格绑定。
if sys.argv[1:2] == ["generateproto"]:
    pb = None
else:
    from shiphero_service.grpc import shiphero_service_pb2 as pb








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


class WarehouseCatalogEdgeSerializer(proto_serializers.ProtoSerializer):
    node = ProductSerializer(required=False, allow_null=True)  # 关联对象
    cursor = serializers.CharField(required=False, allow_null=True)  # 当前记录游标


class WarehouseCatalogSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = WarehouseCatalogEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class CatalogWarehouseSerializer(proto_serializers.ProtoSerializer):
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
    products = WarehouseCatalogSerializer(required=False, allow_null=True)  # 商品列表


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
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库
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
    length = DoubleField(required=False, allow_null=True)  # 长度
    width = DoubleField(required=False, allow_null=True)  # 宽度
    height = DoubleField(required=False, allow_null=True)  # 高度
    weight = DoubleField(required=False, allow_null=True)  # 重量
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
    warehouse = CatalogWarehouseSerializer(required=False, allow_null=True)  # 仓库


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


class GetOrderPayloadSerializer(GatewayPayloadSerializer):
    order = GetOrderResultSerializer(required=False, allow_null=True)  # 订单


class GetOrderResponseSerializer(GatewayResponseSerializer):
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


class ListOrdersPayloadSerializer(GatewayPayloadSerializer):
    orders = ListOrdersResultSerializer(required=False, allow_null=True)  # 订单列表


class ListOrdersResponseSerializer(GatewayResponseSerializer):
    data = ListOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListOrdersResponse if pb else None


# endregion

# region 查询可合并订单首页及其候选订单


class MergeableOrderSerializer(OrderSerializer):
    potential_merges = OrderSerializer(many=True, required=False, allow_null=True)  # 候选订单


class MergeableOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = MergeableOrderSerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class MergeableOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = MergeableOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListMergeableOrdersRequestSerializer(proto_serializers.ProtoSerializer):
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListMergeableOrdersRequest if pb else None


class OrderLinkedLabelSerializer(ShippingLabelSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单


class OrderLinkedShipmentSerializer(ShipmentSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单
    shipping_labels = OrderLinkedLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单


class OrderLinkedExchangeSerializer(ReturnExchangeSerializer):
    exchange_order = OrderSerializer(required=False, allow_null=True)  # 换货订单


class OrderLinkedReturnSerializer(ReturnSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = OrderLinkedExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录


class OrderLinkedHistorySerializer(OrderHistorySerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单


class OrderLinkedWholesaleSerializer(WholesaleOrderSerializer):
    order = OrderSerializer(required=False, allow_null=True)  # 订单


class MergeCandidateSerializer(MergeableOrderSerializer):
    shipments = OrderLinkedShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = OrderLinkedReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    order_history = OrderLinkedHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    wholesale_order = OrderLinkedWholesaleSerializer(required=False, allow_null=True)  # 批发订单


class MergeCandidateEdgeSerializer(MergeableOrderEdgeSerializer):
    node = MergeCandidateSerializer(required=False, allow_null=True)  # 记录


class MergeCandidateConnectionSerializer(MergeableOrderConnectionSerializer):
    edges = MergeCandidateEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListMergeableOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = MergeCandidateConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListMergeableOrdersPayloadSerializer(GatewayPayloadSerializer):
    mergeable_orders = ListMergeableOrdersResultSerializer(required=False, allow_null=True)  # 查询可合并订单首页及其候选订单


class ListMergeableOrdersResponseSerializer(GatewayResponseSerializer):
    data = ListMergeableOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListMergeableOrdersResponse if pb else None


# endregion

# region 按订单、用户和日期查询订单历史首页


class DetailedOrderHistorySerializer(OrderLinkedHistorySerializer):
    """复用 OrderLinkedHistorySerializer 的同构字段。"""


class DetailedOrderHistoryEdgeSerializer(proto_serializers.ProtoSerializer):
    node = DetailedOrderHistorySerializer(required=False, allow_null=True)  # 记录
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class DetailedOrderHistoryConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = DetailedOrderHistoryEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页记录


class ListOrderHistoryRequestSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单编号
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    date_from = serializers.CharField(required=False, allow_null=True)  # 开始日期
    date_to = serializers.CharField(required=False, allow_null=True)  # 结束日期
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """校验日期范围并保留日期字符串。"""
        bounds = [serializers.DateField().run_validation(attrs[key])
                  for key in ("date_from", "date_to") if attrs.get(key)]
        if len(bounds) == 2 and bounds[0] > bounds[1]:
            raise serializers.ValidationError("开始时间不能晚于结束时间")
        return attrs

    class Meta:
        proto_class = pb.ListOrderHistoryRequest if pb else None


class ListOrderHistoryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = DetailedOrderHistoryConnectionSerializer(required=False, allow_null=True)  # 业务数据


class ListOrderHistoryPayloadSerializer(GatewayPayloadSerializer):
    order_history = ListOrderHistoryResultSerializer(required=False, allow_null=True)  # 按订单、用户和日期查询订单历史首页


class ListOrderHistoryResponseSerializer(GatewayResponseSerializer):
    data = ListOrderHistoryPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListOrderHistoryResponse if pb else None


# endregion


# region 为订单增加附件


class OrderAddAttachmentInputSerializer(MutationInput):
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 附件链接
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    filename = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 文件类型
    description = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 描述

    mandatory = ["order_id","url"]
    formats = {"url":"URL"}


class AddOrderAttachmentRequestSerializer(MutationInput):
    data = OrderAddAttachmentInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddOrderAttachmentRequest if pb else None


class AddOrderAttachmentResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    attachment = OrderAttachmentSerializer(required=False, allow_null=True)  # 写入结果


class AddOrderAttachmentPayloadSerializer(GatewayPayloadSerializer):
    order_add_attachment = AddOrderAttachmentResultSerializer(required=False, allow_null=True)  # 为订单增加附件


class AddOrderAttachmentResponseSerializer(GatewayResponseSerializer):
    data = AddOrderAttachmentPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddOrderAttachmentResponse if pb else None


# endregion

# region 追加订单历史备注


class UserNoteInputSerializer(MutationInput):
    source = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 来源
    message = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 内容

    mandatory = []


class AddHistoryInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    history_entry = UserNoteInputSerializer(required=False, allow_null=True)  # 备注

    mandatory = ["order_id"]


class AddOrderHistoryEntryRequestSerializer(MutationInput):
    data = AddHistoryInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddOrderHistoryEntryRequest if pb else None


class AddOrderHistoryEntryResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class AddOrderHistoryEntryPayloadSerializer(GatewayPayloadSerializer):
    order_add_history_entry = AddOrderHistoryEntryResultSerializer(required=False, allow_null=True)  # 追加订单历史备注


class AddOrderHistoryEntryResponseSerializer(GatewayResponseSerializer):
    data = AddOrderHistoryEntryPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddOrderHistoryEntryResponse if pb else None


# endregion

# region 向订单追加商品明细


class CreateLineItemInputSerializer(MutationInput):
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    partner_line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部明细编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 品名
    option_title = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 规格
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 可退货
    customs_value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关价值
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号

    mandatory = ["sku","partner_line_item_id","quantity","price"]


class AddLineItemsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    line_items = CreateLineItemInputSerializer(many=True, required=False, allow_null=True)  # 商品明细

    mandatory = ["order_id","line_items"]


class AddOrderLineItemsRequestSerializer(MutationInput):
    data = AddLineItemsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddOrderLineItemsRequest if pb else None


class AddOrderLineItemsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class AddOrderLineItemsPayloadSerializer(GatewayPayloadSerializer):
    order_add_line_items = AddOrderLineItemsResultSerializer(required=False, allow_null=True)  # 向订单追加商品明细


class AddOrderLineItemsResponseSerializer(GatewayResponseSerializer):
    data = AddOrderLineItemsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddOrderLineItemsResponse if pb else None


# endregion

# region 追加订单标签并保留原标签


class UpdateTagsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签列表

    mandatory = ["order_id"]


class AddOrderTagsRequestSerializer(MutationInput):
    data = UpdateTagsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.AddOrderTagsRequest if pb else None


class AddOrderTagsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class AddOrderTagsPayloadSerializer(GatewayPayloadSerializer):
    order_add_tags = AddOrderTagsResultSerializer(required=False, allow_null=True)  # 追加订单标签并保留原标签


class AddOrderTagsResponseSerializer(GatewayResponseSerializer):
    data = AddOrderTagsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.AddOrderTagsResponse if pb else None


# endregion

# region 批量为最多50个订单追加标签


class BulkUpdateTagsInputSerializer(MutationInput):
    orders_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 订单编号
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签

    mandatory = []


    def validate(self, attrs):
        """遵守每次最多 50 个订单的限制。"""
        attrs = super().validate(attrs)
        if len(attrs.get("orders_ids") or []) > 50:
            raise serializers.ValidationError({"orders_ids": "每次最多 50 个订单"})
        return attrs


class OperationErrorSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 操作错误码
    error = serializers.CharField(required=False, allow_null=True)  # 错误信息


class BulkAddOrderTagsRequestSerializer(MutationInput):
    data = BulkUpdateTagsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.BulkAddOrderTagsRequest if pb else None


class BulkAddOrderTagsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    errors = OperationErrorSerializer(many=True, required=False, allow_null=True)  # 写入结果


class BulkAddOrderTagsPayloadSerializer(GatewayPayloadSerializer):
    order_bulk_add_tags = BulkAddOrderTagsResultSerializer(required=False, allow_null=True)  # 批量为最多50个订单追加标签


class BulkAddOrderTagsResponseSerializer(GatewayResponseSerializer):
    data = BulkAddOrderTagsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.BulkAddOrderTagsResponse if pb else None


# endregion

# region 批量移除最多50个订单的指定标签


class BulkRemoveOrderTagsRequestSerializer(MutationInput):
    data = BulkUpdateTagsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.BulkRemoveOrderTagsRequest if pb else None


class BulkRemoveOrderTagsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    errors = OperationErrorSerializer(many=True, required=False, allow_null=True)  # 写入结果


class BulkRemoveOrderTagsPayloadSerializer(GatewayPayloadSerializer):
    order_bulk_remove_tags = BulkRemoveOrderTagsResultSerializer(required=False, allow_null=True)  # 批量移除最多50个订单的指定标签


class BulkRemoveOrderTagsResponseSerializer(GatewayResponseSerializer):
    data = BulkRemoveOrderTagsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.BulkRemoveOrderTagsResponse if pb else None


# endregion

# region 按订单编号取消订单


class CancelOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 取消原因
    cancel_on_platform = serializers.BooleanField(required=False, allow_null=True)  # 同步取消平台订单
    void_on_platform = serializers.BooleanField(required=False, allow_null=True)  # 同步平台作废
    force = serializers.BooleanField(required=False, allow_null=True)  # 强制取消

    mandatory = ["order_id"]


class CancelOrderRequestSerializer(MutationInput):
    data = CancelOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CancelOrderRequest if pb else None


class CancelOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class CancelOrderPayloadSerializer(GatewayPayloadSerializer):
    order_cancel = CancelOrderResultSerializer(required=False, allow_null=True)  # 按订单编号取消订单


class CancelOrderResponseSerializer(GatewayResponseSerializer):
    data = CancelOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CancelOrderResponse if pb else None


# endregion

# region 更换订单全部明细的仓库并清除待发货记录


class ChangeOrderWarehouseInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 目标仓库编号

    mandatory = ["order_id","warehouse_id"]


class ChangeOrderWarehouseRequestSerializer(MutationInput):
    data = ChangeOrderWarehouseInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.ChangeOrderWarehouseRequest if pb else None


class ChangeOrderWarehouseResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class ChangeOrderWarehousePayloadSerializer(GatewayPayloadSerializer):
    order_change_warehouse = ChangeOrderWarehouseResultSerializer(required=False, allow_null=True)  # 更换订单全部明细的仓库并清除待发货记录


class ChangeOrderWarehouseResponseSerializer(GatewayResponseSerializer):
    data = ChangeOrderWarehousePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ChangeOrderWarehouseResponse if pb else None


# endregion

# region 清空指定订单的全部标签


class UpdateOrderInputBaseSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号

    mandatory = ["order_id"]


class ClearOrderTagsRequestSerializer(MutationInput):
    data = UpdateOrderInputBaseSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.ClearOrderTagsRequest if pb else None


class ClearOrderTagsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class ClearOrderTagsPayloadSerializer(GatewayPayloadSerializer):
    order_clear_tags = ClearOrderTagsResultSerializer(required=False, allow_null=True)  # 清空指定订单的全部标签


class ClearOrderTagsResponseSerializer(GatewayResponseSerializer):
    data = ClearOrderTagsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ClearOrderTagsResponse if pb else None


# endregion

# region 创建订单及商品明细


class CreateShippingLinesInputSerializer(MutationInput):
    title = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 标题
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运输方式

    mandatory = ["title","price"]


class CreateOrderAddressInputSerializer(MutationInput):
    first_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名
    last_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 姓
    company = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 公司
    address1 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址一
    address2 = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 地址二
    city = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 城市
    state = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省
    state_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 州省代码
    zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家
    country_code = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家代码
    email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮箱
    phone = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 电话

    mandatory = []


class ThirdPartyShipperInputSerializer(MutationInput):
    zip = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮编
    account_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 账号
    country = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 国家

    mandatory = ["zip","account_number","country"]


class OrderNoteAttributeInputSerializer(MutationInput):
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名称
    value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 值

    mandatory = []


class HoldsInputSerializer(MutationInput):
    payment_hold = serializers.BooleanField(required=False, allow_null=True)  # 付款暂停
    operator_hold = serializers.BooleanField(required=False, allow_null=True)  # 操作暂停
    fraud_hold = serializers.BooleanField(required=False, allow_null=True)  # 欺诈暂停
    address_hold = serializers.BooleanField(required=False, allow_null=True)  # 地址暂停
    client_hold = serializers.BooleanField(required=False, allow_null=True)  # 客户暂停

    mandatory = []


class CreateOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部订单编号
    shop_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 店铺名
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单日期
    total_tax = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税额
    subtotal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 折扣总额
    total_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱名
    currency = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 币种
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 可发货
    insurance_amount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 保险金额
    shipping_lines = CreateShippingLinesInputSerializer(required=False, allow_null=True)  # 运费
    shipping_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 账单地址
    third_party_shipper = ThirdPartyShipperInputSerializer(required=False, allow_null=True)  # 第三方承运账户
    from_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发货人
    note_attributes = OrderNoteAttributeInputSerializer(many=True, required=False, allow_null=True)  # 备注属性
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签
    line_items = CreateLineItemInputSerializer(many=True, required=False, allow_null=True)  # 订单明细
    gift_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 赠言
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 需签名
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 需成人签名
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 酒类
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 投保
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆分
    custom_invoice_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票地址
    email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮箱
    profile = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配置
    packing_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 打包备注
    required_ship_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 要求发货时间
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货标签
    hold_until_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 暂停截止时间
    incoterms = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 贸易术语
    tax_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税种
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    holds = HoldsInputSerializer(required=False, allow_null=True)  # 暂停设置
    dry_ice_weight_in_lbs = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 干冰磅重
    ftr_exemption = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 豁免金额
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 服务点编号
    partner_source_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部来源

    mandatory = ["shipping_address","line_items"]
    formats = {"order_date":"ISODateTime","required_ship_date":"ISODateTime","hold_until_date":"ISODateTime","insurance_amount":"Decimal","ftr_exemption":"Decimal"}


    def validate(self, attrs):
        """订单至少需要一行明细。"""
        attrs = super().validate(attrs)
        if not attrs["line_items"]:
            raise serializers.ValidationError("订单明细不能为空")
        return attrs


class CreateOrderRequestSerializer(MutationInput):
    data = CreateOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateOrderRequest if pb else None


class CreateOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class CreateOrderPayloadSerializer(GatewayPayloadSerializer):
    order_create = CreateOrderResultSerializer(required=False, allow_null=True)  # 创建订单及商品明细


class CreateOrderResponseSerializer(GatewayResponseSerializer):
    data = CreateOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateOrderResponse if pb else None


# endregion

# region 创建自定义履约状态


class CreateOrderFulfillmentStatusInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 状态名称

    mandatory = ["name"]


    def validate_name(self, value):
        """只允许官方指定的 ASCII 字符，去掉首尾空白后最多 32 位。"""
        value = (value or "").strip()
        if not 1 <= len(value) <= 32 or not all(
            c.isascii() and (c.isalnum() or c in " _-") for c in value
        ):
            raise serializers.ValidationError("状态名只能包含英文、数字、空格、下划线或连字符，最多32位")
        return value


class CreateOrderFulfillmentStatusRequestSerializer(MutationInput):
    data = CreateOrderFulfillmentStatusInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.CreateOrderFulfillmentStatusRequest if pb else None


class CreateOrderFulfillmentStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    name = serializers.CharField(required=False, allow_null=True)  # 写入结果


class CreateOrderFulfillmentStatusPayloadSerializer(GatewayPayloadSerializer):
    order_fulfillment_status_create = CreateOrderFulfillmentStatusResultSerializer(required=False, allow_null=True)  # 创建自定义履约状态


class CreateOrderFulfillmentStatusResponseSerializer(GatewayResponseSerializer):
    data = CreateOrderFulfillmentStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.CreateOrderFulfillmentStatusResponse if pb else None


# endregion

# region 将一个或多个子订单合并到主订单


class MergeOrdersInputSerializer(MutationInput):
    master_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 主订单编号
    sub_order_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 子订单编号

    mandatory = ["master_order_id","sub_order_ids"]


class MergeOrdersRequestSerializer(MutationInput):
    data = MergeOrdersInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    def validate(self, attrs):
        """至少指定一个子订单。"""
        attrs = super().validate(attrs)
        if not attrs["data"]["sub_order_ids"]:
            raise serializers.ValidationError("至少提供一个子订单")
        return attrs

    class Meta:
        proto_class = pb.MergeOrdersRequest if pb else None


class MergeOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class MergeOrdersPayloadSerializer(GatewayPayloadSerializer):
    order_merge = MergeOrdersResultSerializer(required=False, allow_null=True)  # 将一个或多个子订单合并到主订单


class MergeOrdersResponseSerializer(GatewayResponseSerializer):
    data = MergeOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.MergeOrdersResponse if pb else None


# endregion

# region 按明细编号移除订单商品


class RemoveLineItemsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    line_item_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 明细编号

    mandatory = ["order_id"]


class RemoveOrderLineItemsRequestSerializer(MutationInput):
    data = RemoveLineItemsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.RemoveOrderLineItemsRequest if pb else None


class RemoveOrderLineItemsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class RemoveOrderLineItemsPayloadSerializer(GatewayPayloadSerializer):
    order_remove_line_items = RemoveOrderLineItemsResultSerializer(required=False, allow_null=True)  # 按明细编号移除订单商品


class RemoveOrderLineItemsResponseSerializer(GatewayResponseSerializer):
    data = RemoveOrderLineItemsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.RemoveOrderLineItemsResponse if pb else None


# endregion

# region 替换订单明细的商品编码


class SetLineItemSkuInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    old_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 原商品编码
    new_sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 新商品编码

    mandatory = ["order_id","old_sku","new_sku"]


class SetOrderLineItemSkuRequestSerializer(MutationInput):
    data = SetLineItemSkuInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.SetOrderLineItemSkuRequest if pb else None


class SetOrderLineItemSkuResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class SetOrderLineItemSkuPayloadSerializer(GatewayPayloadSerializer):
    order_set_line_item_sku = SetOrderLineItemSkuResultSerializer(required=False, allow_null=True)  # 替换订单明细的商品编码


class SetOrderLineItemSkuResponseSerializer(GatewayResponseSerializer):
    data = SetOrderLineItemSkuPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.SetOrderLineItemSkuResponse if pb else None


# endregion

# region 解除订单合并关系


class UnmergeOrdersInputSerializer(MutationInput):
    order_ids = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 订单编号

    mandatory = ["order_ids"]


class UnmergeOrdersRequestSerializer(MutationInput):
    data = UnmergeOrdersInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UnmergeOrdersRequest if pb else None


class UnmergeOrdersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UnmergeOrdersPayloadSerializer(GatewayPayloadSerializer):
    order_unmerge = UnmergeOrdersResultSerializer(required=False, allow_null=True)  # 解除订单合并关系


class UnmergeOrdersResponseSerializer(GatewayResponseSerializer):
    data = UnmergeOrdersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UnmergeOrdersResponse if pb else None


# endregion

# region 更新订单信息及地址


class UpdateOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    order_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单号
    partner_order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部订单编号
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    order_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单日期
    total_tax = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税额
    subtotal = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 小计
    total_discounts = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 折扣总额
    total_price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 总价
    box_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 箱名
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 可发货
    insurance_amount = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 保险金额
    required_ship_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 要求发货时间
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    shipping_lines = CreateShippingLinesInputSerializer(required=False, allow_null=True)  # 运费
    shipping_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 账单地址
    profile = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配置
    packing_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 打包备注
    note_attributes = OrderNoteAttributeInputSerializer(many=True, required=False, allow_null=True)  # 备注属性
    tags = serializers.ListField(child=serializers.CharField(allow_blank=True, trim_whitespace=False), required=False, allow_null=True)  # 标签
    gift_note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 赠言
    gift_invoice = serializers.BooleanField(required=False, allow_null=True)  # 礼品发票
    require_signature = serializers.BooleanField(required=False, allow_null=True)  # 需签名
    adult_signature_required = serializers.BooleanField(required=False, allow_null=True)  # 需成人签名
    alcohol = serializers.BooleanField(required=False, allow_null=True)  # 酒类
    insurance = serializers.BooleanField(required=False, allow_null=True)  # 投保
    allow_partial = serializers.BooleanField(required=False, allow_null=True)  # 允许部分履约
    allow_split = serializers.BooleanField(required=False, allow_null=True)  # 允许拆分
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    hold_until_date = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 暂停截止时间
    incoterms = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 贸易术语
    tax_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税号
    tax_type = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 税种
    history_entry = UserNoteInputSerializer(required=False, allow_null=True)  # 历史备注
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    custom_invoice_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 发票地址
    auto_print_return_label = serializers.BooleanField(required=False, allow_null=True)  # 自动打印退货标签
    dry_ice_weight_in_lbs = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 干冰磅重
    ftr_exemption = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 豁免金额
    address_is_business = serializers.BooleanField(required=False, allow_null=True)  # 商业地址
    tote_qa = serializers.BooleanField(required=False, allow_null=True)  # 周转箱质检
    do_not_print_invoice = serializers.BooleanField(required=False, allow_null=True)  # 不打印发票
    ignore_payment_capture_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略扣款错误
    service_point_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 服务点编号
    partner_source_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部来源

    mandatory = ["order_id"]
    formats = {"order_date":"ISODateTime","required_ship_date":"ISODateTime","hold_until_date":"ISODateTime","insurance_amount":"Decimal","ftr_exemption":"Decimal"}


class UpdateOrderRequestSerializer(MutationInput):
    data = UpdateOrderInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateOrderRequest if pb else None


class UpdateOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UpdateOrderPayloadSerializer(GatewayPayloadSerializer):
    order_update = UpdateOrderResultSerializer(required=False, allow_null=True)  # 更新订单信息及地址


class UpdateOrderResponseSerializer(GatewayResponseSerializer):
    data = UpdateOrderPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateOrderResponse if pb else None


# endregion

# region 更新订单履约状态


class UpdateOrderFulfillmentStatusInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    remove_inventory = serializers.BooleanField(required=False, allow_null=True)  # 扣减库存
    reason = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 原因
    cancel_on_platform = serializers.BooleanField(required=False, allow_null=True)  # 同步平台取消
    void_on_platform = serializers.BooleanField(required=False, allow_null=True)  # 同步平台作废

    mandatory = ["order_id","fulfillment_status"]


class UpdateOrderFulfillmentStatusRequestSerializer(MutationInput):
    data = UpdateOrderFulfillmentStatusInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    def validate(self, attrs):
        """平台取消和作废参数只适用于已取消状态。"""
        attrs = super().validate(attrs)
        data = attrs["data"]
        if data["fulfillment_status"] != "canceled" and {"cancel_on_platform", "void_on_platform"} & data.keys():
            raise serializers.ValidationError("仅 canceled 状态允许指定平台取消或作废参数")
        return attrs

    class Meta:
        proto_class = pb.UpdateOrderFulfillmentStatusRequest if pb else None


class UpdateOrderFulfillmentStatusResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UpdateOrderFulfillmentStatusPayloadSerializer(GatewayPayloadSerializer):
    order_update_fulfillment_status = UpdateOrderFulfillmentStatusResultSerializer(required=False, allow_null=True)  # 更新订单履约状态


class UpdateOrderFulfillmentStatusResponseSerializer(GatewayResponseSerializer):
    data = UpdateOrderFulfillmentStatusPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateOrderFulfillmentStatusResponse if pb else None


# endregion

# region 设置或解除订单暂停标志


class UpdateOrderHoldsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    payment_hold = serializers.BooleanField(required=False, allow_null=True)  # 付款暂停
    operator_hold = serializers.BooleanField(required=False, allow_null=True)  # 操作暂停
    fraud_hold = serializers.BooleanField(required=False, allow_null=True)  # 欺诈暂停
    address_hold = serializers.BooleanField(required=False, allow_null=True)  # 地址暂停
    client_hold = serializers.BooleanField(required=False, allow_null=True)  # 客户暂停

    mandatory = ["order_id"]


class UpdateOrderHoldsRequestSerializer(MutationInput):
    data = UpdateOrderHoldsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateOrderHoldsRequest if pb else None


class UpdateOrderHoldsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UpdateOrderHoldsPayloadSerializer(GatewayPayloadSerializer):
    order_update_holds = UpdateOrderHoldsResultSerializer(required=False, allow_null=True)  # 设置或解除订单暂停标志


class UpdateOrderHoldsResponseSerializer(GatewayResponseSerializer):
    data = UpdateOrderHoldsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateOrderHoldsResponse if pb else None


# endregion

# region 按明细编号更新订单中的商品


class UpdateLineItemInputSerializer(MutationInput):
    id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 明细编号
    partner_line_item_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 外部明细编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    price = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 价格
    product_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品名称
    option_title = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 规格
    fulfillment_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 履约状态
    quantity_pending_fulfillment = serializers.IntegerField(required=False, allow_null=True)  # 待履约数量
    custom_options = DynamicValueField(required=False, allow_null=True)  # 自定义选项
    custom_barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 自定义条码
    eligible_for_return = serializers.BooleanField(required=False, allow_null=True)  # 可退货
    customs_value = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 报关价值
    warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 仓库编号
    barcode = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 条码

    mandatory = ["id"]


class UpdateLineItemsInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单编号
    line_items = UpdateLineItemInputSerializer(many=True, required=False, allow_null=True)  # 明细列表

    mandatory = ["order_id"]


class UpdateOrderLineItemsRequestSerializer(MutationInput):
    data = UpdateLineItemsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateOrderLineItemsRequest if pb else None


class UpdateOrderLineItemsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UpdateOrderLineItemsPayloadSerializer(GatewayPayloadSerializer):
    order_update_line_items = UpdateOrderLineItemsResultSerializer(required=False, allow_null=True)  # 按明细编号更新订单中的商品


class UpdateOrderLineItemsResponseSerializer(GatewayResponseSerializer):
    data = UpdateOrderLineItemsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateOrderLineItemsResponse if pb else None


# endregion

# region 替换订单全部标签


class UpdateOrderTagsRequestSerializer(MutationInput):
    data = UpdateTagsInputSerializer(required=False, allow_null=True)  # 写入参数

    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateOrderTagsRequest if pb else None


class UpdateOrderTagsResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    order = OrderSerializer(required=False, allow_null=True)  # 写入结果


class UpdateOrderTagsPayloadSerializer(GatewayPayloadSerializer):
    order_update_tags = UpdateOrderTagsResultSerializer(required=False, allow_null=True)  # 替换订单全部标签


class UpdateOrderTagsResponseSerializer(GatewayResponseSerializer):
    data = UpdateOrderTagsPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.UpdateOrderTagsResponse if pb else None


# endregion


# region 执行订单履约

class ShippedLineItemInputSerializer(MutationInput):
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    sku = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 商品编码
    mandatory = ('quantity', 'sku')


class FulfillOrderDimensionsInputSerializer(MutationInput):
    weight = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 重量，官方为字符串
    height = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 高度
    width = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 宽度
    length = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 长度
    mandatory = ()


class ShippedPackagesInputSerializer(MutationInput):
    address = CreateOrderAddressInputSerializer(required=False, allow_null=True)  # 地址
    carrier = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 承运商
    method = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 配送方式
    tracking_number = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 运单号
    tracking_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 物流追踪链接
    label_url = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 面单地址
    cost = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 成本
    line_items = ShippedLineItemInputSerializer(many=True, required=False, allow_null=True)  # 采购明细
    dimensions = FulfillOrderDimensionsInputSerializer(required=False, allow_null=True)  # 尺寸
    mandatory = ('address', 'carrier', 'method')


class FulfillOrderInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户编号
    order_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 订单ID
    tote_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 周转箱ID
    packages = ShippedPackagesInputSerializer(many=True, required=False, allow_null=True)  # 包裹
    notify_customer_via_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 平台通知客户
    notify_customer_via_store = serializers.BooleanField(required=False, allow_null=True)  # 店铺通知客户
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    note = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 备注
    mandatory = ('order_id', 'tote_id', 'packages')

class FulfillOrderRequestSerializer(MutationInput):
    data = FulfillOrderInputSerializer(required=False, allow_null=True)  # 业务数据
    mandatory = ('data',)

    class Meta:
        proto_class = pb.FulfillOrderRequest if pb else None


class FulfillOrderAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class FulfillOrderPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class FulfillOrderShippedLineItemLotSerializer(ShippedLineItemLotSerializer):
    """复用 ShippedLineItemLotSerializer 的同构字段。"""


class FulfillOrderLineItemSerialNumberSerializer(LineItemSerialNumberSerializer):
    """复用 LineItemSerialNumberSerializer 的同构字段。"""


class FulfillOrderDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class FulfillOrderDangerousGoodsCodeSerializer(DangerousGoodsCodeSerializer):
    """复用 DangerousGoodsCodeSerializer 的同构字段。"""


class FulfilledOrderBoundaryAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


class FulfilledOrderBoundaryPageInfoSerializer(PageInfoSerializer):
    """复用 PageInfoSerializer 的同构字段。"""


class FulfillOrderProducta42d3204Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码


class FulfillOrderProductEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderProducta42d3204Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderProductEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouseSerializer(proto_serializers.ProtoSerializer):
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
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = FulfilledOrderBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class FulfilledOrderBoundaryProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    barcode = serializers.CharField(required=False, allow_null=True)  # 条码
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态


class FulfilledOrderBoundaryWarehouseProductInboundSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class FulfilledOrderBoundaryWarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryWarehouseProductInboundSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderWarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfilledOrderBoundaryWarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfilledOrderBoundaryItemLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    loose_quantity = serializers.IntegerField(required=False, allow_null=True)  # 散件数量
    allocated_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已分配数量


class FulfilledOrderBoundaryItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfilledOrderBoundaryItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouseProductSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = FulfillOrderWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = FulfillOrderWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = FulfillOrderItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class FulfillOrderFbaInventorySerializer(FbaInventorySerializer):
    """复用 FbaInventorySerializer 的同构字段。"""


class FulfillOrderProductImageSerializer(ProductImageSerializer):
    """复用 ProductImageSerializer 的同构字段。"""


class FulfillOrderProductVendorSerializer(ProductVendorSerializer):
    """复用 ProductVendorSerializer 的同构字段。"""


class FulfillOrderKitComponentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    product = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品


class FulfillOrderAssemblyComponentSerializer(AssemblyComponentSerializer):
    """复用 AssemblyComponentSerializer 的同构字段。"""


class FulfillOrderCaseSerializer(CaseSerializer):
    """复用 CaseSerializer 的同构字段。"""


class FulfillOrderProductSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfillOrderDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = FulfillOrderDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = FulfillOrderWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FulfillOrderFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = FulfillOrderProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = FulfillOrderProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = FulfilledOrderBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = FulfillOrderKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = FulfillOrderAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = FulfillOrderCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class FulfilledOrderBoundaryLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class FulfillOrderLocationTypeSerializer(LocationTypeSerializer):
    """复用 LocationTypeSerializer 的同构字段。"""


class FulfillOrderLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码


class FulfilledOrderBoundaryLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfilledOrderBoundaryLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = FulfillOrderLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = FulfillOrderDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = FulfilledOrderBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = FulfillOrderLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class FulfillOrderTotePickSerializer(proto_serializers.ProtoSerializer):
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
    line_item = FulfilledOrderBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = FulfillOrderLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class FulfillOrderLineItemSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = FulfillOrderShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = FulfillOrderLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = FulfillOrderProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = FulfillOrderDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = FulfillOrderTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class FulfilledOrderBoundaryLocationTypeSerializer(LocationTypeSerializer):
    """复用 LocationTypeSerializer 的同构字段。"""


class FulfilledOrderBoundaryDimensionsSerializer(DimensionsSerializer):
    """复用 DimensionsSerializer 的同构字段。"""


class FulfilledOrderBoundaryLotSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    expires_at = serializers.CharField(required=False, allow_null=True)  # 到期时间
    received_at = serializers.CharField(required=False, allow_null=True)  # 收货时间
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪


class FulfillOrderLotEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryLotSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryLotConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderLotEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLocation45eb395eSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    type = FulfilledOrderBoundaryLocationTypeSerializer(required=False, allow_null=True)  # 类型
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售
    is_hospital = serializers.BooleanField(required=False, allow_null=True)  # 是否异常处理库位
    staging = serializers.BooleanField(required=False, allow_null=True)  # 是否批发暂存区
    is_cart = serializers.BooleanField(required=False, allow_null=True)  # 是否拣货车
    pick_priority = serializers.IntegerField(required=False, allow_null=True)  # 拣货优先级
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    length = serializers.CharField(required=False, allow_null=True)  # 长度
    width = serializers.CharField(required=False, allow_null=True)  # 宽度
    height = serializers.CharField(required=False, allow_null=True)  # 高度
    max_weight = serializers.CharField(required=False, allow_null=True)  # 最大重量
    temperature = serializers.CharField(required=False, allow_null=True)  # 温度
    products = FulfilledOrderBoundaryProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页
    last_counted = serializers.CharField(required=False, allow_null=True)  # 最近盘点时间
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    expiration_lots = FulfilledOrderBoundaryLotConnectionSerializer(required=False, allow_null=True)  # 关联批次


class FulfillOrderLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderLocation45eb395eSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderPurchaseOrderLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    quantity_received = serializers.IntegerField(required=False, allow_null=True)  # 已收数量
    quantity_rejected = serializers.IntegerField(required=False, allow_null=True)  # 拒收数量


class FulfillOrderPurchaseOrderLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderPurchaseOrderLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryPurchaseOrderLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderPurchaseOrderLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderPurchaseOrderAttachmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    url = serializers.CharField(required=False, allow_null=True)  # 链接
    filename = serializers.CharField(required=False, allow_null=True)  # 文件名
    file_type = serializers.CharField(required=False, allow_null=True)  # 文件类型
    file_size = serializers.IntegerField(required=False, allow_null=True)  # 大小


class FulfillOrderPurchaseOrderAttachmentEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderPurchaseOrderAttachmentSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryPurchaseOrderAttachmentConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderPurchaseOrderAttachmentEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfilledOrderBoundaryVendorSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    account_number = serializers.CharField(required=False, allow_null=True)  # 账户号码
    currency = serializers.CharField(required=False, allow_null=True)  # 币种


class FulfilledOrderBoundaryWarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态


class FulfillOrderPurchaseOrderTrackingNumberSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    carrier_id = serializers.CharField(required=False, allow_null=True)  # 承运商编号
    carrier_value = serializers.CharField(required=False, allow_null=True)  # 承运商标识
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号


class FulfillOrderPurchaseOrderTrackingNumberEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderPurchaseOrderTrackingNumberSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryPurchaseOrderTrackingNumberConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderPurchaseOrderTrackingNumberEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderPurchaseOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    po_date = serializers.CharField(required=False, allow_null=True)  # 采购日期
    date_closed = serializers.CharField(required=False, allow_null=True)  # 关闭日期
    arrived_at = serializers.CharField(required=False, allow_null=True)  # 到货时间
    packing_note = serializers.CharField(required=False, allow_null=True)  # 包装备注
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态
    po_note = serializers.CharField(required=False, allow_null=True)  # 采购备注
    description = serializers.CharField(required=False, allow_null=True)  # 说明
    partner_order_number = serializers.CharField(required=False, allow_null=True)  # 合作方订单号
    subtotal = serializers.CharField(required=False, allow_null=True)  # 小计
    discount = serializers.CharField(required=False, allow_null=True)  # 折扣
    total_price = serializers.CharField(required=False, allow_null=True)  # 总价
    tax = serializers.CharField(required=False, allow_null=True)  # 税额
    shipping_method = serializers.CharField(required=False, allow_null=True)  # 配送方式
    shipping_carrier = serializers.CharField(required=False, allow_null=True)  # 承运商
    shipping_name = serializers.CharField(required=False, allow_null=True)  # 配送名称
    shipping_price = serializers.CharField(required=False, allow_null=True)  # 运费
    tracking_number = serializers.CharField(required=False, allow_null=True)  # 运单号
    pdf = serializers.CharField(required=False, allow_null=True)  # PDF文件
    images = serializers.CharField(required=False, allow_null=True)  # 图片
    payment_method = serializers.CharField(required=False, allow_null=True)  # 支付方式
    payment_due_by = serializers.CharField(required=False, allow_null=True)  # 付款截止时间
    payment_note = serializers.CharField(required=False, allow_null=True)  # 付款备注
    locking = serializers.CharField(required=False, allow_null=True)  # 锁定状态
    locked_by_user_id = serializers.CharField(required=False, allow_null=True)  # 锁定人ID
    line_items = FulfilledOrderBoundaryPurchaseOrderLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    attachments = FulfilledOrderBoundaryPurchaseOrderAttachmentConnectionSerializer(required=False, allow_null=True)  # 附件
    vendor = FulfilledOrderBoundaryVendorSerializer(required=False, allow_null=True)  # 供应商
    warehouse = FulfilledOrderBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    origin_of_shipment = serializers.CharField(required=False, allow_null=True)  # 发货地
    tracking_numbers = FulfilledOrderBoundaryPurchaseOrderTrackingNumberConnectionSerializer(required=False, allow_null=True)  # 运单
    ship_date = serializers.CharField(required=False, allow_null=True)  # 发货日期


class FulfillOrderPurchaseOrderEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderPurchaseOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderPurchaseOrderConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderPurchaseOrderEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLot330bfa42Serializer(proto_serializers.ProtoSerializer):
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
    locations = FulfillOrderLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = FulfillOrderPurchaseOrderConnectionSerializer(required=False, allow_null=True)  # 采购单


class FulfillOrderShipmentLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = FulfillOrderLineItemSerializer(required=False, allow_null=True)  # 订单明细
    lot = FulfillOrderLot330bfa42Serializer(required=False, allow_null=True)  # 批次
    lots = FulfillOrderShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class FulfillOrderShipmentLineItemEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderShipmentLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderShipmentLineItemConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfillOrderPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderShipmentLineItemEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLabelResourceSerializer(LabelResourceSerializer):
    """复用 LabelResourceSerializer 的同构字段。"""


class FulfillOrderShippingLinesSerializer(ShippingLinesSerializer):
    """复用 ShippingLinesSerializer 的同构字段。"""


class FulfillOrderOrderAddressSerializer(OrderAddressSerializer):
    """复用 OrderAddressSerializer 的同构字段。"""


class FulfillOrderWarehouseProductInboundSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    po_id = serializers.CharField(required=False, allow_null=True)  # 采购单编号
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class FulfillOrderWarehouseProductInboundEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderWarehouseProductInboundSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryWarehouseProductInboundConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderWarehouseProductInboundEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderItemLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    location_id = serializers.CharField(required=False, allow_null=True)  # 库位编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class FulfillOrderItemLocationEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderItemLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfilledOrderBoundaryItemLocationConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderItemLocationEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouseProductbb65456eSerializer(proto_serializers.ProtoSerializer):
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
    warehouse = FulfilledOrderBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = FulfilledOrderBoundaryWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = FulfilledOrderBoundaryItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class FulfillOrderProductc52eecb5Serializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = FulfillOrderDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = FulfillOrderWarehouseProductbb65456eSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FulfillOrderFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = FulfillOrderProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = FulfillOrderProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = FulfilledOrderBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = FulfillOrderKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = FulfillOrderAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = FulfillOrderCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class FulfillOrderTotePicke5a1b5f2Serializer(proto_serializers.ProtoSerializer):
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
    line_item = FulfilledOrderBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = FulfillOrderLocation45eb395eSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class FulfillOrderLineItem3f4a6cc2Serializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = FulfillOrderShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = FulfillOrderLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = FulfillOrderProductc52eecb5Serializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = FulfillOrderDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = FulfillOrderTotePicke5a1b5f2Serializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class FulfillOrderLineItemQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderLineItem3f4a6cc2Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderLineItemQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderLineItemQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class FulfillOrderAuthorizationSerializer(AuthorizationSerializer):
    """复用 AuthorizationSerializer 的同构字段。"""


class FulfillOrderOrderHoldsSerializer(OrderHoldsSerializer):
    """复用 OrderHoldsSerializer 的同构字段。"""


class FulfilledOrderBoundaryShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成


class FulfillOrderProductEdged469495fSerializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderProductConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderProductEdged469495fSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouse1ba27625Serializer(proto_serializers.ProtoSerializer):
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
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = FulfillOrderProductConnectionSerializer(required=False, allow_null=True)  # 仓库商品分页


class FulfillOrderReturnLineItemSerializer(proto_serializers.ProtoSerializer):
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
    line_item = FulfillOrderLineItem3f4a6cc2Serializer(required=False, allow_null=True)  # 订单明细
    product = FulfillOrderProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = FulfillOrderWarehouse1ba27625Serializer(required=False, allow_null=True)  # 仓库


class FulfilledOrderBoundaryOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号


class FulfillOrderReturnExchangeItemSerializer(ReturnExchangeItemSerializer):
    """复用 ReturnExchangeItemSerializer 的同构字段。"""


class FulfilledOrderBoundaryReturnSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class FulfillOrderReturnExchangeSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    exchange_order_id = serializers.CharField(required=False, allow_null=True)  # 换货订单ID
    return_id = serializers.CharField(required=False, allow_null=True)  # 退货单ID
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    exchange_order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 换货订单
    exchange_items = FulfillOrderReturnExchangeItemSerializer(many=True, required=False, allow_null=True)  # 换货明细
    original_return = FulfilledOrderBoundaryReturnSerializer(required=False, allow_null=True)  # 原退货单


class FulfillOrderReturnHistorySerializer(ReturnHistorySerializer):
    """复用 ReturnHistorySerializer 的同构字段。"""


class FulfillOrderReturnAttachmentSerializer(ReturnAttachmentSerializer):
    """复用 ReturnAttachmentSerializer 的同构字段。"""


class FulfillOrderReturnSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = FulfillOrderReturnLineItemSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = FulfillOrderReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = FulfillOrderReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = FulfillOrderReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class FulfillOrderOrderLineItemAllocationSerializer(OrderLineItemAllocationSerializer):
    """复用 OrderLineItemAllocationSerializer 的同构字段。"""


class FulfillOrderOrderWarehouseAllocationSerializer(proto_serializers.ProtoSerializer):
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    allocated_at = serializers.CharField(required=False, allow_null=True)  # 分配时间
    allocation_reference = serializers.CharField(required=False, allow_null=True)  # 分配参考号
    ready_to_ship = serializers.BooleanField(required=False, allow_null=True)  # 是否可发货
    line_items = FulfillOrderOrderLineItemAllocationSerializer(many=True, required=False, allow_null=True)  # 采购明细
    is_locked = serializers.BooleanField(required=False, allow_null=True)  # 是否锁定


class FulfillOrderOrderThirdPartyShipperSerializer(OrderThirdPartyShipperSerializer):
    """复用 OrderThirdPartyShipperSerializer 的同构字段。"""


class FulfillOrderOrderHistorySerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    order_number = serializers.CharField(required=False, allow_null=True)  # 订单号
    information = serializers.CharField(required=False, allow_null=True)  # 操作信息
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 订单


class FulfillOrderMergedOrderSerializer(MergedOrderSerializer):
    """复用 MergedOrderSerializer 的同构字段。"""


class FulfillOrderOrderAttachmentQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = OrderAttachmentQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class FulfilledOrderBoundaryShippedLineItemLotSerializer(ShippedLineItemLotSerializer):
    """复用 ShippedLineItemLotSerializer 的同构字段。"""


class FulfilledOrderBoundaryLineItemSerialNumberSerializer(LineItemSerialNumberSerializer):
    """复用 LineItemSerialNumberSerializer 的同构字段。"""


class FulfilledOrderBoundaryDangerousGoodsCodeSerializer(DangerousGoodsCodeSerializer):
    """复用 DangerousGoodsCodeSerializer 的同构字段。"""


class FulfilledOrderBoundaryTotePickSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    tote_id = serializers.CharField(required=False, allow_null=True)  # 周转箱ID
    current = serializers.IntegerField(required=False, allow_null=True)  # 当前值
    picked_quantity = serializers.IntegerField(required=False, allow_null=True)  # 已拣数量
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    inventory_bin = serializers.CharField(required=False, allow_null=True)  # 库存货位
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间


class FulfillOrderLineItemd0f66febSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = FulfilledOrderBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = FulfilledOrderBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = FulfilledOrderBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = FulfilledOrderBoundaryTotePickSerializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class FulfillOrderStagedInventoryItemTypeSerializer(StagedInventoryItemTypeSerializer):
    """复用 StagedInventoryItemTypeSerializer 的同构字段。"""


class FulfillOrderWholesaleLineItemSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item = FulfillOrderLineItemd0f66febSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = FulfillOrderStagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class FulfillOrderWholesaleLineItemsQuerySpecEdgeSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderWholesaleLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderWholesaleLineItemsQuerySpecConnectionSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderWholesaleLineItemsQuerySpecEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class FulfillOrderWholesaleOrderSerializer(proto_serializers.ProtoSerializer):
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
    order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = FulfillOrderWholesaleLineItemsQuerySpecConnectionSerializer(required=False, allow_null=True)  # 批发商品明细


class FulfillOrderOrderSerializer(proto_serializers.ProtoSerializer):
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
    shipping_lines = FulfillOrderShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = FulfillOrderOrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = FulfillOrderOrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = FulfillOrderLineItemQuerySpecConnectionSerializer(required=False, allow_null=True)  # 采购明细
    authorizations = FulfillOrderAuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = FulfillOrderOrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = FulfilledOrderBoundaryShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = FulfillOrderReturnSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = FulfillOrderOrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = FulfillOrderOrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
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
    order_history = FulfillOrderOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = FulfillOrderMergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = FulfillOrderOrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = FulfillOrderWholesaleOrderSerializer(required=False, allow_null=True)  # 批发订单


class FulfilledOrderBoundaryLocationSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    zone = serializers.CharField(required=False, allow_null=True)  # 分区
    pickable = serializers.BooleanField(required=False, allow_null=True)  # 可拣货
    sellable = serializers.BooleanField(required=False, allow_null=True)  # 可销售


class FulfillOrderLocationEdged7411932Serializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryLocationSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderLocationConnection3ba7f330Serializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderLocationEdged7411932Serializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfilledOrderBoundaryPurchaseOrderSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    po_number = serializers.CharField(required=False, allow_null=True)  # 采购单号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    vendor_id = serializers.CharField(required=False, allow_null=True)  # 供应商编号
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    fulfillment_status = serializers.CharField(required=False, allow_null=True)  # 履约状态


class FulfillOrderPurchaseOrderEdge799114a9Serializer(proto_serializers.ProtoSerializer):
    node = FulfilledOrderBoundaryPurchaseOrderSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderPurchaseOrderConnection1f5ee018Serializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderPurchaseOrderEdge799114a9Serializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLotede7b774Serializer(proto_serializers.ProtoSerializer):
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
    locations = FulfillOrderLocationConnection3ba7f330Serializer(required=False, allow_null=True)  # 库位盘点进度
    purchase_orders = FulfillOrderPurchaseOrderConnection1f5ee018Serializer(required=False, allow_null=True)  # 采购单


class FulfillOrderShipmentLineIteme5b970e5Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item_id = serializers.CharField(required=False, allow_null=True)  # 明细ID
    shipment_id = serializers.CharField(required=False, allow_null=True)  # 发货单ID
    shipping_label_id = serializers.CharField(required=False, allow_null=True)  # 面单ID
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量
    line_item = FulfillOrderLineItem3f4a6cc2Serializer(required=False, allow_null=True)  # 订单明细
    lot = FulfillOrderLotede7b774Serializer(required=False, allow_null=True)  # 批次
    lots = FulfilledOrderBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 批次列表


class FulfillOrderShipmentLineItemEdge08f21210Serializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderShipmentLineIteme5b970e5Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderShipmentLineItemConnection61544602Serializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderShipmentLineItemEdge08f21210Serializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderLastMileLabelSerializer(LastMileLabelSerializer):
    """复用 LastMileLabelSerializer 的同构字段。"""


class FulfillOrderShippingLabelSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    label = FulfillOrderLabelResourceSerializer(required=False, allow_null=True)  # 标签
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    order = FulfillOrderOrderSerializer(required=False, allow_null=True)  # 订单
    shipment_line_items = FulfillOrderShipmentLineItemConnection61544602Serializer(required=False, allow_null=True)  # 发货明细
    package_number = serializers.IntegerField(required=False, allow_null=True)  # 包裹编号
    parcelview_url = serializers.CharField(required=False, allow_null=True)  # 包裹查看链接
    packing_photo_url = serializers.CharField(required=False, allow_null=True)  # 打包照片链接
    packer_name = serializers.CharField(required=False, allow_null=True)  # 打包员
    packing_method = serializers.CharField(required=False, allow_null=True)  # 打包方式
    tracking_status = serializers.CharField(required=False, allow_null=True)  # 物流状态
    in_shipping_container = serializers.BooleanField(required=False, allow_null=True)  # 是否在运输容器内
    shipping_container_id = serializers.CharField(required=False, allow_null=True)  # 运输容器ID
    last_mile_labels = FulfillOrderLastMileLabelSerializer(required=False, allow_null=True)  # 末端配送面单
    serial_numbers = FulfilledOrderBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表


class FulfillOrderWarehouseProductda187cf8Serializer(proto_serializers.ProtoSerializer):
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
    warehouse = FulfilledOrderBoundaryWarehouseSerializer(required=False, allow_null=True)  # 仓库
    product = FulfilledOrderBoundaryProductSerializer(required=False, allow_null=True)  # 仓库商品
    inbounds = FulfillOrderWarehouseProductInboundConnectionSerializer(required=False, allow_null=True)  # 入库记录
    locations = FulfillOrderItemLocationConnectionSerializer(required=False, allow_null=True)  # 库位盘点进度


class FulfillOrderProducte56ecf3dSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = FulfilledOrderBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = FulfillOrderWarehouseProductda187cf8Serializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FulfillOrderFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = FulfillOrderProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = FulfillOrderProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = FulfilledOrderBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = FulfillOrderKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = FulfillOrderAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = FulfillOrderCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class FulfillOrderProductEdgee947e005Serializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderProducte56ecf3dSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderProductConnectionca2f9b9cSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderProductEdgee947e005Serializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouse8cfcc986Serializer(proto_serializers.ProtoSerializer):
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
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = FulfillOrderProductConnectionca2f9b9cSerializer(required=False, allow_null=True)  # 仓库商品分页


class FulfillOrderLineItemQuerySpecEdgea88709dfSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderLineItemSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderLineItemQuerySpecConnectionfe691d50Serializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderLineItemQuerySpecEdgea88709dfSerializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class FulfilledOrderBoundaryWarehouseProductSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    warehouse_identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    on_hand = serializers.IntegerField(required=False, allow_null=True)  # 在库量
    available = serializers.IntegerField(required=False, allow_null=True)  # 可用量
    allocated = serializers.IntegerField(required=False, allow_null=True)  # 已分配量
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态


class FulfilledOrderBoundaryFbaInventorySerializer(FbaInventorySerializer):
    """复用 FbaInventorySerializer 的同构字段。"""


class FulfilledOrderBoundaryProductImageSerializer(ProductImageSerializer):
    """复用 ProductImageSerializer 的同构字段。"""


class FulfilledOrderBoundaryProductVendorSerializer(ProductVendorSerializer):
    """复用 ProductVendorSerializer 的同构字段。"""


class FulfilledOrderBoundaryKitComponentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    sku = serializers.CharField(required=False, allow_null=True)  # 商品编码
    quantity = serializers.IntegerField(required=False, allow_null=True)  # 数量


class FulfilledOrderBoundaryAssemblyComponentSerializer(AssemblyComponentSerializer):
    """复用 AssemblyComponentSerializer 的同构字段。"""


class FulfilledOrderBoundaryCaseSerializer(CaseSerializer):
    """复用 CaseSerializer 的同构字段。"""


class FulfillOrderProduct184bf4b7Serializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    tariff_code = serializers.CharField(required=False, allow_null=True)  # 关税编码
    kit = serializers.BooleanField(required=False, allow_null=True)  # 是否套装
    kit_build = serializers.BooleanField(required=False, allow_null=True)  # 是否组套
    no_air = serializers.BooleanField(required=False, allow_null=True)  # 禁止空运
    dangerous_goods_code = FulfilledOrderBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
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
    warehouse_products = FulfilledOrderBoundaryWarehouseProductSerializer(many=True, required=False, allow_null=True)  # 按仓库、商品、客户及变更时间查询仓库商品首页
    fba_inventory = FulfilledOrderBoundaryFbaInventorySerializer(many=True, required=False, allow_null=True)  # 亚马逊物流库存
    images = FulfilledOrderBoundaryProductImageSerializer(many=True, required=False, allow_null=True)  # 图片
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    vendors = FulfilledOrderBoundaryProductVendorSerializer(many=True, required=False, allow_null=True)  # 查询供应商首页及地址
    components = FulfilledOrderBoundaryProductSerializer(many=True, required=False, allow_null=True)  # 组件
    kit_components = FulfilledOrderBoundaryKitComponentSerializer(many=True, required=False, allow_null=True)  # 套装组件
    assembly_components = FulfilledOrderBoundaryAssemblyComponentSerializer(many=True, required=False, allow_null=True)  # 组装组件
    cases = FulfilledOrderBoundaryCaseSerializer(many=True, required=False, allow_null=True)  # 箱规


class FulfillOrderProductEdgefdf2ec9eSerializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderProduct184bf4b7Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderProductConnectiona400deecSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderProductEdgefdf2ec9eSerializer(many=True, required=False, allow_null=True)  # 分页明细


class FulfillOrderWarehouse559d809cSerializer(proto_serializers.ProtoSerializer):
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
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 面单地址
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    products = FulfillOrderProductConnectiona400deecSerializer(required=False, allow_null=True)  # 仓库商品分页


class FulfillOrderReturnLineItem015e665aSerializer(proto_serializers.ProtoSerializer):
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
    line_item = FulfillOrderLineItemSerializer(required=False, allow_null=True)  # 订单明细
    product = FulfillOrderProductSerializer(required=False, allow_null=True)  # 仓库商品
    warehouse = FulfillOrderWarehouse559d809cSerializer(required=False, allow_null=True)  # 仓库


class FulfillOrderReturnc1f18b4eSerializer(proto_serializers.ProtoSerializer):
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
    dimensions = FulfilledOrderBoundaryDimensionsSerializer(required=False, allow_null=True)  # 尺寸
    address = FulfilledOrderBoundaryAddressSerializer(required=False, allow_null=True)  # 地址
    line_items = FulfillOrderReturnLineItem015e665aSerializer(many=True, required=False, allow_null=True)  # 采购明细
    total_items_expected = serializers.IntegerField(required=False, allow_null=True)  # 预计退货总数
    total_items_received = serializers.IntegerField(required=False, allow_null=True)  # 实收总数
    total_items_restocked = serializers.IntegerField(required=False, allow_null=True)  # 重新入库总数
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    display_issue_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否显示退款操作
    order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    exchanges = FulfillOrderReturnExchangeSerializer(many=True, required=False, allow_null=True)  # 换货记录
    return_history = FulfillOrderReturnHistorySerializer(many=True, required=False, allow_null=True)  # 退货历史
    attachments = FulfillOrderReturnAttachmentSerializer(many=True, required=False, allow_null=True)  # 附件


class FulfillOrderTotePickec48e7d7Serializer(proto_serializers.ProtoSerializer):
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
    line_item = FulfilledOrderBoundaryLineItemSerializer(required=False, allow_null=True)  # 订单明细
    location = FulfilledOrderBoundaryLocationSerializer(required=False, allow_null=True)  # 库位名称
    deducted = serializers.BooleanField(required=False, allow_null=True)  # 是否扣减


class FulfillOrderLineItem7e5d806fSerializer(proto_serializers.ProtoSerializer):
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
    shipped_line_item_lots = FulfilledOrderBoundaryShippedLineItemLotSerializer(many=True, required=False, allow_null=True)  # 已发货批次
    serial_numbers = FulfilledOrderBoundaryLineItemSerialNumberSerializer(many=True, required=False, allow_null=True)  # 序列号列表
    promotion_discount = serializers.CharField(required=False, allow_null=True)  # 促销优惠
    product = FulfillOrderProduct184bf4b7Serializer(required=False, allow_null=True)  # 仓库商品
    dangerous_goods_code = FulfilledOrderBoundaryDangerousGoodsCodeSerializer(required=False, allow_null=True)  # 危险品代码
    tote_picks = FulfillOrderTotePickec48e7d7Serializer(many=True, required=False, allow_null=True)  # 周转箱拣货记录


class FulfillOrderWholesaleLineItem1db975c5Serializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    line_item = FulfillOrderLineItem7e5d806fSerializer(required=False, allow_null=True)  # 订单明细
    unit_of_measure = serializers.CharField(required=False, allow_null=True)  # 计量单位
    staged_inventory = FulfillOrderStagedInventoryItemTypeSerializer(many=True, required=False, allow_null=True)  # 暂存库存


class FulfillOrderWholesaleLineItemsQuerySpecEdgeab3df748Serializer(proto_serializers.ProtoSerializer):
    node = FulfillOrderWholesaleLineItem1db975c5Serializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class FulfillOrderWholesaleLineItemsQuerySpecConnection458ba88cSerializer(proto_serializers.ProtoSerializer):
    pageInfo = FulfilledOrderBoundaryPageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = FulfillOrderWholesaleLineItemsQuerySpecEdgeab3df748Serializer(many=True, required=False, allow_null=True)  # 分页明细
    total_count = serializers.IntegerField(required=False, allow_null=True)  # 记录总数


class FulfillOrderWholesaleOrder1596fb23Serializer(proto_serializers.ProtoSerializer):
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
    order = FulfilledOrderBoundaryOrderSerializer(required=False, allow_null=True)  # 订单
    wholesale_shipping_details = WholesaleShippingDetailsSerializer(many=True, required=False, allow_null=True)  # 批发配送详情
    wholesale_line_items = FulfillOrderWholesaleLineItemsQuerySpecConnection458ba88cSerializer(required=False, allow_null=True)  # 批发商品明细


class FulfillOrderOrder11b5a48bSerializer(proto_serializers.ProtoSerializer):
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
    shipping_lines = FulfillOrderShippingLinesSerializer(required=False, allow_null=True)  # 配送信息
    shipping_address = FulfillOrderOrderAddressSerializer(required=False, allow_null=True)  # 收货地址
    billing_address = FulfillOrderOrderAddressSerializer(required=False, allow_null=True)  # 账单地址
    tags = serializers.ListField(child=serializers.CharField(allow_null=True), required=False, allow_null=True)  # 商品标签
    line_items = FulfillOrderLineItemQuerySpecConnectionfe691d50Serializer(required=False, allow_null=True)  # 采购明细
    authorizations = FulfillOrderAuthorizationSerializer(many=True, required=False, allow_null=True)  # 授权记录
    holds = FulfillOrderOrderHoldsSerializer(required=False, allow_null=True)  # 暂停原因
    shipments = FulfilledOrderBoundaryShipmentSerializer(many=True, required=False, allow_null=True)  # 发货记录
    returns = FulfillOrderReturnc1f18b4eSerializer(many=True, required=False, allow_null=True)  # 退货记录
    rma_labels = RMALabelSerializer(many=True, required=False, allow_null=True)  # 退货授权面单
    flagged = serializers.BooleanField(required=False, allow_null=True)  # 是否标记
    saturday_delivery = serializers.BooleanField(required=False, allow_null=True)  # 周六配送
    ignore_address_validation_errors = serializers.BooleanField(required=False, allow_null=True)  # 忽略地址校验错误
    skip_address_validation = serializers.BooleanField(required=False, allow_null=True)  # 跳过地址校验
    priority_flag = serializers.BooleanField(required=False, allow_null=True)  # 优先标志
    allocation_priority = serializers.IntegerField(required=False, allow_null=True)  # 分配优先级
    allocations = FulfillOrderOrderWarehouseAllocationSerializer(many=True, required=False, allow_null=True)  # 仓库分配
    source = serializers.CharField(required=False, allow_null=True)  # 订单来源
    third_party_shipper = FulfillOrderOrderThirdPartyShipperSerializer(required=False, allow_null=True)  # 第三方发货方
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
    order_history = FulfillOrderOrderHistorySerializer(many=True, required=False, allow_null=True)  # 订单历史
    merged_orders = FulfillOrderMergedOrderSerializer(many=True, required=False, allow_null=True)  # 合并订单
    attachments = FulfillOrderOrderAttachmentQuerySpecConnectionSerializer(required=False, allow_null=True)  # 附件
    wholesale_order = FulfillOrderWholesaleOrder1596fb23Serializer(required=False, allow_null=True)  # 批发订单


class FulfillOrderShipmentSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    order_id = serializers.CharField(required=False, allow_null=True)  # 订单ID
    user_id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 仓库公开编号
    pending_shipment_id = serializers.CharField(required=False, allow_null=True)  # 待发货记录ID
    address = FulfillOrderAddressSerializer(required=False, allow_null=True)  # 地址
    profile = serializers.CharField(required=False, allow_null=True)  # 配置
    picked_up = serializers.BooleanField(required=False, allow_null=True)  # 是否已取件
    needs_refund = serializers.BooleanField(required=False, allow_null=True)  # 是否需要退款
    refunded = serializers.BooleanField(required=False, allow_null=True)  # 是否已退款
    delivered = serializers.BooleanField(required=False, allow_null=True)  # 是否已送达
    shipped_off_shiphero = serializers.BooleanField(required=False, allow_null=True)  # 是否在平台外发货
    dropshipment = serializers.BooleanField(required=False, allow_null=True)  # 是否代发
    completed = serializers.BooleanField(required=False, allow_null=True)  # 是否完成
    created_date = serializers.CharField(required=False, allow_null=True)  # 创建日期
    line_items = FulfillOrderShipmentLineItemConnectionSerializer(required=False, allow_null=True)  # 采购明细
    shipping_labels = FulfillOrderShippingLabelSerializer(many=True, required=False, allow_null=True)  # 配送面单
    warehouse = FulfillOrderWarehouse8cfcc986Serializer(required=False, allow_null=True)  # 仓库
    order = FulfillOrderOrder11b5a48bSerializer(required=False, allow_null=True)  # 订单
    total_packages = serializers.IntegerField(required=False, allow_null=True)  # 包裹总数
    ready_to_ship = serializers.CharField(required=False, allow_null=True)  # 是否可发货
    station_name = serializers.CharField(required=False, allow_null=True)  # 工作站名称
    customer_name = serializers.CharField(required=False, allow_null=True)  # 客户名称
    has_pack_vision_video = serializers.BooleanField(required=False, allow_null=True)  # 是否有打包视频


class FulfillOrderResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    shipment = FulfillOrderShipmentSerializer(required=False, allow_null=True)  # 按货件公开编号查询发货详情


class FulfillOrderPayloadSerializer(GatewayPayloadSerializer):
    order_fulfill = FulfillOrderResultSerializer(required=False, allow_null=True)  # 执行订单履约


class FulfillOrderResponseSerializer(GatewayResponseSerializer):
    data = FulfillOrderPayloadSerializer(required=False, allow_null=True)  # 官方响应结构

    class Meta:
        proto_class = pb.FulfillOrderResponse if pb else None

# endregion
