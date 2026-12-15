from django_socio_grpc import proto_serializers
from rest_framework import serializers

from shiphero_service.serializers.serializer_order import Int64Field, PageInfoSerializer, pb


class WarehouseRelationshipSerializer(proto_serializers.ProtoSerializer):
    from_name = serializers.CharField(required=False, allow_null=True)  # 发件人
    pause_shipping = serializers.BooleanField(required=False, allow_null=True)  # 暂停发货


class AccountLotTrackingSettingsSerializer(proto_serializers.ProtoSerializer):
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用批次跟踪
    priority = serializers.CharField(required=False, allow_null=True)  # 优先级
    picking_disabled_period_in_days = serializers.IntegerField(required=False, allow_null=True)  # 禁止拣货天数
    verify_lot_when_packing = serializers.BooleanField(required=False, allow_null=True)  # 打包时核对批次
    exclude_expired_quantity_from_available = serializers.BooleanField(required=False, allow_null=True)  # 排除过期库存
    lots_about_to_expire_email = serializers.CharField(required=False, allow_null=True)  # 临期提醒邮箱


class AccountCustomerSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    status = serializers.CharField(required=False, allow_null=True)  # 状态


class AccountCustomerEdgeSerializer(proto_serializers.ProtoSerializer):
    node = AccountCustomerSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class AccountCustomerPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = AccountCustomerEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class WarehouseAddressSerializer(proto_serializers.ProtoSerializer):
    name = serializers.CharField(required=False, allow_null=True)  # 名称
    address1 = serializers.CharField(required=False, allow_null=True)  # 地址一
    address2 = serializers.CharField(required=False, allow_null=True)  # 地址二
    city = serializers.CharField(required=False, allow_null=True)  # 城市
    state = serializers.CharField(required=False, allow_null=True)  # 州省
    country = serializers.CharField(required=False, allow_null=True)  # 国家
    zip = serializers.CharField(required=False, allow_null=True)  # 邮编
    phone = serializers.CharField(required=False, allow_null=True)  # 电话


class AccountWarehouseSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    account_id = serializers.CharField(required=False, allow_null=True)  # 账户编号
    identifier = serializers.CharField(required=False, allow_null=True)  # 仓库标识
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    company_name = serializers.CharField(required=False, allow_null=True)  # 公司名称
    company_alias = serializers.CharField(required=False, allow_null=True)  # 公司别名
    active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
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
    address = WarehouseAddressSerializer(required=False, allow_null=True)  # 仓库地址
    return_address = WarehouseAddressSerializer(required=False, allow_null=True)  # 退货地址
    invoice_address = WarehouseAddressSerializer(required=False, allow_null=True)  # 发票地址
    label_address = WarehouseAddressSerializer(required=False, allow_null=True)  # 面单地址


class AccountSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 公共编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    username = serializers.CharField(required=False, allow_null=True)  # 用户名
    status = serializers.CharField(required=False, allow_null=True)  # 状态
    dynamic_slotting = serializers.BooleanField(required=False, allow_null=True)  # 动态库位
    is_multi_warehouse = serializers.BooleanField(required=False, allow_null=True)  # 多仓库
    is_3pl = serializers.BooleanField(required=False, allow_null=True)  # 第三方物流
    cycle_count_enabled = serializers.BooleanField(required=False, allow_null=True)  # 启用循环盘点
    ship_backorders = serializers.BooleanField(required=False, allow_null=True)  # 允许欠货发运
    warehouse_relationship = WarehouseRelationshipSerializer(required=False, allow_null=True)  # 仓库关系
    lot_tracking_settings = AccountLotTrackingSettingsSerializer(required=False, allow_null=True)  # 批次配置
    customers = AccountCustomerPageSerializer(required=False, allow_null=True)  # 客户列表
    warehouses = AccountWarehouseSerializer(many=True, required=False, allow_null=True)  # 仓库列表


# region 查询当前账户、客户和仓库信息


class GetAccountRequestSerializer(proto_serializers.ProtoSerializer):
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetAccountRequest if pb else None


class GetAccountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = AccountSerializer(required=False, allow_null=True)  # 业务数据


class GetAccountPayloadSerializer(proto_serializers.ProtoSerializer):
    account = GetAccountResultSerializer(required=False, allow_null=True)  # 查询当前账户、客户和仓库信息


class GetAccountResponseSerializer(proto_serializers.ProtoSerializer):
    code = serializers.IntegerField(required=False, allow_null=True)  # 状态码
    msg = serializers.CharField(required=False, allow_null=True)  # 状态说明
    request_id = serializers.CharField(required=False, allow_null=True)  # 错误追踪编号
    data = GetAccountPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetAccountResponse if pb else None


# endregion
