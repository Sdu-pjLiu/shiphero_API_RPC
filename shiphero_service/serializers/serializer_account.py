from shiphero_service.serializers.serializer_gateway import GatewayPayloadSerializer, GatewayResponseSerializer
from django_socio_grpc import proto_serializers
from shiphero_service.serializers.mutation_input import MutationInput
from rest_framework import serializers

from shiphero_service.serializers.serializer_order import (
    AddressSerializer,
    Int64Field,
    PageInfoSerializer,
    WarehouseCatalogSerializer,
    pb,
)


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
    warehouse_relationship = WarehouseRelationshipSerializer(required=False, allow_null=True)  # 仓库关系
    lot_tracking_settings = AccountLotTrackingSettingsSerializer(required=False, allow_null=True)  # 批次配置


class AccountCustomerEdgeSerializer(proto_serializers.ProtoSerializer):
    node = AccountCustomerSerializer(required=False, allow_null=True)  # 明细
    cursor = serializers.CharField(required=False, allow_null=True)  # 游标


class AccountCustomerPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = AccountCustomerEdgeSerializer(many=True, required=False, allow_null=True)  # 分页明细


class WarehouseAddressSerializer(AddressSerializer):
    """复用 AddressSerializer 的同构字段。"""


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
    products = WarehouseCatalogSerializer(required=False, allow_null=True)  # 仓库商品分页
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
    warehouse_id = serializers.CharField(required=False, allow_null=True)  # 客户关系所在仓库的公开 ID
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetAccountRequest if pb else None


class GetAccountResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = AccountSerializer(required=False, allow_null=True)  # 业务数据


class GetAccountPayloadSerializer(GatewayPayloadSerializer):
    account = GetAccountResultSerializer(required=False, allow_null=True)  # 查询当前账户、客户和仓库信息


class GetAccountResponseSerializer(GatewayResponseSerializer):
    data = GetAccountPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetAccountResponse if pb else None


# endregion

# region 查询当前认证用户及其账户和权限范围


class StoreSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 店铺编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    shop_name = serializers.CharField(required=False, allow_null=True)  # 店铺名称


class AuthenticatedUserSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 编号
    legacy_id = Int64Field(required=False, allow_null=True)  # 历史编号
    email = serializers.CharField(required=False, allow_null=True)  # 邮箱
    first_name = serializers.CharField(required=False, allow_null=True)  # 名
    last_name = serializers.CharField(required=False, allow_null=True)  # 姓
    created_at = serializers.CharField(required=False, allow_null=True)  # 创建时间
    updated_at = serializers.CharField(required=False, allow_null=True)  # 更新时间
    last_login = serializers.CharField(required=False, allow_null=True)  # 最后登录时间
    is_admin = serializers.BooleanField(required=False, allow_null=True)  # 管理员
    profile_image = serializers.CharField(required=False, allow_null=True)  # 头像
    default_picking_option = serializers.CharField(required=False, allow_null=True)  # 默认拣货方式
    position = serializers.CharField(required=False, allow_null=True)  # 职位
    hourly_rate = serializers.CharField(required=False, allow_null=True)  # 时薪
    payroll_id = serializers.CharField(required=False, allow_null=True)  # 薪资编号
    default_order_status = serializers.CharField(required=False, allow_null=True)  # 默认订单状态
    default_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 默认仓库编号
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用
    is_developer = serializers.BooleanField(required=False, allow_null=True)  # 开发者
    default_pick_order_tag = serializers.CharField(required=False, allow_null=True)  # 默认拣货标签
    account = AccountSerializer(required=False, allow_null=True)  # 账户
    allowed_warehouses = AccountWarehouseSerializer(many=True, required=False, allow_null=True)  # 可用仓库
    stores = StoreSerializer(many=True, required=False, allow_null=True)  # 店铺
    scopes = serializers.ListField(child=serializers.CharField(), required=False, allow_null=True)  # 授权范围


class GetMeRequestSerializer(proto_serializers.ProtoSerializer):
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.GetMeRequest if pb else None


class GetMeResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 查询复杂度
    data = AuthenticatedUserSerializer(required=False, allow_null=True)  # 业务数据


class GetMePayloadSerializer(GatewayPayloadSerializer):
    me = GetMeResultSerializer(required=False, allow_null=True)  # 查询当前认证用户及其账户和权限范围


class GetMeResponseSerializer(GatewayResponseSerializer):
    data = GetMePayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetMeResponse if pb else None


# endregion


# region 当前用户额度


class UserQuotaSerializer(proto_serializers.ProtoSerializer):
    is_expired = serializers.BooleanField(required=False, allow_null=True)  # 是否过期
    expiration_date = serializers.CharField(required=False, allow_null=True)  # 过期时间
    time_remaining = serializers.CharField(required=False, allow_null=True)  # 剩余时间
    credits_remaining = serializers.IntegerField(required=False, allow_null=True)  # 剩余额度
    max_available = serializers.IntegerField(required=False, allow_null=True)  # 最大可用额度
    increment_rate = serializers.IntegerField(required=False, allow_null=True)  # 额度恢复速率


class GetUserQuotaPayloadSerializer(GatewayPayloadSerializer):
    user_quota = UserQuotaSerializer(required=False, allow_null=True)  # 当前用户额度


class GetUserQuotaResponseSerializer(GatewayResponseSerializer):
    data = GetUserQuotaPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.GetUserQuotaResponse if pb else None


# endregion


# region 账户用户单查
class UserSerializer(AuthenticatedUserSerializer):
    scopes = None  # 普通用户不返回当前凭证的授权范围


class GetUserRequestSerializer(proto_serializers.ProtoSerializer):
    id = serializers.CharField(required=False, allow_null=True)  # 用户公开编号
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户账户上下文
    email = serializers.CharField(required=False, allow_null=True)  # 查询邮箱
    account_pin = serializers.CharField(required=False, allow_null=True, allow_blank=True, trim_whitespace=False)  # 官方保留但拒绝非空值的旧参数
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    def validate(self, attrs):
        """按照当前官方文档拒绝任何非 null 的 account_pin。"""
        if attrs.get("account_pin") is not None:
            raise serializers.ValidationError({"account_pin": "请改用 id 或 email 查询"})
        return attrs

    class Meta:
        proto_class = pb.GetUserRequest if pb else None


class GetUserResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = UserSerializer(required=False, allow_null=True)  # 用户及有限展开的关联对象


class GetUserPayloadSerializer(GatewayPayloadSerializer):
    user = GetUserResultSerializer(required=False, allow_null=True)  # 查询根节点


class GetUserResponseSerializer(GatewayResponseSerializer):
    data = GetUserPayloadSerializer(required=False, allow_null=True)  # 用户响应

    class Meta:
        proto_class = pb.GetUserResponse if pb else None

# endregion


# region 账户用户列查
class UserEdgeSerializer(proto_serializers.ProtoSerializer):
    node = UserSerializer(required=False, allow_null=True)  # 用户
    cursor = serializers.CharField(required=False, allow_null=True)  # 用户游标


class UserPageSerializer(proto_serializers.ProtoSerializer):
    pageInfo = PageInfoSerializer(required=False, allow_null=True)  # 分页信息
    edges = UserEdgeSerializer(many=True, required=False, allow_null=True)  # 当前页用户


class ListUsersRequestSerializer(proto_serializers.ProtoSerializer):
    customer_account_id = serializers.CharField(required=False, allow_null=True)  # 客户上下文
    search = serializers.CharField(required=False, allow_null=True)  # 名称或邮箱搜索
    default_warehouse_id = serializers.CharField(required=False, allow_null=True)  # 默认仓库编号
    is_active = serializers.BooleanField(required=False, allow_null=True)  # 启用状态
    is_developer = serializers.BooleanField(required=False, allow_null=True)  # 开发者状态
    analyze = serializers.BooleanField(required=False, allow_null=True)  # 仅分析复杂度

    class Meta:
        proto_class = pb.ListUsersRequest if pb else None


class ListUsersResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    data = UserPageSerializer(required=False, allow_null=True)  # 用户当前页


class ListUsersPayloadSerializer(GatewayPayloadSerializer):
    users = ListUsersResultSerializer(required=False, allow_null=True)  # 查询根节点


class ListUsersResponseSerializer(GatewayResponseSerializer):
    data = ListUsersPayloadSerializer(required=False, allow_null=True)  # 查询结果

    class Meta:
        proto_class = pb.ListUsersResponse if pb else None

# endregion


class UpdateUserInputSerializer(MutationInput):
    customer_account_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 客户账户上下文
    user_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 用户公开编号
    email = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 邮箱
    first_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 名
    last_name = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 姓
    payroll_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 薪资编号
    hourly_rate = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 时薪十进制字符串
    default_warehouse_id = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 默认仓库编号
    default_picking_option = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 默认拣货方式
    default_order_status = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 默认订单状态
    default_pick_order_tag = serializers.CharField(allow_blank=True, trim_whitespace=False, required=False, allow_null=True)  # 默认拣货标签
    mandatory = ("user_id",)
    formats = {"hourly_rate": "Decimal"}
    choices = {"default_picking_option": ("mib", "sib")}


# region 更新用户资料薪资与拣货默认配置
class UpdateUserRequestSerializer(MutationInput):
    data = UpdateUserInputSerializer(required=False, allow_null=True)  # 写入参数
    mandatory = ("data",)

    class Meta:
        proto_class = pb.UpdateUserRequest if pb else None


class UpdateUserResultSerializer(proto_serializers.ProtoSerializer):
    request_id = serializers.CharField(required=False, allow_null=True)  # 请求编号
    complexity = serializers.IntegerField(required=False, allow_null=True)  # 复杂度
    user = UserSerializer(required=False, allow_null=True)  # 完整用户及有限关联


class UpdateUserPayloadSerializer(GatewayPayloadSerializer):
    user_update = UpdateUserResultSerializer(required=False, allow_null=True)  # 官方变更根节点


class UpdateUserResponseSerializer(GatewayResponseSerializer):
    data = UpdateUserPayloadSerializer(required=False, allow_null=True)  # 写入结果

    class Meta:
        proto_class = pb.UpdateUserResponse if pb else None

# endregion
