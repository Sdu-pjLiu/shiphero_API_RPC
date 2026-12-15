from google.protobuf import struct_pb2 as _struct_pb2
from google.protobuf.internal import containers as _containers
from google.protobuf import descriptor as _descriptor
from google.protobuf import message as _message
from collections.abc import Iterable as _Iterable, Mapping as _Mapping
from typing import ClassVar as _ClassVar, Optional as _Optional, Union as _Union

DESCRIPTOR: _descriptor.FileDescriptor

class AccountCustomerEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: AccountCustomerResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[AccountCustomerResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class AccountCustomerPageResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[AccountCustomerEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[AccountCustomerEdgeResponse, _Mapping]]] = ...) -> None: ...

class AccountCustomerResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "email", "username", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    email: str
    username: str
    status: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., email: _Optional[str] = ..., username: _Optional[str] = ..., status: _Optional[str] = ...) -> None: ...

class AccountLotTrackingSettingsResponse(_message.Message):
    __slots__ = ("is_active", "priority", "picking_disabled_period_in_days", "verify_lot_when_packing", "exclude_expired_quantity_from_available", "lots_about_to_expire_email")
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FIELD_NUMBER: _ClassVar[int]
    PICKING_DISABLED_PERIOD_IN_DAYS_FIELD_NUMBER: _ClassVar[int]
    VERIFY_LOT_WHEN_PACKING_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_EXPIRED_QUANTITY_FROM_AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    LOTS_ABOUT_TO_EXPIRE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    is_active: bool
    priority: str
    picking_disabled_period_in_days: int
    verify_lot_when_packing: bool
    exclude_expired_quantity_from_available: bool
    lots_about_to_expire_email: str
    def __init__(self, is_active: _Optional[bool] = ..., priority: _Optional[str] = ..., picking_disabled_period_in_days: _Optional[int] = ..., verify_lot_when_packing: _Optional[bool] = ..., exclude_expired_quantity_from_available: _Optional[bool] = ..., lots_about_to_expire_email: _Optional[str] = ...) -> None: ...

class AccountResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "email", "username", "status", "dynamic_slotting", "is_multi_warehouse", "is_3pl", "cycle_count_enabled", "ship_backorders", "warehouse_relationship", "lot_tracking_settings", "customers", "warehouses")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    DYNAMIC_SLOTTING_FIELD_NUMBER: _ClassVar[int]
    IS_MULTI_WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    IS_3PL_FIELD_NUMBER: _ClassVar[int]
    CYCLE_COUNT_ENABLED_FIELD_NUMBER: _ClassVar[int]
    SHIP_BACKORDERS_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_RELATIONSHIP_FIELD_NUMBER: _ClassVar[int]
    LOT_TRACKING_SETTINGS_FIELD_NUMBER: _ClassVar[int]
    CUSTOMERS_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSES_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    email: str
    username: str
    status: str
    dynamic_slotting: bool
    is_multi_warehouse: bool
    is_3pl: bool
    cycle_count_enabled: bool
    ship_backorders: bool
    warehouse_relationship: WarehouseRelationshipResponse
    lot_tracking_settings: AccountLotTrackingSettingsResponse
    customers: AccountCustomerPageResponse
    warehouses: _containers.RepeatedCompositeFieldContainer[AccountWarehouseResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., email: _Optional[str] = ..., username: _Optional[str] = ..., status: _Optional[str] = ..., dynamic_slotting: _Optional[bool] = ..., is_multi_warehouse: _Optional[bool] = ..., is_3pl: _Optional[bool] = ..., cycle_count_enabled: _Optional[bool] = ..., ship_backorders: _Optional[bool] = ..., warehouse_relationship: _Optional[_Union[WarehouseRelationshipResponse, _Mapping]] = ..., lot_tracking_settings: _Optional[_Union[AccountLotTrackingSettingsResponse, _Mapping]] = ..., customers: _Optional[_Union[AccountCustomerPageResponse, _Mapping]] = ..., warehouses: _Optional[_Iterable[_Union[AccountWarehouseResponse, _Mapping]]] = ...) -> None: ...

class AccountWarehouseResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "identifier", "dynamic_slotting", "company_name", "company_alias", "active", "invoice_email", "invoice_note", "invoice_logo_url", "phone_number", "profile", "language", "manual_order_prefix", "show_phone_on_invoice", "only_pick_orders_with_required_ship_date_today_or_earlier", "exclude_stock_from_available_to_sell", "address", "return_address", "invoice_address", "label_address")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    DYNAMIC_SLOTTING_FIELD_NUMBER: _ClassVar[int]
    COMPANY_NAME_FIELD_NUMBER: _ClassVar[int]
    COMPANY_ALIAS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    INVOICE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    INVOICE_NOTE_FIELD_NUMBER: _ClassVar[int]
    INVOICE_LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    MANUAL_ORDER_PREFIX_FIELD_NUMBER: _ClassVar[int]
    SHOW_PHONE_ON_INVOICE_FIELD_NUMBER: _ClassVar[int]
    ONLY_PICK_ORDERS_WITH_REQUIRED_SHIP_DATE_TODAY_OR_EARLIER_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_STOCK_FROM_AVAILABLE_TO_SELL_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    RETURN_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    INVOICE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    LABEL_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    identifier: str
    dynamic_slotting: bool
    company_name: str
    company_alias: str
    active: bool
    invoice_email: str
    invoice_note: str
    invoice_logo_url: str
    phone_number: str
    profile: str
    language: str
    manual_order_prefix: str
    show_phone_on_invoice: bool
    only_pick_orders_with_required_ship_date_today_or_earlier: bool
    exclude_stock_from_available_to_sell: bool
    address: WarehouseAddressResponse
    return_address: WarehouseAddressResponse
    invoice_address: WarehouseAddressResponse
    label_address: WarehouseAddressResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., identifier: _Optional[str] = ..., dynamic_slotting: _Optional[bool] = ..., company_name: _Optional[str] = ..., company_alias: _Optional[str] = ..., active: _Optional[bool] = ..., invoice_email: _Optional[str] = ..., invoice_note: _Optional[str] = ..., invoice_logo_url: _Optional[str] = ..., phone_number: _Optional[str] = ..., profile: _Optional[str] = ..., language: _Optional[str] = ..., manual_order_prefix: _Optional[str] = ..., show_phone_on_invoice: _Optional[bool] = ..., only_pick_orders_with_required_ship_date_today_or_earlier: _Optional[bool] = ..., exclude_stock_from_available_to_sell: _Optional[bool] = ..., address: _Optional[_Union[WarehouseAddressResponse, _Mapping]] = ..., return_address: _Optional[_Union[WarehouseAddressResponse, _Mapping]] = ..., invoice_address: _Optional[_Union[WarehouseAddressResponse, _Mapping]] = ..., label_address: _Optional[_Union[WarehouseAddressResponse, _Mapping]] = ...) -> None: ...

class AdHocChargeEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: AdHocChargeResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[AdHocChargeResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class AdHocChargePageResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[AdHocChargeEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[AdHocChargeEdgeResponse, _Mapping]]] = ...) -> None: ...

class AdHocChargeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "name", "description", "occurred_at", "labor_unit_id", "unit_amount", "rate", "amount", "customer_account_id", "bill_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    OCCURRED_AT_FIELD_NUMBER: _ClassVar[int]
    LABOR_UNIT_ID_FIELD_NUMBER: _ClassVar[int]
    UNIT_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    RATE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    BILL_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    name: str
    description: str
    occurred_at: str
    labor_unit_id: str
    unit_amount: str
    rate: str
    amount: str
    customer_account_id: str
    bill_id: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., name: _Optional[str] = ..., description: _Optional[str] = ..., occurred_at: _Optional[str] = ..., labor_unit_id: _Optional[str] = ..., unit_amount: _Optional[str] = ..., rate: _Optional[str] = ..., amount: _Optional[str] = ..., customer_account_id: _Optional[str] = ..., bill_id: _Optional[str] = ...) -> None: ...

class AddressResponse(_message.Message):
    __slots__ = ("name", "address1", "address2", "city", "state", "country", "zip", "phone")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS1_FIELD_NUMBER: _ClassVar[int]
    ADDRESS2_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    ZIP_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    name: str
    address1: str
    address2: str
    city: str
    state: str
    country: str
    zip: str
    phone: str
    def __init__(self, name: _Optional[str] = ..., address1: _Optional[str] = ..., address2: _Optional[str] = ..., city: _Optional[str] = ..., state: _Optional[str] = ..., country: _Optional[str] = ..., zip: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class AssemblyComponentResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "sku", "quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    sku: str
    quantity: int
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity: _Optional[int] = ...) -> None: ...

class AuthorizationResponse(_message.Message):
    __slots__ = ("transaction_id", "authorized_amount", "postauthed_amount", "refunded_amount", "card_type", "date")
    TRANSACTION_ID_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    POSTAUTHED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    REFUNDED_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CARD_TYPE_FIELD_NUMBER: _ClassVar[int]
    DATE_FIELD_NUMBER: _ClassVar[int]
    transaction_id: str
    authorized_amount: str
    postauthed_amount: str
    refunded_amount: str
    card_type: str
    date: str
    def __init__(self, transaction_id: _Optional[str] = ..., authorized_amount: _Optional[str] = ..., postauthed_amount: _Optional[str] = ..., refunded_amount: _Optional[str] = ..., card_type: _Optional[str] = ..., date: _Optional[str] = ...) -> None: ...

class BillChargeEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: BillChargeResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[BillChargeResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class BillChargePageResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[BillChargeEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[BillChargeEdgeResponse, _Mapping]]] = ...) -> None: ...

class BillChargeReferenceResponse(_message.Message):
    __slots__ = ("label", "record_type", "record_id")
    LABEL_FIELD_NUMBER: _ClassVar[int]
    RECORD_TYPE_FIELD_NUMBER: _ClassVar[int]
    RECORD_ID_FIELD_NUMBER: _ClassVar[int]
    label: str
    record_type: str
    record_id: str
    def __init__(self, label: _Optional[str] = ..., record_type: _Optional[str] = ..., record_id: _Optional[str] = ...) -> None: ...

class BillChargeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "bill_id", "category", "type", "label", "description", "quantity", "rate", "amount", "occurred_at", "charged_for")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    BILL_ID_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    RATE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    OCCURRED_AT_FIELD_NUMBER: _ClassVar[int]
    CHARGED_FOR_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    bill_id: str
    category: str
    type: str
    label: str
    description: str
    quantity: str
    rate: str
    amount: str
    occurred_at: str
    charged_for: BillChargeReferenceResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., bill_id: _Optional[str] = ..., category: _Optional[str] = ..., type: _Optional[str] = ..., label: _Optional[str] = ..., description: _Optional[str] = ..., quantity: _Optional[str] = ..., rate: _Optional[str] = ..., amount: _Optional[str] = ..., occurred_at: _Optional[str] = ..., charged_for: _Optional[_Union[BillChargeReferenceResponse, _Mapping]] = ...) -> None: ...

class BillExportsEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: BillExportsResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[BillExportsResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class BillExportsPageResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[BillExportsEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[BillExportsEdgeResponse, _Mapping]]] = ...) -> None: ...

class BillExportsResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "status", "file_type", "created_at", "file_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    FILE_TYPE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    FILE_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    status: str
    file_type: str
    created_at: str
    file_url: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., status: _Optional[str] = ..., file_type: _Optional[str] = ..., created_at: _Optional[str] = ..., file_url: _Optional[str] = ...) -> None: ...

class BillResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "status", "customer_name", "profile_name", "created_at", "due_date", "amount", "totals", "bill_exports", "billing_period", "billing_frequency", "out_of_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    PROFILE_NAME_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DUE_DATE_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    TOTALS_FIELD_NUMBER: _ClassVar[int]
    BILL_EXPORTS_FIELD_NUMBER: _ClassVar[int]
    BILLING_PERIOD_FIELD_NUMBER: _ClassVar[int]
    BILLING_FREQUENCY_FIELD_NUMBER: _ClassVar[int]
    OUT_OF_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    status: str
    customer_name: str
    profile_name: str
    created_at: str
    due_date: str
    amount: str
    totals: FeeCategoryTotalPageResponse
    bill_exports: BillExportsPageResponse
    billing_period: BillingPeriodResponse
    billing_frequency: str
    out_of_date: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., status: _Optional[str] = ..., customer_name: _Optional[str] = ..., profile_name: _Optional[str] = ..., created_at: _Optional[str] = ..., due_date: _Optional[str] = ..., amount: _Optional[str] = ..., totals: _Optional[_Union[FeeCategoryTotalPageResponse, _Mapping]] = ..., bill_exports: _Optional[_Union[BillExportsPageResponse, _Mapping]] = ..., billing_period: _Optional[_Union[BillingPeriodResponse, _Mapping]] = ..., billing_frequency: _Optional[str] = ..., out_of_date: _Optional[bool] = ...) -> None: ...

class BillingPeriodResponse(_message.Message):
    __slots__ = ("start", "end")
    START_FIELD_NUMBER: _ClassVar[int]
    END_FIELD_NUMBER: _ClassVar[int]
    start: str
    end: str
    def __init__(self, start: _Optional[str] = ..., end: _Optional[str] = ...) -> None: ...

class CaseResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "case_barcode", "case_quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    CASE_BARCODE_FIELD_NUMBER: _ClassVar[int]
    CASE_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    case_barcode: str
    case_quantity: int
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., case_barcode: _Optional[str] = ..., case_quantity: _Optional[int] = ...) -> None: ...

class DangerousGoodsCodeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "name")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    name: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., name: _Optional[str] = ...) -> None: ...

class DimensionsResponse(_message.Message):
    __slots__ = ("weight", "height", "width", "length")
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    weight: str
    height: str
    width: str
    length: str
    def __init__(self, weight: _Optional[str] = ..., height: _Optional[str] = ..., width: _Optional[str] = ..., length: _Optional[str] = ...) -> None: ...

class FbaInventoryResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "quantity", "marketplace_id", "merchant_id")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    MARKETPLACE_ID_FIELD_NUMBER: _ClassVar[int]
    MERCHANT_ID_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    quantity: int
    marketplace_id: str
    merchant_id: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., quantity: _Optional[int] = ..., marketplace_id: _Optional[str] = ..., merchant_id: _Optional[str] = ...) -> None: ...

class FeeCategoryTotalEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: FeeCategoryTotalResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[FeeCategoryTotalResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class FeeCategoryTotalPageResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[FeeCategoryTotalEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[FeeCategoryTotalEdgeResponse, _Mapping]]] = ...) -> None: ...

class FeeCategoryTotalResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "amount", "label", "category", "quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    AMOUNT_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    amount: str
    label: str
    category: str
    quantity: int
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., amount: _Optional[str] = ..., label: _Optional[str] = ..., category: _Optional[str] = ..., quantity: _Optional[int] = ...) -> None: ...

class GetAccountPayloadResponse(_message.Message):
    __slots__ = ("account",)
    ACCOUNT_FIELD_NUMBER: _ClassVar[int]
    account: GetAccountResultResponse
    def __init__(self, account: _Optional[_Union[GetAccountResultResponse, _Mapping]] = ...) -> None: ...

class GetAccountRequest(_message.Message):
    __slots__ = ("analyze",)
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    analyze: bool
    def __init__(self, analyze: _Optional[bool] = ...) -> None: ...

class GetAccountResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: GetAccountPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[GetAccountPayloadResponse, _Mapping]] = ...) -> None: ...

class GetAccountResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: AccountResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[AccountResponse, _Mapping]] = ...) -> None: ...

class GetBillChargePayloadResponse(_message.Message):
    __slots__ = ("bill_charge",)
    BILL_CHARGE_FIELD_NUMBER: _ClassVar[int]
    bill_charge: GetBillChargeResultResponse
    def __init__(self, bill_charge: _Optional[_Union[GetBillChargeResultResponse, _Mapping]] = ...) -> None: ...

class GetBillChargeRequest(_message.Message):
    __slots__ = ("id", "analyze")
    ID_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    id: str
    analyze: bool
    def __init__(self, id: _Optional[str] = ..., analyze: _Optional[bool] = ...) -> None: ...

class GetBillChargeResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: GetBillChargePayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[GetBillChargePayloadResponse, _Mapping]] = ...) -> None: ...

class GetBillChargeResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: BillChargeResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[BillChargeResponse, _Mapping]] = ...) -> None: ...

class GetBillPayloadResponse(_message.Message):
    __slots__ = ("bill",)
    BILL_FIELD_NUMBER: _ClassVar[int]
    bill: GetBillResultResponse
    def __init__(self, bill: _Optional[_Union[GetBillResultResponse, _Mapping]] = ...) -> None: ...

class GetBillRequest(_message.Message):
    __slots__ = ("id", "analyze")
    ID_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    id: str
    analyze: bool
    def __init__(self, id: _Optional[str] = ..., analyze: _Optional[bool] = ...) -> None: ...

class GetBillResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: GetBillPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[GetBillPayloadResponse, _Mapping]] = ...) -> None: ...

class GetBillResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: BillResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[BillResponse, _Mapping]] = ...) -> None: ...

class GetOrderPayloadResponse(_message.Message):
    __slots__ = ("order",)
    ORDER_FIELD_NUMBER: _ClassVar[int]
    order: GetOrderResultResponse
    def __init__(self, order: _Optional[_Union[GetOrderResultResponse, _Mapping]] = ...) -> None: ...

class GetOrderRequest(_message.Message):
    __slots__ = ("id", "analyze")
    ID_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    id: str
    analyze: bool
    def __init__(self, id: _Optional[str] = ..., analyze: _Optional[bool] = ...) -> None: ...

class GetOrderResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: GetOrderPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[GetOrderPayloadResponse, _Mapping]] = ...) -> None: ...

class GetOrderResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: OrderResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[OrderResponse, _Mapping]] = ...) -> None: ...

class ItemLocationConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[ItemLocationEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[ItemLocationEdgeResponse, _Mapping]]] = ...) -> None: ...

class ItemLocationEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: ItemLocationResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[ItemLocationResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class ItemLocationResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "warehouse_id", "location_id", "sku", "quantity", "loose_quantity", "allocated_quantity", "created_at", "updated_at", "location", "location_type", "expiration_lot", "lpns", "product", "warehouse_product")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    LOCATION_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    LOOSE_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    LOCATION_TYPE_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_LOT_FIELD_NUMBER: _ClassVar[int]
    LPNS_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_PRODUCT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    warehouse_id: str
    location_id: str
    sku: str
    quantity: int
    loose_quantity: int
    allocated_quantity: int
    created_at: str
    updated_at: str
    location: LocationResponse
    location_type: LocationTypeResponse
    expiration_lot: LotResponse
    lpns: LicensePlateNumberConnectionResponse
    product: ProductRefResponse
    warehouse_product: WarehouseProductRefResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., location_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity: _Optional[int] = ..., loose_quantity: _Optional[int] = ..., allocated_quantity: _Optional[int] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., location: _Optional[_Union[LocationResponse, _Mapping]] = ..., location_type: _Optional[_Union[LocationTypeResponse, _Mapping]] = ..., expiration_lot: _Optional[_Union[LotResponse, _Mapping]] = ..., lpns: _Optional[_Union[LicensePlateNumberConnectionResponse, _Mapping]] = ..., product: _Optional[_Union[ProductRefResponse, _Mapping]] = ..., warehouse_product: _Optional[_Union[WarehouseProductRefResponse, _Mapping]] = ...) -> None: ...

class KitComponentResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "sku", "quantity", "product")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    sku: str
    quantity: int
    product: ProductRefResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity: _Optional[int] = ..., product: _Optional[_Union[ProductRefResponse, _Mapping]] = ...) -> None: ...

class LabelResourceResponse(_message.Message):
    __slots__ = ("pdf_location", "paper_pdf_location", "thermal_pdf_location", "image_location")
    PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    PAPER_PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    THERMAL_PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    pdf_location: str
    paper_pdf_location: str
    thermal_pdf_location: str
    image_location: str
    def __init__(self, pdf_location: _Optional[str] = ..., paper_pdf_location: _Optional[str] = ..., thermal_pdf_location: _Optional[str] = ..., image_location: _Optional[str] = ...) -> None: ...

class LastMileLabelResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "shipping_carrier", "shipping_method", "tracking_number", "tracking_url")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    TRACKING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TRACKING_URL_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    shipping_carrier: str
    shipping_method: str
    tracking_number: str
    tracking_url: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., shipping_carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., tracking_number: _Optional[str] = ..., tracking_url: _Optional[str] = ...) -> None: ...

class LicensePlateNumberConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[LicensePlateNumberEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[LicensePlateNumberEdgeResponse, _Mapping]]] = ...) -> None: ...

class LicensePlateNumberEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: LicensePlateNumberResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[LicensePlateNumberResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class LicensePlateNumberResponse(_message.Message):
    __slots__ = ("container_type", "status", "lpn_id", "sku", "units", "order")
    CONTAINER_TYPE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LPN_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    UNITS_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    container_type: str
    status: str
    lpn_id: str
    sku: str
    units: int
    order: OrderRefResponse
    def __init__(self, container_type: _Optional[str] = ..., status: _Optional[str] = ..., lpn_id: _Optional[str] = ..., sku: _Optional[str] = ..., units: _Optional[int] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ...) -> None: ...

class LineItemQuerySpecConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges", "total_count")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[LineItemQuerySpecEdgeResponse]
    total_count: int
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[LineItemQuerySpecEdgeResponse, _Mapping]]] = ..., total_count: _Optional[int] = ...) -> None: ...

class LineItemQuerySpecEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: LineItemResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[LineItemResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class LineItemRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "sku", "partner_line_item_id", "product_id", "quantity", "price", "product_name", "option_title", "fulfillment_status", "quantity_pending_fulfillment", "quantity_shipped", "warehouse", "quantity_allocated", "backorder_quantity", "custom_options", "custom_barcode", "eligible_for_return", "customs_value", "warehouse_id", "locked_to_warehouse_id", "subtotal", "barcode", "created_at", "updated_at", "order_id", "promotion_discount")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    PARTNER_LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    OPTION_TITLE_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_PENDING_FULFILLMENT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_SHIPPED_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    BACKORDER_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_BARCODE_FIELD_NUMBER: _ClassVar[int]
    ELIGIBLE_FOR_RETURN_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TO_WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    BARCODE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    PROMOTION_DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    sku: str
    partner_line_item_id: str
    product_id: str
    quantity: int
    price: str
    product_name: str
    option_title: str
    fulfillment_status: str
    quantity_pending_fulfillment: int
    quantity_shipped: int
    warehouse: str
    quantity_allocated: int
    backorder_quantity: int
    custom_options: _struct_pb2.Value
    custom_barcode: str
    eligible_for_return: bool
    customs_value: str
    warehouse_id: str
    locked_to_warehouse_id: str
    subtotal: str
    barcode: str
    created_at: str
    updated_at: str
    order_id: str
    promotion_discount: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., sku: _Optional[str] = ..., partner_line_item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., quantity: _Optional[int] = ..., price: _Optional[str] = ..., product_name: _Optional[str] = ..., option_title: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., quantity_pending_fulfillment: _Optional[int] = ..., quantity_shipped: _Optional[int] = ..., warehouse: _Optional[str] = ..., quantity_allocated: _Optional[int] = ..., backorder_quantity: _Optional[int] = ..., custom_options: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., custom_barcode: _Optional[str] = ..., eligible_for_return: _Optional[bool] = ..., customs_value: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., locked_to_warehouse_id: _Optional[str] = ..., subtotal: _Optional[str] = ..., barcode: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., order_id: _Optional[str] = ..., promotion_discount: _Optional[str] = ...) -> None: ...

class LineItemResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "sku", "partner_line_item_id", "product_id", "quantity", "price", "product_name", "option_title", "fulfillment_status", "quantity_pending_fulfillment", "quantity_shipped", "warehouse", "quantity_allocated", "backorder_quantity", "custom_options", "custom_barcode", "eligible_for_return", "customs_value", "warehouse_id", "locked_to_warehouse_id", "subtotal", "barcode", "created_at", "updated_at", "order_id", "shipped_line_item_lots", "serial_numbers", "promotion_discount", "product", "dangerous_goods_code", "tote_picks")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    PARTNER_LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NAME_FIELD_NUMBER: _ClassVar[int]
    OPTION_TITLE_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_PENDING_FULFILLMENT_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_SHIPPED_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    BACKORDER_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_OPTIONS_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_BARCODE_FIELD_NUMBER: _ClassVar[int]
    ELIGIBLE_FOR_RETURN_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    LOCKED_TO_WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    BARCODE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPPED_LINE_ITEM_LOTS_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    PROMOTION_DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    DANGEROUS_GOODS_CODE_FIELD_NUMBER: _ClassVar[int]
    TOTE_PICKS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    sku: str
    partner_line_item_id: str
    product_id: str
    quantity: int
    price: str
    product_name: str
    option_title: str
    fulfillment_status: str
    quantity_pending_fulfillment: int
    quantity_shipped: int
    warehouse: str
    quantity_allocated: int
    backorder_quantity: int
    custom_options: _struct_pb2.Value
    custom_barcode: str
    eligible_for_return: bool
    customs_value: str
    warehouse_id: str
    locked_to_warehouse_id: str
    subtotal: str
    barcode: str
    created_at: str
    updated_at: str
    order_id: str
    shipped_line_item_lots: _containers.RepeatedCompositeFieldContainer[ShippedLineItemLotResponse]
    serial_numbers: _containers.RepeatedCompositeFieldContainer[LineItemSerialNumberResponse]
    promotion_discount: str
    product: ProductResponse
    dangerous_goods_code: DangerousGoodsCodeResponse
    tote_picks: _containers.RepeatedCompositeFieldContainer[TotePickResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., sku: _Optional[str] = ..., partner_line_item_id: _Optional[str] = ..., product_id: _Optional[str] = ..., quantity: _Optional[int] = ..., price: _Optional[str] = ..., product_name: _Optional[str] = ..., option_title: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., quantity_pending_fulfillment: _Optional[int] = ..., quantity_shipped: _Optional[int] = ..., warehouse: _Optional[str] = ..., quantity_allocated: _Optional[int] = ..., backorder_quantity: _Optional[int] = ..., custom_options: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., custom_barcode: _Optional[str] = ..., eligible_for_return: _Optional[bool] = ..., customs_value: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., locked_to_warehouse_id: _Optional[str] = ..., subtotal: _Optional[str] = ..., barcode: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., order_id: _Optional[str] = ..., shipped_line_item_lots: _Optional[_Iterable[_Union[ShippedLineItemLotResponse, _Mapping]]] = ..., serial_numbers: _Optional[_Iterable[_Union[LineItemSerialNumberResponse, _Mapping]]] = ..., promotion_discount: _Optional[str] = ..., product: _Optional[_Union[ProductResponse, _Mapping]] = ..., dangerous_goods_code: _Optional[_Union[DangerousGoodsCodeResponse, _Mapping]] = ..., tote_picks: _Optional[_Iterable[_Union[TotePickResponse, _Mapping]]] = ...) -> None: ...

class LineItemSerialNumberResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "sku", "line_item_id", "serial_number", "scanned", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SCANNED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    sku: str
    line_item_id: str
    serial_number: str
    scanned: bool
    created_at: str
    updated_at: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., sku: _Optional[str] = ..., line_item_id: _Optional[str] = ..., serial_number: _Optional[str] = ..., scanned: _Optional[bool] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ...) -> None: ...

class ListAdHocChargesPayloadResponse(_message.Message):
    __slots__ = ("ad_hoc_charges",)
    AD_HOC_CHARGES_FIELD_NUMBER: _ClassVar[int]
    ad_hoc_charges: ListAdHocChargesResultResponse
    def __init__(self, ad_hoc_charges: _Optional[_Union[ListAdHocChargesResultResponse, _Mapping]] = ...) -> None: ...

class ListAdHocChargesRequest(_message.Message):
    __slots__ = ("ids", "bill_id", "customer_account_id", "date_from", "date_to", "sort", "before", "after", "first", "last", "analyze")
    IDS_FIELD_NUMBER: _ClassVar[int]
    BILL_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    DATE_FROM_FIELD_NUMBER: _ClassVar[int]
    DATE_TO_FIELD_NUMBER: _ClassVar[int]
    SORT_FIELD_NUMBER: _ClassVar[int]
    BEFORE_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    FIRST_FIELD_NUMBER: _ClassVar[int]
    LAST_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    bill_id: str
    customer_account_id: str
    date_from: str
    date_to: str
    sort: str
    before: str
    after: str
    first: int
    last: int
    analyze: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., bill_id: _Optional[str] = ..., customer_account_id: _Optional[str] = ..., date_from: _Optional[str] = ..., date_to: _Optional[str] = ..., sort: _Optional[str] = ..., before: _Optional[str] = ..., after: _Optional[str] = ..., first: _Optional[int] = ..., last: _Optional[int] = ..., analyze: _Optional[bool] = ...) -> None: ...

class ListAdHocChargesResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: ListAdHocChargesPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[ListAdHocChargesPayloadResponse, _Mapping]] = ...) -> None: ...

class ListAdHocChargesResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: AdHocChargePageResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[AdHocChargePageResponse, _Mapping]] = ...) -> None: ...

class ListBillChargesPayloadResponse(_message.Message):
    __slots__ = ("bill_charges",)
    BILL_CHARGES_FIELD_NUMBER: _ClassVar[int]
    bill_charges: ListBillChargesResultResponse
    def __init__(self, bill_charges: _Optional[_Union[ListBillChargesResultResponse, _Mapping]] = ...) -> None: ...

class ListBillChargesRequest(_message.Message):
    __slots__ = ("bill_id", "sort", "before", "after", "first", "last", "analyze")
    BILL_ID_FIELD_NUMBER: _ClassVar[int]
    SORT_FIELD_NUMBER: _ClassVar[int]
    BEFORE_FIELD_NUMBER: _ClassVar[int]
    AFTER_FIELD_NUMBER: _ClassVar[int]
    FIRST_FIELD_NUMBER: _ClassVar[int]
    LAST_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    bill_id: str
    sort: str
    before: str
    after: str
    first: int
    last: int
    analyze: bool
    def __init__(self, bill_id: _Optional[str] = ..., sort: _Optional[str] = ..., before: _Optional[str] = ..., after: _Optional[str] = ..., first: _Optional[int] = ..., last: _Optional[int] = ..., analyze: _Optional[bool] = ...) -> None: ...

class ListBillChargesResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: ListBillChargesPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[ListBillChargesPayloadResponse, _Mapping]] = ...) -> None: ...

class ListBillChargesResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: BillChargePageResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[BillChargePageResponse, _Mapping]] = ...) -> None: ...

class ListOrdersPayloadResponse(_message.Message):
    __slots__ = ("orders",)
    ORDERS_FIELD_NUMBER: _ClassVar[int]
    orders: ListOrdersResultResponse
    def __init__(self, orders: _Optional[_Union[ListOrdersResultResponse, _Mapping]] = ...) -> None: ...

class ListOrdersRequest(_message.Message):
    __slots__ = ("ids", "shop_name", "partner_order_id", "order_number", "warehouse_id", "allocated_warehouse_id", "fulfillment_status", "sku", "email", "customer_account_id", "profile", "tag", "fulfillment_status_not_in", "updated_from", "updated_to", "order_date_from", "order_date_to", "created_from", "created_to", "required_ship_date_from", "required_ship_date_to", "allocated_from", "allocated_to", "has_hold", "operator_hold", "address_hold", "payment_hold", "fraud_hold", "ready_to_ship", "has_backorder", "is_wholesale_order", "pause_shipping", "analyze")
    IDS_FIELD_NUMBER: _ClassVar[int]
    SHOP_NAME_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    TAG_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_NOT_IN_FIELD_NUMBER: _ClassVar[int]
    UPDATED_FROM_FIELD_NUMBER: _ClassVar[int]
    UPDATED_TO_FIELD_NUMBER: _ClassVar[int]
    ORDER_DATE_FROM_FIELD_NUMBER: _ClassVar[int]
    ORDER_DATE_TO_FIELD_NUMBER: _ClassVar[int]
    CREATED_FROM_FIELD_NUMBER: _ClassVar[int]
    CREATED_TO_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SHIP_DATE_FROM_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SHIP_DATE_TO_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_FROM_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_TO_FIELD_NUMBER: _ClassVar[int]
    HAS_HOLD_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_HOLD_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_HOLD_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_HOLD_FIELD_NUMBER: _ClassVar[int]
    FRAUD_HOLD_FIELD_NUMBER: _ClassVar[int]
    READY_TO_SHIP_FIELD_NUMBER: _ClassVar[int]
    HAS_BACKORDER_FIELD_NUMBER: _ClassVar[int]
    IS_WHOLESALE_ORDER_FIELD_NUMBER: _ClassVar[int]
    PAUSE_SHIPPING_FIELD_NUMBER: _ClassVar[int]
    ANALYZE_FIELD_NUMBER: _ClassVar[int]
    ids: _containers.RepeatedScalarFieldContainer[str]
    shop_name: str
    partner_order_id: str
    order_number: str
    warehouse_id: str
    allocated_warehouse_id: str
    fulfillment_status: str
    sku: str
    email: str
    customer_account_id: str
    profile: str
    tag: str
    fulfillment_status_not_in: _containers.RepeatedScalarFieldContainer[str]
    updated_from: str
    updated_to: str
    order_date_from: str
    order_date_to: str
    created_from: str
    created_to: str
    required_ship_date_from: str
    required_ship_date_to: str
    allocated_from: str
    allocated_to: str
    has_hold: bool
    operator_hold: bool
    address_hold: bool
    payment_hold: bool
    fraud_hold: bool
    ready_to_ship: bool
    has_backorder: bool
    is_wholesale_order: bool
    pause_shipping: bool
    analyze: bool
    def __init__(self, ids: _Optional[_Iterable[str]] = ..., shop_name: _Optional[str] = ..., partner_order_id: _Optional[str] = ..., order_number: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., allocated_warehouse_id: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., sku: _Optional[str] = ..., email: _Optional[str] = ..., customer_account_id: _Optional[str] = ..., profile: _Optional[str] = ..., tag: _Optional[str] = ..., fulfillment_status_not_in: _Optional[_Iterable[str]] = ..., updated_from: _Optional[str] = ..., updated_to: _Optional[str] = ..., order_date_from: _Optional[str] = ..., order_date_to: _Optional[str] = ..., created_from: _Optional[str] = ..., created_to: _Optional[str] = ..., required_ship_date_from: _Optional[str] = ..., required_ship_date_to: _Optional[str] = ..., allocated_from: _Optional[str] = ..., allocated_to: _Optional[str] = ..., has_hold: _Optional[bool] = ..., operator_hold: _Optional[bool] = ..., address_hold: _Optional[bool] = ..., payment_hold: _Optional[bool] = ..., fraud_hold: _Optional[bool] = ..., ready_to_ship: _Optional[bool] = ..., has_backorder: _Optional[bool] = ..., is_wholesale_order: _Optional[bool] = ..., pause_shipping: _Optional[bool] = ..., analyze: _Optional[bool] = ...) -> None: ...

class ListOrdersResponse(_message.Message):
    __slots__ = ("code", "msg", "request_id", "data")
    CODE_FIELD_NUMBER: _ClassVar[int]
    MSG_FIELD_NUMBER: _ClassVar[int]
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    code: int
    msg: str
    request_id: str
    data: ListOrdersPayloadResponse
    def __init__(self, code: _Optional[int] = ..., msg: _Optional[str] = ..., request_id: _Optional[str] = ..., data: _Optional[_Union[ListOrdersPayloadResponse, _Mapping]] = ...) -> None: ...

class ListOrdersResultResponse(_message.Message):
    __slots__ = ("request_id", "complexity", "data")
    REQUEST_ID_FIELD_NUMBER: _ClassVar[int]
    COMPLEXITY_FIELD_NUMBER: _ClassVar[int]
    DATA_FIELD_NUMBER: _ClassVar[int]
    request_id: str
    complexity: int
    data: OrderPageResponse
    def __init__(self, request_id: _Optional[str] = ..., complexity: _Optional[int] = ..., data: _Optional[_Union[OrderPageResponse, _Mapping]] = ...) -> None: ...

class LocationConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[LocationEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[LocationEdgeResponse, _Mapping]]] = ...) -> None: ...

class LocationEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: LocationRefResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[LocationRefResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class LocationRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "warehouse_id", "name", "zone", "pickable", "sellable", "is_hospital", "staging", "is_cart", "pick_priority", "length", "width", "height", "max_weight", "temperature", "last_counted", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ZONE_FIELD_NUMBER: _ClassVar[int]
    PICKABLE_FIELD_NUMBER: _ClassVar[int]
    SELLABLE_FIELD_NUMBER: _ClassVar[int]
    IS_HOSPITAL_FIELD_NUMBER: _ClassVar[int]
    STAGING_FIELD_NUMBER: _ClassVar[int]
    IS_CART_FIELD_NUMBER: _ClassVar[int]
    PICK_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    MAX_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    LAST_COUNTED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    warehouse_id: str
    name: str
    zone: str
    pickable: bool
    sellable: bool
    is_hospital: bool
    staging: bool
    is_cart: bool
    pick_priority: int
    length: str
    width: str
    height: str
    max_weight: str
    temperature: str
    last_counted: str
    created_at: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., name: _Optional[str] = ..., zone: _Optional[str] = ..., pickable: _Optional[bool] = ..., sellable: _Optional[bool] = ..., is_hospital: _Optional[bool] = ..., staging: _Optional[bool] = ..., is_cart: _Optional[bool] = ..., pick_priority: _Optional[int] = ..., length: _Optional[str] = ..., width: _Optional[str] = ..., height: _Optional[str] = ..., max_weight: _Optional[str] = ..., temperature: _Optional[str] = ..., last_counted: _Optional[str] = ..., created_at: _Optional[str] = ...) -> None: ...

class LocationResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "warehouse_id", "type", "name", "zone", "pickable", "sellable", "is_hospital", "staging", "is_cart", "pick_priority", "dimensions", "length", "width", "height", "max_weight", "temperature", "products", "last_counted", "created_at", "expiration_lots")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    ZONE_FIELD_NUMBER: _ClassVar[int]
    PICKABLE_FIELD_NUMBER: _ClassVar[int]
    SELLABLE_FIELD_NUMBER: _ClassVar[int]
    IS_HOSPITAL_FIELD_NUMBER: _ClassVar[int]
    STAGING_FIELD_NUMBER: _ClassVar[int]
    IS_CART_FIELD_NUMBER: _ClassVar[int]
    PICK_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    MAX_WEIGHT_FIELD_NUMBER: _ClassVar[int]
    TEMPERATURE_FIELD_NUMBER: _ClassVar[int]
    PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    LAST_COUNTED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRATION_LOTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    warehouse_id: str
    type: LocationTypeResponse
    name: str
    zone: str
    pickable: bool
    sellable: bool
    is_hospital: bool
    staging: bool
    is_cart: bool
    pick_priority: int
    dimensions: DimensionsResponse
    length: str
    width: str
    height: str
    max_weight: str
    temperature: str
    products: ProductConnectionResponse
    last_counted: str
    created_at: str
    expiration_lots: LotConnectionResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., type: _Optional[_Union[LocationTypeResponse, _Mapping]] = ..., name: _Optional[str] = ..., zone: _Optional[str] = ..., pickable: _Optional[bool] = ..., sellable: _Optional[bool] = ..., is_hospital: _Optional[bool] = ..., staging: _Optional[bool] = ..., is_cart: _Optional[bool] = ..., pick_priority: _Optional[int] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., length: _Optional[str] = ..., width: _Optional[str] = ..., height: _Optional[str] = ..., max_weight: _Optional[str] = ..., temperature: _Optional[str] = ..., products: _Optional[_Union[ProductConnectionResponse, _Mapping]] = ..., last_counted: _Optional[str] = ..., created_at: _Optional[str] = ..., expiration_lots: _Optional[_Union[LotConnectionResponse, _Mapping]] = ...) -> None: ...

class LocationTypeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "name", "daily_storage_cost", "category", "is_lpn_allowed")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    DAILY_STORAGE_COST_FIELD_NUMBER: _ClassVar[int]
    CATEGORY_FIELD_NUMBER: _ClassVar[int]
    IS_LPN_ALLOWED_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    name: str
    daily_storage_cost: str
    category: str
    is_lpn_allowed: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., name: _Optional[str] = ..., daily_storage_cost: _Optional[str] = ..., category: _Optional[str] = ..., is_lpn_allowed: _Optional[bool] = ...) -> None: ...

class LotConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[LotEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[LotEdgeResponse, _Mapping]]] = ...) -> None: ...

class LotEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: LotResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[LotResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class LotResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "po_id", "name", "sku", "created_at", "updated_at", "expires_at", "received_at", "is_active", "locations", "purchase_orders")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    PO_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    EXPIRES_AT_FIELD_NUMBER: _ClassVar[int]
    RECEIVED_AT_FIELD_NUMBER: _ClassVar[int]
    IS_ACTIVE_FIELD_NUMBER: _ClassVar[int]
    LOCATIONS_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    po_id: str
    name: str
    sku: str
    created_at: str
    updated_at: str
    expires_at: str
    received_at: str
    is_active: bool
    locations: LocationConnectionResponse
    purchase_orders: PurchaseOrderConnectionResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., po_id: _Optional[str] = ..., name: _Optional[str] = ..., sku: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., expires_at: _Optional[str] = ..., received_at: _Optional[str] = ..., is_active: _Optional[bool] = ..., locations: _Optional[_Union[LocationConnectionResponse, _Mapping]] = ..., purchase_orders: _Optional[_Union[PurchaseOrderConnectionResponse, _Mapping]] = ...) -> None: ...

class MergedOrderResponse(_message.Message):
    __slots__ = ("order_id", "is_master")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    IS_MASTER_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    is_master: bool
    def __init__(self, order_id: _Optional[str] = ..., is_master: _Optional[bool] = ...) -> None: ...

class OrderAddressResponse(_message.Message):
    __slots__ = ("first_name", "last_name", "company", "address1", "address2", "city", "state", "state_code", "zip", "country", "country_code", "email", "phone")
    FIRST_NAME_FIELD_NUMBER: _ClassVar[int]
    LAST_NAME_FIELD_NUMBER: _ClassVar[int]
    COMPANY_FIELD_NUMBER: _ClassVar[int]
    ADDRESS1_FIELD_NUMBER: _ClassVar[int]
    ADDRESS2_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    STATE_CODE_FIELD_NUMBER: _ClassVar[int]
    ZIP_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_CODE_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    first_name: str
    last_name: str
    company: str
    address1: str
    address2: str
    city: str
    state: str
    state_code: str
    zip: str
    country: str
    country_code: str
    email: str
    phone: str
    def __init__(self, first_name: _Optional[str] = ..., last_name: _Optional[str] = ..., company: _Optional[str] = ..., address1: _Optional[str] = ..., address2: _Optional[str] = ..., city: _Optional[str] = ..., state: _Optional[str] = ..., state_code: _Optional[str] = ..., zip: _Optional[str] = ..., country: _Optional[str] = ..., country_code: _Optional[str] = ..., email: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class OrderAttachmentQuerySpecConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges", "total_count")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[OrderAttachmentQuerySpecEdgeResponse]
    total_count: int
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[OrderAttachmentQuerySpecEdgeResponse, _Mapping]]] = ..., total_count: _Optional[int] = ...) -> None: ...

class OrderAttachmentQuerySpecEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: OrderAttachmentResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[OrderAttachmentResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class OrderAttachmentResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "order_id", "account_id", "description", "url", "filename", "file_type", "file_size", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    FILE_TYPE_FIELD_NUMBER: _ClassVar[int]
    FILE_SIZE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    order_id: str
    account_id: str
    description: str
    url: str
    filename: str
    file_type: str
    file_size: int
    created_at: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., order_id: _Optional[str] = ..., account_id: _Optional[str] = ..., description: _Optional[str] = ..., url: _Optional[str] = ..., filename: _Optional[str] = ..., file_type: _Optional[str] = ..., file_size: _Optional[int] = ..., created_at: _Optional[str] = ...) -> None: ...

class OrderHistoryResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "order_id", "user_id", "account_id", "username", "order_number", "information", "created_at", "order")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    USERNAME_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    INFORMATION_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    order_id: str
    user_id: str
    account_id: str
    username: str
    order_number: str
    information: str
    created_at: str
    order: OrderRefResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., order_id: _Optional[str] = ..., user_id: _Optional[str] = ..., account_id: _Optional[str] = ..., username: _Optional[str] = ..., order_number: _Optional[str] = ..., information: _Optional[str] = ..., created_at: _Optional[str] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ...) -> None: ...

class OrderHoldsResponse(_message.Message):
    __slots__ = ("fraud_hold", "address_hold", "shipping_method_hold", "operator_hold", "payment_hold", "client_hold")
    FRAUD_HOLD_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_HOLD_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_HOLD_FIELD_NUMBER: _ClassVar[int]
    OPERATOR_HOLD_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_HOLD_FIELD_NUMBER: _ClassVar[int]
    CLIENT_HOLD_FIELD_NUMBER: _ClassVar[int]
    fraud_hold: bool
    address_hold: bool
    shipping_method_hold: bool
    operator_hold: bool
    payment_hold: bool
    client_hold: bool
    def __init__(self, fraud_hold: _Optional[bool] = ..., address_hold: _Optional[bool] = ..., shipping_method_hold: _Optional[bool] = ..., operator_hold: _Optional[bool] = ..., payment_hold: _Optional[bool] = ..., client_hold: _Optional[bool] = ...) -> None: ...

class OrderLineItemAllocationResponse(_message.Message):
    __slots__ = ("order_id", "warehouse_id", "allocated_at", "line_item_id", "sku", "quantity_allocated", "is_kit_component", "allocation_reference")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_AT_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    IS_KIT_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    ALLOCATION_REFERENCE_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    warehouse_id: str
    allocated_at: str
    line_item_id: str
    sku: str
    quantity_allocated: int
    is_kit_component: bool
    allocation_reference: str
    def __init__(self, order_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., allocated_at: _Optional[str] = ..., line_item_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity_allocated: _Optional[int] = ..., is_kit_component: _Optional[bool] = ..., allocation_reference: _Optional[str] = ...) -> None: ...

class OrderPageEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: OrderResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[OrderResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class OrderPageResponse(_message.Message):
    __slots__ = ("total_count", "pageInfo", "edges")
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    total_count: int
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[OrderPageEdgeResponse]
    def __init__(self, total_count: _Optional[int] = ..., pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[OrderPageEdgeResponse, _Mapping]]] = ...) -> None: ...

class OrderRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "order_number", "partner_order_id", "shop_name", "fulfillment_status", "order_date", "total_tax", "subtotal", "total_discounts", "total_price", "box_name", "ready_to_ship", "auto_print_return_label", "custom_invoice_url", "account_id", "updated_at", "created_at", "email", "profile", "gift_note", "packing_note", "required_ship_date", "tags", "flagged", "saturday_delivery", "ignore_address_validation_errors", "skip_address_validation", "priority_flag", "allocation_priority", "source", "gift_invoice", "allow_partial", "require_signature", "adult_signature_required", "alcohol", "expected_weight_in_oz", "insurance", "insurance_amount", "currency", "has_dry_ice", "allow_split", "hold_until_date", "incoterms", "tax_id", "tax_type", "dry_ice_weight_in_lbs", "ftr_exemption", "ftr_exemption_value", "address_is_business", "tote_qa", "do_not_print_invoice", "ignore_payment_capture_errors", "service_point_id", "partner_source_name")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SHOP_NAME_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    ORDER_DATE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TAX_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DISCOUNTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    BOX_NAME_FIELD_NUMBER: _ClassVar[int]
    READY_TO_SHIP_FIELD_NUMBER: _ClassVar[int]
    AUTO_PRINT_RETURN_LABEL_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_INVOICE_URL_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    GIFT_NOTE_FIELD_NUMBER: _ClassVar[int]
    PACKING_NOTE_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SHIP_DATE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    FLAGGED_FIELD_NUMBER: _ClassVar[int]
    SATURDAY_DELIVERY_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ADDRESS_VALIDATION_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SKIP_ADDRESS_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FLAG_FIELD_NUMBER: _ClassVar[int]
    ALLOCATION_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    GIFT_INVOICE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_PARTIAL_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    ADULT_SIGNATURE_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    ALCOHOL_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_WEIGHT_IN_OZ_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    HAS_DRY_ICE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_SPLIT_FIELD_NUMBER: _ClassVar[int]
    HOLD_UNTIL_DATE_FIELD_NUMBER: _ClassVar[int]
    INCOTERMS_FIELD_NUMBER: _ClassVar[int]
    TAX_ID_FIELD_NUMBER: _ClassVar[int]
    TAX_TYPE_FIELD_NUMBER: _ClassVar[int]
    DRY_ICE_WEIGHT_IN_LBS_FIELD_NUMBER: _ClassVar[int]
    FTR_EXEMPTION_FIELD_NUMBER: _ClassVar[int]
    FTR_EXEMPTION_VALUE_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_IS_BUSINESS_FIELD_NUMBER: _ClassVar[int]
    TOTE_QA_FIELD_NUMBER: _ClassVar[int]
    DO_NOT_PRINT_INVOICE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_PAYMENT_CAPTURE_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_POINT_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    order_number: str
    partner_order_id: str
    shop_name: str
    fulfillment_status: str
    order_date: str
    total_tax: str
    subtotal: str
    total_discounts: str
    total_price: str
    box_name: str
    ready_to_ship: bool
    auto_print_return_label: bool
    custom_invoice_url: str
    account_id: str
    updated_at: str
    created_at: str
    email: str
    profile: str
    gift_note: str
    packing_note: str
    required_ship_date: str
    tags: _containers.RepeatedScalarFieldContainer[str]
    flagged: bool
    saturday_delivery: bool
    ignore_address_validation_errors: bool
    skip_address_validation: bool
    priority_flag: bool
    allocation_priority: int
    source: str
    gift_invoice: bool
    allow_partial: bool
    require_signature: bool
    adult_signature_required: bool
    alcohol: bool
    expected_weight_in_oz: str
    insurance: bool
    insurance_amount: str
    currency: str
    has_dry_ice: bool
    allow_split: bool
    hold_until_date: str
    incoterms: str
    tax_id: str
    tax_type: str
    dry_ice_weight_in_lbs: str
    ftr_exemption: str
    ftr_exemption_value: str
    address_is_business: bool
    tote_qa: bool
    do_not_print_invoice: bool
    ignore_payment_capture_errors: bool
    service_point_id: str
    partner_source_name: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., order_number: _Optional[str] = ..., partner_order_id: _Optional[str] = ..., shop_name: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., order_date: _Optional[str] = ..., total_tax: _Optional[str] = ..., subtotal: _Optional[str] = ..., total_discounts: _Optional[str] = ..., total_price: _Optional[str] = ..., box_name: _Optional[str] = ..., ready_to_ship: _Optional[bool] = ..., auto_print_return_label: _Optional[bool] = ..., custom_invoice_url: _Optional[str] = ..., account_id: _Optional[str] = ..., updated_at: _Optional[str] = ..., created_at: _Optional[str] = ..., email: _Optional[str] = ..., profile: _Optional[str] = ..., gift_note: _Optional[str] = ..., packing_note: _Optional[str] = ..., required_ship_date: _Optional[str] = ..., tags: _Optional[_Iterable[str]] = ..., flagged: _Optional[bool] = ..., saturday_delivery: _Optional[bool] = ..., ignore_address_validation_errors: _Optional[bool] = ..., skip_address_validation: _Optional[bool] = ..., priority_flag: _Optional[bool] = ..., allocation_priority: _Optional[int] = ..., source: _Optional[str] = ..., gift_invoice: _Optional[bool] = ..., allow_partial: _Optional[bool] = ..., require_signature: _Optional[bool] = ..., adult_signature_required: _Optional[bool] = ..., alcohol: _Optional[bool] = ..., expected_weight_in_oz: _Optional[str] = ..., insurance: _Optional[bool] = ..., insurance_amount: _Optional[str] = ..., currency: _Optional[str] = ..., has_dry_ice: _Optional[bool] = ..., allow_split: _Optional[bool] = ..., hold_until_date: _Optional[str] = ..., incoterms: _Optional[str] = ..., tax_id: _Optional[str] = ..., tax_type: _Optional[str] = ..., dry_ice_weight_in_lbs: _Optional[str] = ..., ftr_exemption: _Optional[str] = ..., ftr_exemption_value: _Optional[str] = ..., address_is_business: _Optional[bool] = ..., tote_qa: _Optional[bool] = ..., do_not_print_invoice: _Optional[bool] = ..., ignore_payment_capture_errors: _Optional[bool] = ..., service_point_id: _Optional[str] = ..., partner_source_name: _Optional[str] = ...) -> None: ...

class OrderResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "order_number", "partner_order_id", "shop_name", "fulfillment_status", "order_date", "total_tax", "subtotal", "total_discounts", "total_price", "box_name", "ready_to_ship", "auto_print_return_label", "custom_invoice_url", "account_id", "updated_at", "created_at", "email", "profile", "gift_note", "packing_note", "required_ship_date", "shipping_lines", "shipping_address", "billing_address", "tags", "line_items", "authorizations", "holds", "shipments", "returns", "rma_labels", "flagged", "saturday_delivery", "ignore_address_validation_errors", "skip_address_validation", "priority_flag", "allocation_priority", "allocations", "source", "third_party_shipper", "gift_invoice", "allow_partial", "require_signature", "adult_signature_required", "alcohol", "expected_weight_in_oz", "insurance", "insurance_amount", "currency", "has_dry_ice", "allow_split", "hold_until_date", "incoterms", "tax_id", "tax_type", "dry_ice_weight_in_lbs", "ftr_exemption", "ftr_exemption_value", "address_is_business", "tote_qa", "do_not_print_invoice", "ignore_payment_capture_errors", "service_point_id", "partner_source_name", "order_history", "merged_orders", "attachments", "wholesale_order")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    SHOP_NAME_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    ORDER_DATE_FIELD_NUMBER: _ClassVar[int]
    TOTAL_TAX_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    TOTAL_DISCOUNTS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    BOX_NAME_FIELD_NUMBER: _ClassVar[int]
    READY_TO_SHIP_FIELD_NUMBER: _ClassVar[int]
    AUTO_PRINT_RETURN_LABEL_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_INVOICE_URL_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    EMAIL_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    GIFT_NOTE_FIELD_NUMBER: _ClassVar[int]
    PACKING_NOTE_FIELD_NUMBER: _ClassVar[int]
    REQUIRED_SHIP_DATE_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_LINES_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    BILLING_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    AUTHORIZATIONS_FIELD_NUMBER: _ClassVar[int]
    HOLDS_FIELD_NUMBER: _ClassVar[int]
    SHIPMENTS_FIELD_NUMBER: _ClassVar[int]
    RETURNS_FIELD_NUMBER: _ClassVar[int]
    RMA_LABELS_FIELD_NUMBER: _ClassVar[int]
    FLAGGED_FIELD_NUMBER: _ClassVar[int]
    SATURDAY_DELIVERY_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ADDRESS_VALIDATION_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SKIP_ADDRESS_VALIDATION_FIELD_NUMBER: _ClassVar[int]
    PRIORITY_FLAG_FIELD_NUMBER: _ClassVar[int]
    ALLOCATION_PRIORITY_FIELD_NUMBER: _ClassVar[int]
    ALLOCATIONS_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    THIRD_PARTY_SHIPPER_FIELD_NUMBER: _ClassVar[int]
    GIFT_INVOICE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_PARTIAL_FIELD_NUMBER: _ClassVar[int]
    REQUIRE_SIGNATURE_FIELD_NUMBER: _ClassVar[int]
    ADULT_SIGNATURE_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    ALCOHOL_FIELD_NUMBER: _ClassVar[int]
    EXPECTED_WEIGHT_IN_OZ_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CURRENCY_FIELD_NUMBER: _ClassVar[int]
    HAS_DRY_ICE_FIELD_NUMBER: _ClassVar[int]
    ALLOW_SPLIT_FIELD_NUMBER: _ClassVar[int]
    HOLD_UNTIL_DATE_FIELD_NUMBER: _ClassVar[int]
    INCOTERMS_FIELD_NUMBER: _ClassVar[int]
    TAX_ID_FIELD_NUMBER: _ClassVar[int]
    TAX_TYPE_FIELD_NUMBER: _ClassVar[int]
    DRY_ICE_WEIGHT_IN_LBS_FIELD_NUMBER: _ClassVar[int]
    FTR_EXEMPTION_FIELD_NUMBER: _ClassVar[int]
    FTR_EXEMPTION_VALUE_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_IS_BUSINESS_FIELD_NUMBER: _ClassVar[int]
    TOTE_QA_FIELD_NUMBER: _ClassVar[int]
    DO_NOT_PRINT_INVOICE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_PAYMENT_CAPTURE_ERRORS_FIELD_NUMBER: _ClassVar[int]
    SERVICE_POINT_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_SOURCE_NAME_FIELD_NUMBER: _ClassVar[int]
    ORDER_HISTORY_FIELD_NUMBER: _ClassVar[int]
    MERGED_ORDERS_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    WHOLESALE_ORDER_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    order_number: str
    partner_order_id: str
    shop_name: str
    fulfillment_status: str
    order_date: str
    total_tax: str
    subtotal: str
    total_discounts: str
    total_price: str
    box_name: str
    ready_to_ship: bool
    auto_print_return_label: bool
    custom_invoice_url: str
    account_id: str
    updated_at: str
    created_at: str
    email: str
    profile: str
    gift_note: str
    packing_note: str
    required_ship_date: str
    shipping_lines: ShippingLinesResponse
    shipping_address: OrderAddressResponse
    billing_address: OrderAddressResponse
    tags: _containers.RepeatedScalarFieldContainer[str]
    line_items: LineItemQuerySpecConnectionResponse
    authorizations: _containers.RepeatedCompositeFieldContainer[AuthorizationResponse]
    holds: OrderHoldsResponse
    shipments: _containers.RepeatedCompositeFieldContainer[ShipmentResponse]
    returns: _containers.RepeatedCompositeFieldContainer[ReturnResponse]
    rma_labels: _containers.RepeatedCompositeFieldContainer[RMALabelResponse]
    flagged: bool
    saturday_delivery: bool
    ignore_address_validation_errors: bool
    skip_address_validation: bool
    priority_flag: bool
    allocation_priority: int
    allocations: _containers.RepeatedCompositeFieldContainer[OrderWarehouseAllocationResponse]
    source: str
    third_party_shipper: OrderThirdPartyShipperResponse
    gift_invoice: bool
    allow_partial: bool
    require_signature: bool
    adult_signature_required: bool
    alcohol: bool
    expected_weight_in_oz: str
    insurance: bool
    insurance_amount: str
    currency: str
    has_dry_ice: bool
    allow_split: bool
    hold_until_date: str
    incoterms: str
    tax_id: str
    tax_type: str
    dry_ice_weight_in_lbs: str
    ftr_exemption: str
    ftr_exemption_value: str
    address_is_business: bool
    tote_qa: bool
    do_not_print_invoice: bool
    ignore_payment_capture_errors: bool
    service_point_id: str
    partner_source_name: str
    order_history: _containers.RepeatedCompositeFieldContainer[OrderHistoryResponse]
    merged_orders: _containers.RepeatedCompositeFieldContainer[MergedOrderResponse]
    attachments: OrderAttachmentQuerySpecConnectionResponse
    wholesale_order: WholesaleOrderResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., order_number: _Optional[str] = ..., partner_order_id: _Optional[str] = ..., shop_name: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., order_date: _Optional[str] = ..., total_tax: _Optional[str] = ..., subtotal: _Optional[str] = ..., total_discounts: _Optional[str] = ..., total_price: _Optional[str] = ..., box_name: _Optional[str] = ..., ready_to_ship: _Optional[bool] = ..., auto_print_return_label: _Optional[bool] = ..., custom_invoice_url: _Optional[str] = ..., account_id: _Optional[str] = ..., updated_at: _Optional[str] = ..., created_at: _Optional[str] = ..., email: _Optional[str] = ..., profile: _Optional[str] = ..., gift_note: _Optional[str] = ..., packing_note: _Optional[str] = ..., required_ship_date: _Optional[str] = ..., shipping_lines: _Optional[_Union[ShippingLinesResponse, _Mapping]] = ..., shipping_address: _Optional[_Union[OrderAddressResponse, _Mapping]] = ..., billing_address: _Optional[_Union[OrderAddressResponse, _Mapping]] = ..., tags: _Optional[_Iterable[str]] = ..., line_items: _Optional[_Union[LineItemQuerySpecConnectionResponse, _Mapping]] = ..., authorizations: _Optional[_Iterable[_Union[AuthorizationResponse, _Mapping]]] = ..., holds: _Optional[_Union[OrderHoldsResponse, _Mapping]] = ..., shipments: _Optional[_Iterable[_Union[ShipmentResponse, _Mapping]]] = ..., returns: _Optional[_Iterable[_Union[ReturnResponse, _Mapping]]] = ..., rma_labels: _Optional[_Iterable[_Union[RMALabelResponse, _Mapping]]] = ..., flagged: _Optional[bool] = ..., saturday_delivery: _Optional[bool] = ..., ignore_address_validation_errors: _Optional[bool] = ..., skip_address_validation: _Optional[bool] = ..., priority_flag: _Optional[bool] = ..., allocation_priority: _Optional[int] = ..., allocations: _Optional[_Iterable[_Union[OrderWarehouseAllocationResponse, _Mapping]]] = ..., source: _Optional[str] = ..., third_party_shipper: _Optional[_Union[OrderThirdPartyShipperResponse, _Mapping]] = ..., gift_invoice: _Optional[bool] = ..., allow_partial: _Optional[bool] = ..., require_signature: _Optional[bool] = ..., adult_signature_required: _Optional[bool] = ..., alcohol: _Optional[bool] = ..., expected_weight_in_oz: _Optional[str] = ..., insurance: _Optional[bool] = ..., insurance_amount: _Optional[str] = ..., currency: _Optional[str] = ..., has_dry_ice: _Optional[bool] = ..., allow_split: _Optional[bool] = ..., hold_until_date: _Optional[str] = ..., incoterms: _Optional[str] = ..., tax_id: _Optional[str] = ..., tax_type: _Optional[str] = ..., dry_ice_weight_in_lbs: _Optional[str] = ..., ftr_exemption: _Optional[str] = ..., ftr_exemption_value: _Optional[str] = ..., address_is_business: _Optional[bool] = ..., tote_qa: _Optional[bool] = ..., do_not_print_invoice: _Optional[bool] = ..., ignore_payment_capture_errors: _Optional[bool] = ..., service_point_id: _Optional[str] = ..., partner_source_name: _Optional[str] = ..., order_history: _Optional[_Iterable[_Union[OrderHistoryResponse, _Mapping]]] = ..., merged_orders: _Optional[_Iterable[_Union[MergedOrderResponse, _Mapping]]] = ..., attachments: _Optional[_Union[OrderAttachmentQuerySpecConnectionResponse, _Mapping]] = ..., wholesale_order: _Optional[_Union[WholesaleOrderResponse, _Mapping]] = ...) -> None: ...

class OrderThirdPartyShipperResponse(_message.Message):
    __slots__ = ("account_number", "zip", "country")
    ACCOUNT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ZIP_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    account_number: str
    zip: str
    country: str
    def __init__(self, account_number: _Optional[str] = ..., zip: _Optional[str] = ..., country: _Optional[str] = ...) -> None: ...

class OrderWarehouseAllocationResponse(_message.Message):
    __slots__ = ("order_id", "warehouse_id", "allocated_at", "allocation_reference", "ready_to_ship", "line_items", "is_locked")
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_AT_FIELD_NUMBER: _ClassVar[int]
    ALLOCATION_REFERENCE_FIELD_NUMBER: _ClassVar[int]
    READY_TO_SHIP_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    IS_LOCKED_FIELD_NUMBER: _ClassVar[int]
    order_id: str
    warehouse_id: str
    allocated_at: str
    allocation_reference: str
    ready_to_ship: bool
    line_items: _containers.RepeatedCompositeFieldContainer[OrderLineItemAllocationResponse]
    is_locked: bool
    def __init__(self, order_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., allocated_at: _Optional[str] = ..., allocation_reference: _Optional[str] = ..., ready_to_ship: _Optional[bool] = ..., line_items: _Optional[_Iterable[_Union[OrderLineItemAllocationResponse, _Mapping]]] = ..., is_locked: _Optional[bool] = ...) -> None: ...

class PageInfoResponse(_message.Message):
    __slots__ = ("hasNextPage", "hasPreviousPage", "startCursor", "endCursor")
    HASNEXTPAGE_FIELD_NUMBER: _ClassVar[int]
    HASPREVIOUSPAGE_FIELD_NUMBER: _ClassVar[int]
    STARTCURSOR_FIELD_NUMBER: _ClassVar[int]
    ENDCURSOR_FIELD_NUMBER: _ClassVar[int]
    hasNextPage: bool
    hasPreviousPage: bool
    startCursor: str
    endCursor: str
    def __init__(self, hasNextPage: _Optional[bool] = ..., hasPreviousPage: _Optional[bool] = ..., startCursor: _Optional[str] = ..., endCursor: _Optional[str] = ...) -> None: ...

class ProductConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[ProductEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[ProductEdgeResponse, _Mapping]]] = ...) -> None: ...

class ProductEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: ProductRefResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[ProductRefResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class ProductImageResponse(_message.Message):
    __slots__ = ("src", "position")
    SRC_FIELD_NUMBER: _ClassVar[int]
    POSITION_FIELD_NUMBER: _ClassVar[int]
    src: str
    position: int
    def __init__(self, src: _Optional[str] = ..., position: _Optional[int] = ...) -> None: ...

class ProductRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "name", "sku", "price", "value", "value_currency", "barcode", "country_of_manufacture", "tariff_code", "kit", "kit_build", "no_air", "final_sale", "product_profile_id", "customs_value", "customs_description", "not_owned", "dropship", "needs_serial_number", "thumbnail", "large_thumbnail", "created_at", "updated_at", "product_note", "virtual", "ignore_on_invoice", "ignore_on_customs", "active", "needs_lot_tracking", "is_assembly", "packer_note", "size", "style", "merchant_product_id", "non_standard_manufacturer_product_id", "standard_manufacturer_product_id", "vendor_part_number", "consumer_package_code", "buyer_part_number", "buyer_style_number", "auto_pack", "must_ship_alone", "tags")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    BARCODE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_OF_MANUFACTURE_FIELD_NUMBER: _ClassVar[int]
    TARIFF_CODE_FIELD_NUMBER: _ClassVar[int]
    KIT_FIELD_NUMBER: _ClassVar[int]
    KIT_BUILD_FIELD_NUMBER: _ClassVar[int]
    NO_AIR_FIELD_NUMBER: _ClassVar[int]
    FINAL_SALE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_PROFILE_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NOT_OWNED_FIELD_NUMBER: _ClassVar[int]
    DROPSHIP_FIELD_NUMBER: _ClassVar[int]
    NEEDS_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_FIELD_NUMBER: _ClassVar[int]
    LARGE_THUMBNAIL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NOTE_FIELD_NUMBER: _ClassVar[int]
    VIRTUAL_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ON_INVOICE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ON_CUSTOMS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    NEEDS_LOT_TRACKING_FIELD_NUMBER: _ClassVar[int]
    IS_ASSEMBLY_FIELD_NUMBER: _ClassVar[int]
    PACKER_NOTE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    MERCHANT_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    NON_STANDARD_MANUFACTURER_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    STANDARD_MANUFACTURER_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_PACKAGE_CODE_FIELD_NUMBER: _ClassVar[int]
    BUYER_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    BUYER_STYLE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    AUTO_PACK_FIELD_NUMBER: _ClassVar[int]
    MUST_SHIP_ALONE_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    name: str
    sku: str
    price: str
    value: str
    value_currency: str
    barcode: str
    country_of_manufacture: str
    tariff_code: str
    kit: bool
    kit_build: bool
    no_air: bool
    final_sale: bool
    product_profile_id: str
    customs_value: str
    customs_description: str
    not_owned: bool
    dropship: bool
    needs_serial_number: bool
    thumbnail: str
    large_thumbnail: str
    created_at: str
    updated_at: str
    product_note: str
    virtual: bool
    ignore_on_invoice: bool
    ignore_on_customs: bool
    active: bool
    needs_lot_tracking: bool
    is_assembly: bool
    packer_note: str
    size: str
    style: str
    merchant_product_id: str
    non_standard_manufacturer_product_id: str
    standard_manufacturer_product_id: str
    vendor_part_number: str
    consumer_package_code: str
    buyer_part_number: str
    buyer_style_number: str
    auto_pack: bool
    must_ship_alone: bool
    tags: _containers.RepeatedScalarFieldContainer[str]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., name: _Optional[str] = ..., sku: _Optional[str] = ..., price: _Optional[str] = ..., value: _Optional[str] = ..., value_currency: _Optional[str] = ..., barcode: _Optional[str] = ..., country_of_manufacture: _Optional[str] = ..., tariff_code: _Optional[str] = ..., kit: _Optional[bool] = ..., kit_build: _Optional[bool] = ..., no_air: _Optional[bool] = ..., final_sale: _Optional[bool] = ..., product_profile_id: _Optional[str] = ..., customs_value: _Optional[str] = ..., customs_description: _Optional[str] = ..., not_owned: _Optional[bool] = ..., dropship: _Optional[bool] = ..., needs_serial_number: _Optional[bool] = ..., thumbnail: _Optional[str] = ..., large_thumbnail: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., product_note: _Optional[str] = ..., virtual: _Optional[bool] = ..., ignore_on_invoice: _Optional[bool] = ..., ignore_on_customs: _Optional[bool] = ..., active: _Optional[bool] = ..., needs_lot_tracking: _Optional[bool] = ..., is_assembly: _Optional[bool] = ..., packer_note: _Optional[str] = ..., size: _Optional[str] = ..., style: _Optional[str] = ..., merchant_product_id: _Optional[str] = ..., non_standard_manufacturer_product_id: _Optional[str] = ..., standard_manufacturer_product_id: _Optional[str] = ..., vendor_part_number: _Optional[str] = ..., consumer_package_code: _Optional[str] = ..., buyer_part_number: _Optional[str] = ..., buyer_style_number: _Optional[str] = ..., auto_pack: _Optional[bool] = ..., must_ship_alone: _Optional[bool] = ..., tags: _Optional[_Iterable[str]] = ...) -> None: ...

class ProductResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "name", "sku", "price", "value", "value_currency", "barcode", "country_of_manufacture", "dimensions", "tariff_code", "kit", "kit_build", "no_air", "dangerous_goods_code", "final_sale", "product_profile_id", "customs_value", "customs_description", "not_owned", "dropship", "needs_serial_number", "thumbnail", "large_thumbnail", "created_at", "updated_at", "product_note", "virtual", "ignore_on_invoice", "ignore_on_customs", "active", "needs_lot_tracking", "is_assembly", "packer_note", "size", "style", "merchant_product_id", "non_standard_manufacturer_product_id", "standard_manufacturer_product_id", "vendor_part_number", "consumer_package_code", "buyer_part_number", "buyer_style_number", "auto_pack", "must_ship_alone", "warehouse_products", "fba_inventory", "images", "tags", "vendors", "components", "kit_components", "assembly_components", "cases")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    NAME_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    BARCODE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_OF_MANUFACTURE_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    TARIFF_CODE_FIELD_NUMBER: _ClassVar[int]
    KIT_FIELD_NUMBER: _ClassVar[int]
    KIT_BUILD_FIELD_NUMBER: _ClassVar[int]
    NO_AIR_FIELD_NUMBER: _ClassVar[int]
    DANGEROUS_GOODS_CODE_FIELD_NUMBER: _ClassVar[int]
    FINAL_SALE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_PROFILE_ID_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    NOT_OWNED_FIELD_NUMBER: _ClassVar[int]
    DROPSHIP_FIELD_NUMBER: _ClassVar[int]
    NEEDS_SERIAL_NUMBER_FIELD_NUMBER: _ClassVar[int]
    THUMBNAIL_FIELD_NUMBER: _ClassVar[int]
    LARGE_THUMBNAIL_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_NOTE_FIELD_NUMBER: _ClassVar[int]
    VIRTUAL_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ON_INVOICE_FIELD_NUMBER: _ClassVar[int]
    IGNORE_ON_CUSTOMS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    NEEDS_LOT_TRACKING_FIELD_NUMBER: _ClassVar[int]
    IS_ASSEMBLY_FIELD_NUMBER: _ClassVar[int]
    PACKER_NOTE_FIELD_NUMBER: _ClassVar[int]
    SIZE_FIELD_NUMBER: _ClassVar[int]
    STYLE_FIELD_NUMBER: _ClassVar[int]
    MERCHANT_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    NON_STANDARD_MANUFACTURER_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    STANDARD_MANUFACTURER_PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CONSUMER_PACKAGE_CODE_FIELD_NUMBER: _ClassVar[int]
    BUYER_PART_NUMBER_FIELD_NUMBER: _ClassVar[int]
    BUYER_STYLE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    AUTO_PACK_FIELD_NUMBER: _ClassVar[int]
    MUST_SHIP_ALONE_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    FBA_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    TAGS_FIELD_NUMBER: _ClassVar[int]
    VENDORS_FIELD_NUMBER: _ClassVar[int]
    COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    KIT_COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    ASSEMBLY_COMPONENTS_FIELD_NUMBER: _ClassVar[int]
    CASES_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    name: str
    sku: str
    price: str
    value: str
    value_currency: str
    barcode: str
    country_of_manufacture: str
    dimensions: DimensionsResponse
    tariff_code: str
    kit: bool
    kit_build: bool
    no_air: bool
    dangerous_goods_code: DangerousGoodsCodeResponse
    final_sale: bool
    product_profile_id: str
    customs_value: str
    customs_description: str
    not_owned: bool
    dropship: bool
    needs_serial_number: bool
    thumbnail: str
    large_thumbnail: str
    created_at: str
    updated_at: str
    product_note: str
    virtual: bool
    ignore_on_invoice: bool
    ignore_on_customs: bool
    active: bool
    needs_lot_tracking: bool
    is_assembly: bool
    packer_note: str
    size: str
    style: str
    merchant_product_id: str
    non_standard_manufacturer_product_id: str
    standard_manufacturer_product_id: str
    vendor_part_number: str
    consumer_package_code: str
    buyer_part_number: str
    buyer_style_number: str
    auto_pack: bool
    must_ship_alone: bool
    warehouse_products: _containers.RepeatedCompositeFieldContainer[WarehouseProductResponse]
    fba_inventory: _containers.RepeatedCompositeFieldContainer[FbaInventoryResponse]
    images: _containers.RepeatedCompositeFieldContainer[ProductImageResponse]
    tags: _containers.RepeatedScalarFieldContainer[str]
    vendors: _containers.RepeatedCompositeFieldContainer[ProductVendorResponse]
    components: _containers.RepeatedCompositeFieldContainer[ProductRefResponse]
    kit_components: _containers.RepeatedCompositeFieldContainer[KitComponentResponse]
    assembly_components: _containers.RepeatedCompositeFieldContainer[AssemblyComponentResponse]
    cases: _containers.RepeatedCompositeFieldContainer[CaseResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., name: _Optional[str] = ..., sku: _Optional[str] = ..., price: _Optional[str] = ..., value: _Optional[str] = ..., value_currency: _Optional[str] = ..., barcode: _Optional[str] = ..., country_of_manufacture: _Optional[str] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., tariff_code: _Optional[str] = ..., kit: _Optional[bool] = ..., kit_build: _Optional[bool] = ..., no_air: _Optional[bool] = ..., dangerous_goods_code: _Optional[_Union[DangerousGoodsCodeResponse, _Mapping]] = ..., final_sale: _Optional[bool] = ..., product_profile_id: _Optional[str] = ..., customs_value: _Optional[str] = ..., customs_description: _Optional[str] = ..., not_owned: _Optional[bool] = ..., dropship: _Optional[bool] = ..., needs_serial_number: _Optional[bool] = ..., thumbnail: _Optional[str] = ..., large_thumbnail: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., product_note: _Optional[str] = ..., virtual: _Optional[bool] = ..., ignore_on_invoice: _Optional[bool] = ..., ignore_on_customs: _Optional[bool] = ..., active: _Optional[bool] = ..., needs_lot_tracking: _Optional[bool] = ..., is_assembly: _Optional[bool] = ..., packer_note: _Optional[str] = ..., size: _Optional[str] = ..., style: _Optional[str] = ..., merchant_product_id: _Optional[str] = ..., non_standard_manufacturer_product_id: _Optional[str] = ..., standard_manufacturer_product_id: _Optional[str] = ..., vendor_part_number: _Optional[str] = ..., consumer_package_code: _Optional[str] = ..., buyer_part_number: _Optional[str] = ..., buyer_style_number: _Optional[str] = ..., auto_pack: _Optional[bool] = ..., must_ship_alone: _Optional[bool] = ..., warehouse_products: _Optional[_Iterable[_Union[WarehouseProductResponse, _Mapping]]] = ..., fba_inventory: _Optional[_Iterable[_Union[FbaInventoryResponse, _Mapping]]] = ..., images: _Optional[_Iterable[_Union[ProductImageResponse, _Mapping]]] = ..., tags: _Optional[_Iterable[str]] = ..., vendors: _Optional[_Iterable[_Union[ProductVendorResponse, _Mapping]]] = ..., components: _Optional[_Iterable[_Union[ProductRefResponse, _Mapping]]] = ..., kit_components: _Optional[_Iterable[_Union[KitComponentResponse, _Mapping]]] = ..., assembly_components: _Optional[_Iterable[_Union[AssemblyComponentResponse, _Mapping]]] = ..., cases: _Optional[_Iterable[_Union[CaseResponse, _Mapping]]] = ...) -> None: ...

class ProductVendorResponse(_message.Message):
    __slots__ = ("vendor_id", "vendor_sku", "price")
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_SKU_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    vendor_id: str
    vendor_sku: str
    price: str
    def __init__(self, vendor_id: _Optional[str] = ..., vendor_sku: _Optional[str] = ..., price: _Optional[str] = ...) -> None: ...

class PurchaseOrderConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[PurchaseOrderEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[PurchaseOrderEdgeResponse, _Mapping]]] = ...) -> None: ...

class PurchaseOrderEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: PurchaseOrderResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[PurchaseOrderResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class PurchaseOrderResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "po_number", "account_id", "warehouse_id", "vendor_id", "created_at", "po_date", "date_closed", "arrived_at", "packing_note", "fulfillment_status", "po_note", "description", "partner_order_number", "subtotal", "discount", "total_price", "tax", "shipping_method", "shipping_carrier", "shipping_name", "shipping_price", "tracking_number", "pdf", "images", "payment_method", "payment_due_by", "payment_note", "locking", "locked_by_user_id", "origin_of_shipment", "ship_date")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    PO_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    PO_DATE_FIELD_NUMBER: _ClassVar[int]
    DATE_CLOSED_FIELD_NUMBER: _ClassVar[int]
    ARRIVED_AT_FIELD_NUMBER: _ClassVar[int]
    PACKING_NOTE_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_STATUS_FIELD_NUMBER: _ClassVar[int]
    PO_NOTE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SUBTOTAL_FIELD_NUMBER: _ClassVar[int]
    DISCOUNT_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PRICE_FIELD_NUMBER: _ClassVar[int]
    TAX_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_NAME_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_PRICE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PDF_FIELD_NUMBER: _ClassVar[int]
    IMAGES_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_METHOD_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_DUE_BY_FIELD_NUMBER: _ClassVar[int]
    PAYMENT_NOTE_FIELD_NUMBER: _ClassVar[int]
    LOCKING_FIELD_NUMBER: _ClassVar[int]
    LOCKED_BY_USER_ID_FIELD_NUMBER: _ClassVar[int]
    ORIGIN_OF_SHIPMENT_FIELD_NUMBER: _ClassVar[int]
    SHIP_DATE_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    po_number: str
    account_id: str
    warehouse_id: str
    vendor_id: str
    created_at: str
    po_date: str
    date_closed: str
    arrived_at: str
    packing_note: str
    fulfillment_status: str
    po_note: str
    description: str
    partner_order_number: str
    subtotal: str
    discount: str
    total_price: str
    tax: str
    shipping_method: str
    shipping_carrier: str
    shipping_name: str
    shipping_price: str
    tracking_number: str
    pdf: str
    images: str
    payment_method: str
    payment_due_by: str
    payment_note: str
    locking: str
    locked_by_user_id: str
    origin_of_shipment: str
    ship_date: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., po_number: _Optional[str] = ..., account_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., vendor_id: _Optional[str] = ..., created_at: _Optional[str] = ..., po_date: _Optional[str] = ..., date_closed: _Optional[str] = ..., arrived_at: _Optional[str] = ..., packing_note: _Optional[str] = ..., fulfillment_status: _Optional[str] = ..., po_note: _Optional[str] = ..., description: _Optional[str] = ..., partner_order_number: _Optional[str] = ..., subtotal: _Optional[str] = ..., discount: _Optional[str] = ..., total_price: _Optional[str] = ..., tax: _Optional[str] = ..., shipping_method: _Optional[str] = ..., shipping_carrier: _Optional[str] = ..., shipping_name: _Optional[str] = ..., shipping_price: _Optional[str] = ..., tracking_number: _Optional[str] = ..., pdf: _Optional[str] = ..., images: _Optional[str] = ..., payment_method: _Optional[str] = ..., payment_due_by: _Optional[str] = ..., payment_note: _Optional[str] = ..., locking: _Optional[str] = ..., locked_by_user_id: _Optional[str] = ..., origin_of_shipment: _Optional[str] = ..., ship_date: _Optional[str] = ...) -> None: ...

class RMALabelResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "order_id", "rma_id", "shipment_id", "shipping_name", "tracking_number", "status", "carrier", "shipping_method", "cost", "box_code", "dimensions", "address", "paper_pdf_location", "thermal_pdf_location", "pdf_location", "image_location", "delivered", "picked_up", "refunded", "needs_refund", "profile", "full_size_to_print", "partner_fulfillment_id", "created_at", "updated_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    RMA_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPMENT_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_NAME_FIELD_NUMBER: _ClassVar[int]
    TRACKING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    COST_FIELD_NUMBER: _ClassVar[int]
    BOX_CODE_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PAPER_PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    THERMAL_PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    IMAGE_LOCATION_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_FIELD_NUMBER: _ClassVar[int]
    PICKED_UP_FIELD_NUMBER: _ClassVar[int]
    REFUNDED_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REFUND_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    FULL_SIZE_TO_PRINT_FIELD_NUMBER: _ClassVar[int]
    PARTNER_FULFILLMENT_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    order_id: str
    rma_id: str
    shipment_id: str
    shipping_name: str
    tracking_number: str
    status: str
    carrier: str
    shipping_method: str
    cost: str
    box_code: str
    dimensions: DimensionsResponse
    address: AddressResponse
    paper_pdf_location: str
    thermal_pdf_location: str
    pdf_location: str
    image_location: str
    delivered: bool
    picked_up: bool
    refunded: bool
    needs_refund: bool
    profile: str
    full_size_to_print: str
    partner_fulfillment_id: str
    created_at: str
    updated_at: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., order_id: _Optional[str] = ..., rma_id: _Optional[str] = ..., shipment_id: _Optional[str] = ..., shipping_name: _Optional[str] = ..., tracking_number: _Optional[str] = ..., status: _Optional[str] = ..., carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., cost: _Optional[str] = ..., box_code: _Optional[str] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., address: _Optional[_Union[AddressResponse, _Mapping]] = ..., paper_pdf_location: _Optional[str] = ..., thermal_pdf_location: _Optional[str] = ..., pdf_location: _Optional[str] = ..., image_location: _Optional[str] = ..., delivered: _Optional[bool] = ..., picked_up: _Optional[bool] = ..., refunded: _Optional[bool] = ..., needs_refund: _Optional[bool] = ..., profile: _Optional[str] = ..., full_size_to_print: _Optional[str] = ..., partner_fulfillment_id: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ...) -> None: ...

class RMALabelTypeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "tracking_number", "status", "created_date", "carrier", "shipping_method", "cost", "dimensions", "length", "width", "height", "weight", "to_name", "address1", "address2", "address_city", "address_state", "address_zip", "address_country", "pdf_location")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    TRACKING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    CREATED_DATE_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    COST_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    LENGTH_FIELD_NUMBER: _ClassVar[int]
    WIDTH_FIELD_NUMBER: _ClassVar[int]
    HEIGHT_FIELD_NUMBER: _ClassVar[int]
    WEIGHT_FIELD_NUMBER: _ClassVar[int]
    TO_NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS1_FIELD_NUMBER: _ClassVar[int]
    ADDRESS2_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_CITY_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_STATE_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_ZIP_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_COUNTRY_FIELD_NUMBER: _ClassVar[int]
    PDF_LOCATION_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    tracking_number: str
    status: str
    created_date: str
    carrier: str
    shipping_method: str
    cost: str
    dimensions: DimensionsResponse
    length: float
    width: float
    height: float
    weight: float
    to_name: str
    address1: str
    address2: str
    address_city: str
    address_state: str
    address_zip: str
    address_country: str
    pdf_location: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., tracking_number: _Optional[str] = ..., status: _Optional[str] = ..., created_date: _Optional[str] = ..., carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., cost: _Optional[str] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., length: _Optional[float] = ..., width: _Optional[float] = ..., height: _Optional[float] = ..., weight: _Optional[float] = ..., to_name: _Optional[str] = ..., address1: _Optional[str] = ..., address2: _Optional[str] = ..., address_city: _Optional[str] = ..., address_state: _Optional[str] = ..., address_zip: _Optional[str] = ..., address_country: _Optional[str] = ..., pdf_location: _Optional[str] = ...) -> None: ...

class ReturnAttachmentResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "user_id", "return_id", "return_item_id", "url", "filename", "file_type", "description", "created_at")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    URL_FIELD_NUMBER: _ClassVar[int]
    FILENAME_FIELD_NUMBER: _ClassVar[int]
    FILE_TYPE_FIELD_NUMBER: _ClassVar[int]
    DESCRIPTION_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    user_id: str
    return_id: str
    return_item_id: str
    url: str
    filename: str
    file_type: str
    description: str
    created_at: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., user_id: _Optional[str] = ..., return_id: _Optional[str] = ..., return_item_id: _Optional[str] = ..., url: _Optional[str] = ..., filename: _Optional[str] = ..., file_type: _Optional[str] = ..., description: _Optional[str] = ..., created_at: _Optional[str] = ...) -> None: ...

class ReturnExchangeItemResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "return_item_id", "sku", "quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    return_item_id: str
    sku: str
    quantity: int
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., return_item_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity: _Optional[int] = ...) -> None: ...

class ReturnExchangeResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "exchange_order_id", "return_id", "account_id", "exchange_order", "exchange_items", "original_return")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_ORDER_FIELD_NUMBER: _ClassVar[int]
    EXCHANGE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    ORIGINAL_RETURN_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    exchange_order_id: str
    return_id: str
    account_id: str
    exchange_order: OrderRefResponse
    exchange_items: _containers.RepeatedCompositeFieldContainer[ReturnExchangeItemResponse]
    original_return: ReturnRefResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., exchange_order_id: _Optional[str] = ..., return_id: _Optional[str] = ..., account_id: _Optional[str] = ..., exchange_order: _Optional[_Union[OrderRefResponse, _Mapping]] = ..., exchange_items: _Optional[_Iterable[_Union[ReturnExchangeItemResponse, _Mapping]]] = ..., original_return: _Optional[_Union[ReturnRefResponse, _Mapping]] = ...) -> None: ...

class ReturnHistoryResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "return_id", "account_id", "user_id", "created_at", "body")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    BODY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    return_id: str
    account_id: str
    user_id: str
    created_at: str
    body: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., return_id: _Optional[str] = ..., account_id: _Optional[str] = ..., user_id: _Optional[str] = ..., created_at: _Optional[str] = ..., body: _Optional[str] = ...) -> None: ...

class ReturnLineItemResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "line_item_id", "warehouse_id", "product_id", "return_id", "quantity", "quantity_received", "restock", "condition", "is_component", "type", "reason", "created_at", "updated_at", "line_item", "product", "warehouse")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_ID_FIELD_NUMBER: _ClassVar[int]
    RETURN_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    RESTOCK_FIELD_NUMBER: _ClassVar[int]
    CONDITION_FIELD_NUMBER: _ClassVar[int]
    IS_COMPONENT_FIELD_NUMBER: _ClassVar[int]
    TYPE_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    line_item_id: str
    warehouse_id: str
    product_id: str
    return_id: str
    quantity: int
    quantity_received: int
    restock: int
    condition: str
    is_component: bool
    type: str
    reason: str
    created_at: str
    updated_at: str
    line_item: LineItemResponse
    product: ProductResponse
    warehouse: WarehouseResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., line_item_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., product_id: _Optional[str] = ..., return_id: _Optional[str] = ..., quantity: _Optional[int] = ..., quantity_received: _Optional[int] = ..., restock: _Optional[int] = ..., condition: _Optional[str] = ..., is_component: _Optional[bool] = ..., type: _Optional[str] = ..., reason: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., line_item: _Optional[_Union[LineItemResponse, _Mapping]] = ..., product: _Optional[_Union[ProductResponse, _Mapping]] = ..., warehouse: _Optional[_Union[WarehouseResponse, _Mapping]] = ...) -> None: ...

class ReturnRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "order_id", "partner_id", "reason", "status", "label_type", "label_cost", "cost_to_customer", "shipping_carrier", "shipping_method", "total_items_expected", "total_items_received", "total_items_restocked", "created_at", "display_issue_refund")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LABEL_TYPE_FIELD_NUMBER: _ClassVar[int]
    LABEL_COST_FIELD_NUMBER: _ClassVar[int]
    COST_TO_CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_EXPECTED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_RESTOCKED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_ISSUE_REFUND_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    order_id: str
    partner_id: str
    reason: str
    status: str
    label_type: str
    label_cost: str
    cost_to_customer: str
    shipping_carrier: str
    shipping_method: str
    total_items_expected: int
    total_items_received: int
    total_items_restocked: int
    created_at: str
    display_issue_refund: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., order_id: _Optional[str] = ..., partner_id: _Optional[str] = ..., reason: _Optional[str] = ..., status: _Optional[str] = ..., label_type: _Optional[str] = ..., label_cost: _Optional[str] = ..., cost_to_customer: _Optional[str] = ..., shipping_carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., total_items_expected: _Optional[int] = ..., total_items_received: _Optional[int] = ..., total_items_restocked: _Optional[int] = ..., created_at: _Optional[str] = ..., display_issue_refund: _Optional[bool] = ...) -> None: ...

class ReturnResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "order_id", "partner_id", "reason", "status", "label_type", "label_cost", "labels", "cost_to_customer", "shipping_carrier", "shipping_method", "dimensions", "address", "line_items", "total_items_expected", "total_items_received", "total_items_restocked", "created_at", "display_issue_refund", "order", "exchanges", "return_history", "attachments")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    PARTNER_ID_FIELD_NUMBER: _ClassVar[int]
    REASON_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    LABEL_TYPE_FIELD_NUMBER: _ClassVar[int]
    LABEL_COST_FIELD_NUMBER: _ClassVar[int]
    LABELS_FIELD_NUMBER: _ClassVar[int]
    COST_TO_CUSTOMER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_EXPECTED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    TOTAL_ITEMS_RESTOCKED_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    DISPLAY_ISSUE_REFUND_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    EXCHANGES_FIELD_NUMBER: _ClassVar[int]
    RETURN_HISTORY_FIELD_NUMBER: _ClassVar[int]
    ATTACHMENTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    order_id: str
    partner_id: str
    reason: str
    status: str
    label_type: str
    label_cost: str
    labels: _containers.RepeatedCompositeFieldContainer[RMALabelTypeResponse]
    cost_to_customer: str
    shipping_carrier: str
    shipping_method: str
    dimensions: DimensionsResponse
    address: AddressResponse
    line_items: _containers.RepeatedCompositeFieldContainer[ReturnLineItemResponse]
    total_items_expected: int
    total_items_received: int
    total_items_restocked: int
    created_at: str
    display_issue_refund: bool
    order: OrderRefResponse
    exchanges: _containers.RepeatedCompositeFieldContainer[ReturnExchangeResponse]
    return_history: _containers.RepeatedCompositeFieldContainer[ReturnHistoryResponse]
    attachments: _containers.RepeatedCompositeFieldContainer[ReturnAttachmentResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., order_id: _Optional[str] = ..., partner_id: _Optional[str] = ..., reason: _Optional[str] = ..., status: _Optional[str] = ..., label_type: _Optional[str] = ..., label_cost: _Optional[str] = ..., labels: _Optional[_Iterable[_Union[RMALabelTypeResponse, _Mapping]]] = ..., cost_to_customer: _Optional[str] = ..., shipping_carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., address: _Optional[_Union[AddressResponse, _Mapping]] = ..., line_items: _Optional[_Iterable[_Union[ReturnLineItemResponse, _Mapping]]] = ..., total_items_expected: _Optional[int] = ..., total_items_received: _Optional[int] = ..., total_items_restocked: _Optional[int] = ..., created_at: _Optional[str] = ..., display_issue_refund: _Optional[bool] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ..., exchanges: _Optional[_Iterable[_Union[ReturnExchangeResponse, _Mapping]]] = ..., return_history: _Optional[_Iterable[_Union[ReturnHistoryResponse, _Mapping]]] = ..., attachments: _Optional[_Iterable[_Union[ReturnAttachmentResponse, _Mapping]]] = ...) -> None: ...

class ShipmentLineItemConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[ShipmentLineItemEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[ShipmentLineItemEdgeResponse, _Mapping]]] = ...) -> None: ...

class ShipmentLineItemEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: ShipmentLineItemResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[ShipmentLineItemResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class ShipmentLineItemResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "line_item_id", "shipment_id", "shipping_label_id", "quantity", "line_item", "lot", "lots")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPMENT_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_LABEL_ID_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_FIELD_NUMBER: _ClassVar[int]
    LOT_FIELD_NUMBER: _ClassVar[int]
    LOTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    line_item_id: str
    shipment_id: str
    shipping_label_id: str
    quantity: int
    line_item: LineItemResponse
    lot: LotResponse
    lots: _containers.RepeatedCompositeFieldContainer[ShippedLineItemLotResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., line_item_id: _Optional[str] = ..., shipment_id: _Optional[str] = ..., shipping_label_id: _Optional[str] = ..., quantity: _Optional[int] = ..., line_item: _Optional[_Union[LineItemResponse, _Mapping]] = ..., lot: _Optional[_Union[LotResponse, _Mapping]] = ..., lots: _Optional[_Iterable[_Union[ShippedLineItemLotResponse, _Mapping]]] = ...) -> None: ...

class ShipmentResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "order_id", "user_id", "warehouse_id", "pending_shipment_id", "address", "profile", "picked_up", "needs_refund", "refunded", "delivered", "shipped_off_shiphero", "dropshipment", "completed", "created_date", "line_items", "shipping_labels", "warehouse", "order", "total_packages", "ready_to_ship", "station_name", "customer_name", "has_pack_vision_video")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    USER_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    PENDING_SHIPMENT_ID_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    PICKED_UP_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REFUND_FIELD_NUMBER: _ClassVar[int]
    REFUNDED_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_FIELD_NUMBER: _ClassVar[int]
    SHIPPED_OFF_SHIPHERO_FIELD_NUMBER: _ClassVar[int]
    DROPSHIPMENT_FIELD_NUMBER: _ClassVar[int]
    COMPLETED_FIELD_NUMBER: _ClassVar[int]
    CREATED_DATE_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_LABELS_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    TOTAL_PACKAGES_FIELD_NUMBER: _ClassVar[int]
    READY_TO_SHIP_FIELD_NUMBER: _ClassVar[int]
    STATION_NAME_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_NAME_FIELD_NUMBER: _ClassVar[int]
    HAS_PACK_VISION_VIDEO_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    order_id: str
    user_id: str
    warehouse_id: str
    pending_shipment_id: str
    address: AddressResponse
    profile: str
    picked_up: bool
    needs_refund: bool
    refunded: bool
    delivered: bool
    shipped_off_shiphero: bool
    dropshipment: bool
    completed: bool
    created_date: str
    line_items: ShipmentLineItemConnectionResponse
    shipping_labels: _containers.RepeatedCompositeFieldContainer[ShippingLabelResponse]
    warehouse: WarehouseResponse
    order: OrderRefResponse
    total_packages: int
    ready_to_ship: str
    station_name: str
    customer_name: str
    has_pack_vision_video: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., order_id: _Optional[str] = ..., user_id: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., pending_shipment_id: _Optional[str] = ..., address: _Optional[_Union[AddressResponse, _Mapping]] = ..., profile: _Optional[str] = ..., picked_up: _Optional[bool] = ..., needs_refund: _Optional[bool] = ..., refunded: _Optional[bool] = ..., delivered: _Optional[bool] = ..., shipped_off_shiphero: _Optional[bool] = ..., dropshipment: _Optional[bool] = ..., completed: _Optional[bool] = ..., created_date: _Optional[str] = ..., line_items: _Optional[_Union[ShipmentLineItemConnectionResponse, _Mapping]] = ..., shipping_labels: _Optional[_Iterable[_Union[ShippingLabelResponse, _Mapping]]] = ..., warehouse: _Optional[_Union[WarehouseResponse, _Mapping]] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ..., total_packages: _Optional[int] = ..., ready_to_ship: _Optional[str] = ..., station_name: _Optional[str] = ..., customer_name: _Optional[str] = ..., has_pack_vision_video: _Optional[bool] = ...) -> None: ...

class ShippedLineItemLotResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "line_item_id", "lot_id", "lot_name", "lot_expiration_date", "quantity")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    LOT_ID_FIELD_NUMBER: _ClassVar[int]
    LOT_NAME_FIELD_NUMBER: _ClassVar[int]
    LOT_EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    line_item_id: str
    lot_id: str
    lot_name: str
    lot_expiration_date: str
    quantity: int
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., line_item_id: _Optional[str] = ..., lot_id: _Optional[str] = ..., lot_name: _Optional[str] = ..., lot_expiration_date: _Optional[str] = ..., quantity: _Optional[int] = ...) -> None: ...

class ShippingLabelResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "shipment_id", "order_id", "box_id", "box_name", "status", "tracking_number", "alternate_tracking_id", "order_number", "order_account_id", "carrier", "shipping_name", "shipping_method", "cost", "box_code", "device_id", "delivered", "picked_up", "refunded", "needs_refund", "profile", "partner_fulfillment_id", "full_size_to_print", "packing_slip", "warehouse", "warehouse_id", "insurance_amount", "carrier_account_id", "source", "created_date", "tracking_url", "dimensions", "label", "address", "order", "shipment_line_items", "package_number", "parcelview_url", "packing_photo_url", "packer_name", "packing_method", "tracking_status", "in_shipping_container", "shipping_container_id", "last_mile_labels", "serial_numbers")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SHIPMENT_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    BOX_ID_FIELD_NUMBER: _ClassVar[int]
    BOX_NAME_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    TRACKING_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ALTERNATE_TRACKING_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    ORDER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_NAME_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    COST_FIELD_NUMBER: _ClassVar[int]
    BOX_CODE_FIELD_NUMBER: _ClassVar[int]
    DEVICE_ID_FIELD_NUMBER: _ClassVar[int]
    DELIVERED_FIELD_NUMBER: _ClassVar[int]
    PICKED_UP_FIELD_NUMBER: _ClassVar[int]
    REFUNDED_FIELD_NUMBER: _ClassVar[int]
    NEEDS_REFUND_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    PARTNER_FULFILLMENT_ID_FIELD_NUMBER: _ClassVar[int]
    FULL_SIZE_TO_PRINT_FIELD_NUMBER: _ClassVar[int]
    PACKING_SLIP_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    INSURANCE_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    CARRIER_ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SOURCE_FIELD_NUMBER: _ClassVar[int]
    CREATED_DATE_FIELD_NUMBER: _ClassVar[int]
    TRACKING_URL_FIELD_NUMBER: _ClassVar[int]
    DIMENSIONS_FIELD_NUMBER: _ClassVar[int]
    LABEL_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    SHIPMENT_LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    PACKAGE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PARCELVIEW_URL_FIELD_NUMBER: _ClassVar[int]
    PACKING_PHOTO_URL_FIELD_NUMBER: _ClassVar[int]
    PACKER_NAME_FIELD_NUMBER: _ClassVar[int]
    PACKING_METHOD_FIELD_NUMBER: _ClassVar[int]
    TRACKING_STATUS_FIELD_NUMBER: _ClassVar[int]
    IN_SHIPPING_CONTAINER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_CONTAINER_ID_FIELD_NUMBER: _ClassVar[int]
    LAST_MILE_LABELS_FIELD_NUMBER: _ClassVar[int]
    SERIAL_NUMBERS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    shipment_id: str
    order_id: str
    box_id: str
    box_name: str
    status: str
    tracking_number: str
    alternate_tracking_id: str
    order_number: str
    order_account_id: str
    carrier: str
    shipping_name: str
    shipping_method: str
    cost: str
    box_code: str
    device_id: str
    delivered: bool
    picked_up: bool
    refunded: bool
    needs_refund: bool
    profile: str
    partner_fulfillment_id: str
    full_size_to_print: str
    packing_slip: str
    warehouse: str
    warehouse_id: str
    insurance_amount: str
    carrier_account_id: str
    source: str
    created_date: str
    tracking_url: str
    dimensions: DimensionsResponse
    label: LabelResourceResponse
    address: AddressResponse
    order: OrderRefResponse
    shipment_line_items: ShipmentLineItemConnectionResponse
    package_number: int
    parcelview_url: str
    packing_photo_url: str
    packer_name: str
    packing_method: str
    tracking_status: str
    in_shipping_container: bool
    shipping_container_id: str
    last_mile_labels: LastMileLabelResponse
    serial_numbers: _containers.RepeatedCompositeFieldContainer[LineItemSerialNumberResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., shipment_id: _Optional[str] = ..., order_id: _Optional[str] = ..., box_id: _Optional[str] = ..., box_name: _Optional[str] = ..., status: _Optional[str] = ..., tracking_number: _Optional[str] = ..., alternate_tracking_id: _Optional[str] = ..., order_number: _Optional[str] = ..., order_account_id: _Optional[str] = ..., carrier: _Optional[str] = ..., shipping_name: _Optional[str] = ..., shipping_method: _Optional[str] = ..., cost: _Optional[str] = ..., box_code: _Optional[str] = ..., device_id: _Optional[str] = ..., delivered: _Optional[bool] = ..., picked_up: _Optional[bool] = ..., refunded: _Optional[bool] = ..., needs_refund: _Optional[bool] = ..., profile: _Optional[str] = ..., partner_fulfillment_id: _Optional[str] = ..., full_size_to_print: _Optional[str] = ..., packing_slip: _Optional[str] = ..., warehouse: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., insurance_amount: _Optional[str] = ..., carrier_account_id: _Optional[str] = ..., source: _Optional[str] = ..., created_date: _Optional[str] = ..., tracking_url: _Optional[str] = ..., dimensions: _Optional[_Union[DimensionsResponse, _Mapping]] = ..., label: _Optional[_Union[LabelResourceResponse, _Mapping]] = ..., address: _Optional[_Union[AddressResponse, _Mapping]] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ..., shipment_line_items: _Optional[_Union[ShipmentLineItemConnectionResponse, _Mapping]] = ..., package_number: _Optional[int] = ..., parcelview_url: _Optional[str] = ..., packing_photo_url: _Optional[str] = ..., packer_name: _Optional[str] = ..., packing_method: _Optional[str] = ..., tracking_status: _Optional[str] = ..., in_shipping_container: _Optional[bool] = ..., shipping_container_id: _Optional[str] = ..., last_mile_labels: _Optional[_Union[LastMileLabelResponse, _Mapping]] = ..., serial_numbers: _Optional[_Iterable[_Union[LineItemSerialNumberResponse, _Mapping]]] = ...) -> None: ...

class ShippingLinesResponse(_message.Message):
    __slots__ = ("title", "carrier", "method", "price")
    TITLE_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    METHOD_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    title: str
    carrier: str
    method: str
    price: str
    def __init__(self, title: _Optional[str] = ..., carrier: _Optional[str] = ..., method: _Optional[str] = ..., price: _Optional[str] = ...) -> None: ...

class StagedInventoryItemTypeResponse(_message.Message):
    __slots__ = ("line_item_id", "sku", "quantity", "case_type", "lot_id", "lot_name", "lot_expiration_date", "location_id", "location_name")
    LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    CASE_TYPE_FIELD_NUMBER: _ClassVar[int]
    LOT_ID_FIELD_NUMBER: _ClassVar[int]
    LOT_NAME_FIELD_NUMBER: _ClassVar[int]
    LOT_EXPIRATION_DATE_FIELD_NUMBER: _ClassVar[int]
    LOCATION_ID_FIELD_NUMBER: _ClassVar[int]
    LOCATION_NAME_FIELD_NUMBER: _ClassVar[int]
    line_item_id: str
    sku: str
    quantity: int
    case_type: str
    lot_id: str
    lot_name: str
    lot_expiration_date: str
    location_id: str
    location_name: str
    def __init__(self, line_item_id: _Optional[str] = ..., sku: _Optional[str] = ..., quantity: _Optional[int] = ..., case_type: _Optional[str] = ..., lot_id: _Optional[str] = ..., lot_name: _Optional[str] = ..., lot_expiration_date: _Optional[str] = ..., location_id: _Optional[str] = ..., location_name: _Optional[str] = ...) -> None: ...

class TotePickResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "sku", "created_at", "updated_at", "tote_id", "current", "picked_quantity", "quantity", "inventory_bin", "line_item", "location", "deducted")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    TOTE_ID_FIELD_NUMBER: _ClassVar[int]
    CURRENT_FIELD_NUMBER: _ClassVar[int]
    PICKED_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_BIN_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_FIELD_NUMBER: _ClassVar[int]
    LOCATION_FIELD_NUMBER: _ClassVar[int]
    DEDUCTED_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    sku: str
    created_at: str
    updated_at: str
    tote_id: str
    current: int
    picked_quantity: int
    quantity: int
    inventory_bin: str
    line_item: LineItemRefResponse
    location: LocationResponse
    deducted: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., sku: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., tote_id: _Optional[str] = ..., current: _Optional[int] = ..., picked_quantity: _Optional[int] = ..., quantity: _Optional[int] = ..., inventory_bin: _Optional[str] = ..., line_item: _Optional[_Union[LineItemRefResponse, _Mapping]] = ..., location: _Optional[_Union[LocationResponse, _Mapping]] = ..., deducted: _Optional[bool] = ...) -> None: ...

class WarehouseAddressResponse(_message.Message):
    __slots__ = ("name", "address1", "address2", "city", "state", "country", "zip", "phone")
    NAME_FIELD_NUMBER: _ClassVar[int]
    ADDRESS1_FIELD_NUMBER: _ClassVar[int]
    ADDRESS2_FIELD_NUMBER: _ClassVar[int]
    CITY_FIELD_NUMBER: _ClassVar[int]
    STATE_FIELD_NUMBER: _ClassVar[int]
    COUNTRY_FIELD_NUMBER: _ClassVar[int]
    ZIP_FIELD_NUMBER: _ClassVar[int]
    PHONE_FIELD_NUMBER: _ClassVar[int]
    name: str
    address1: str
    address2: str
    city: str
    state: str
    country: str
    zip: str
    phone: str
    def __init__(self, name: _Optional[str] = ..., address1: _Optional[str] = ..., address2: _Optional[str] = ..., city: _Optional[str] = ..., state: _Optional[str] = ..., country: _Optional[str] = ..., zip: _Optional[str] = ..., phone: _Optional[str] = ...) -> None: ...

class WarehouseProductInboundConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[WarehouseProductInboundEdgeResponse]
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[WarehouseProductInboundEdgeResponse, _Mapping]]] = ...) -> None: ...

class WarehouseProductInboundEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: WarehouseProductInboundResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[WarehouseProductInboundResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class WarehouseProductInboundResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "sku", "warehouse_id", "po_id", "purchase_order_line_item_id", "po_date", "quantity", "quantity_received", "quantity_rejected", "sell_ahead", "status")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    PO_ID_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDER_LINE_ITEM_ID_FIELD_NUMBER: _ClassVar[int]
    PO_DATE_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_RECEIVED_FIELD_NUMBER: _ClassVar[int]
    QUANTITY_REJECTED_FIELD_NUMBER: _ClassVar[int]
    SELL_AHEAD_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    sku: str
    warehouse_id: str
    po_id: str
    purchase_order_line_item_id: str
    po_date: str
    quantity: int
    quantity_received: int
    quantity_rejected: int
    sell_ahead: int
    status: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., sku: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., po_id: _Optional[str] = ..., purchase_order_line_item_id: _Optional[str] = ..., po_date: _Optional[str] = ..., quantity: _Optional[int] = ..., quantity_received: _Optional[int] = ..., quantity_rejected: _Optional[int] = ..., sell_ahead: _Optional[int] = ..., status: _Optional[str] = ...) -> None: ...

class WarehouseProductRefResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "sku", "warehouse_id", "warehouse_identifier", "price", "value", "value_currency", "on_hand", "inventory_bin", "inventory_overstock_bin", "reserve_inventory", "replenishment_level", "replenishment_max_level", "replenishment_increment", "reorder_amount", "reorder_level", "backorder", "allocated", "available", "non_sellable_quantity", "in_tote", "custom", "customs_value", "created_at", "updated_at", "sell_ahead", "active")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    ON_HAND_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_BIN_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_OVERSTOCK_BIN_FIELD_NUMBER: _ClassVar[int]
    RESERVE_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_LEVEL_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_MAX_LEVEL_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    REORDER_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    REORDER_LEVEL_FIELD_NUMBER: _ClassVar[int]
    BACKORDER_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    NON_SELLABLE_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    IN_TOTE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    SELL_AHEAD_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    sku: str
    warehouse_id: str
    warehouse_identifier: str
    price: str
    value: str
    value_currency: str
    on_hand: int
    inventory_bin: str
    inventory_overstock_bin: str
    reserve_inventory: int
    replenishment_level: int
    replenishment_max_level: int
    replenishment_increment: int
    reorder_amount: int
    reorder_level: int
    backorder: int
    allocated: int
    available: int
    non_sellable_quantity: int
    in_tote: int
    custom: bool
    customs_value: str
    created_at: str
    updated_at: str
    sell_ahead: int
    active: bool
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., sku: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., warehouse_identifier: _Optional[str] = ..., price: _Optional[str] = ..., value: _Optional[str] = ..., value_currency: _Optional[str] = ..., on_hand: _Optional[int] = ..., inventory_bin: _Optional[str] = ..., inventory_overstock_bin: _Optional[str] = ..., reserve_inventory: _Optional[int] = ..., replenishment_level: _Optional[int] = ..., replenishment_max_level: _Optional[int] = ..., replenishment_increment: _Optional[int] = ..., reorder_amount: _Optional[int] = ..., reorder_level: _Optional[int] = ..., backorder: _Optional[int] = ..., allocated: _Optional[int] = ..., available: _Optional[int] = ..., non_sellable_quantity: _Optional[int] = ..., in_tote: _Optional[int] = ..., custom: _Optional[bool] = ..., customs_value: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., sell_ahead: _Optional[int] = ..., active: _Optional[bool] = ...) -> None: ...

class WarehouseProductResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "sku", "warehouse_id", "warehouse_identifier", "price", "value", "value_currency", "on_hand", "inventory_bin", "inventory_overstock_bin", "reserve_inventory", "replenishment_level", "replenishment_max_level", "replenishment_increment", "reorder_amount", "reorder_level", "backorder", "allocated", "available", "non_sellable_quantity", "in_tote", "custom", "customs_value", "created_at", "updated_at", "sell_ahead", "active", "warehouse", "product", "inbounds", "locations")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    SKU_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_ID_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    PRICE_FIELD_NUMBER: _ClassVar[int]
    VALUE_FIELD_NUMBER: _ClassVar[int]
    VALUE_CURRENCY_FIELD_NUMBER: _ClassVar[int]
    ON_HAND_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_BIN_FIELD_NUMBER: _ClassVar[int]
    INVENTORY_OVERSTOCK_BIN_FIELD_NUMBER: _ClassVar[int]
    RESERVE_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_LEVEL_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_MAX_LEVEL_FIELD_NUMBER: _ClassVar[int]
    REPLENISHMENT_INCREMENT_FIELD_NUMBER: _ClassVar[int]
    REORDER_AMOUNT_FIELD_NUMBER: _ClassVar[int]
    REORDER_LEVEL_FIELD_NUMBER: _ClassVar[int]
    BACKORDER_FIELD_NUMBER: _ClassVar[int]
    ALLOCATED_FIELD_NUMBER: _ClassVar[int]
    AVAILABLE_FIELD_NUMBER: _ClassVar[int]
    NON_SELLABLE_QUANTITY_FIELD_NUMBER: _ClassVar[int]
    IN_TOTE_FIELD_NUMBER: _ClassVar[int]
    CUSTOM_FIELD_NUMBER: _ClassVar[int]
    CUSTOMS_VALUE_FIELD_NUMBER: _ClassVar[int]
    CREATED_AT_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    SELL_AHEAD_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    WAREHOUSE_FIELD_NUMBER: _ClassVar[int]
    PRODUCT_FIELD_NUMBER: _ClassVar[int]
    INBOUNDS_FIELD_NUMBER: _ClassVar[int]
    LOCATIONS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    sku: str
    warehouse_id: str
    warehouse_identifier: str
    price: str
    value: str
    value_currency: str
    on_hand: int
    inventory_bin: str
    inventory_overstock_bin: str
    reserve_inventory: int
    replenishment_level: int
    replenishment_max_level: int
    replenishment_increment: int
    reorder_amount: int
    reorder_level: int
    backorder: int
    allocated: int
    available: int
    non_sellable_quantity: int
    in_tote: int
    custom: bool
    customs_value: str
    created_at: str
    updated_at: str
    sell_ahead: int
    active: bool
    warehouse: WarehouseResponse
    product: ProductRefResponse
    inbounds: WarehouseProductInboundConnectionResponse
    locations: ItemLocationConnectionResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., sku: _Optional[str] = ..., warehouse_id: _Optional[str] = ..., warehouse_identifier: _Optional[str] = ..., price: _Optional[str] = ..., value: _Optional[str] = ..., value_currency: _Optional[str] = ..., on_hand: _Optional[int] = ..., inventory_bin: _Optional[str] = ..., inventory_overstock_bin: _Optional[str] = ..., reserve_inventory: _Optional[int] = ..., replenishment_level: _Optional[int] = ..., replenishment_max_level: _Optional[int] = ..., replenishment_increment: _Optional[int] = ..., reorder_amount: _Optional[int] = ..., reorder_level: _Optional[int] = ..., backorder: _Optional[int] = ..., allocated: _Optional[int] = ..., available: _Optional[int] = ..., non_sellable_quantity: _Optional[int] = ..., in_tote: _Optional[int] = ..., custom: _Optional[bool] = ..., customs_value: _Optional[str] = ..., created_at: _Optional[str] = ..., updated_at: _Optional[str] = ..., sell_ahead: _Optional[int] = ..., active: _Optional[bool] = ..., warehouse: _Optional[_Union[WarehouseResponse, _Mapping]] = ..., product: _Optional[_Union[ProductRefResponse, _Mapping]] = ..., inbounds: _Optional[_Union[WarehouseProductInboundConnectionResponse, _Mapping]] = ..., locations: _Optional[_Union[ItemLocationConnectionResponse, _Mapping]] = ...) -> None: ...

class WarehouseRelationshipResponse(_message.Message):
    __slots__ = ("from_name", "pause_shipping")
    FROM_NAME_FIELD_NUMBER: _ClassVar[int]
    PAUSE_SHIPPING_FIELD_NUMBER: _ClassVar[int]
    from_name: str
    pause_shipping: bool
    def __init__(self, from_name: _Optional[str] = ..., pause_shipping: _Optional[bool] = ...) -> None: ...

class WarehouseResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_id", "identifier", "dynamic_slotting", "invoice_email", "invoice_note", "invoice_logo_url", "phone_number", "profile", "language", "manual_order_prefix", "show_phone_on_invoice", "only_pick_orders_with_required_ship_date_today_or_earlier", "exclude_stock_from_available_to_sell", "address", "return_address", "invoice_address", "label_address", "company_name", "company_alias", "active", "products")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_ID_FIELD_NUMBER: _ClassVar[int]
    IDENTIFIER_FIELD_NUMBER: _ClassVar[int]
    DYNAMIC_SLOTTING_FIELD_NUMBER: _ClassVar[int]
    INVOICE_EMAIL_FIELD_NUMBER: _ClassVar[int]
    INVOICE_NOTE_FIELD_NUMBER: _ClassVar[int]
    INVOICE_LOGO_URL_FIELD_NUMBER: _ClassVar[int]
    PHONE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PROFILE_FIELD_NUMBER: _ClassVar[int]
    LANGUAGE_FIELD_NUMBER: _ClassVar[int]
    MANUAL_ORDER_PREFIX_FIELD_NUMBER: _ClassVar[int]
    SHOW_PHONE_ON_INVOICE_FIELD_NUMBER: _ClassVar[int]
    ONLY_PICK_ORDERS_WITH_REQUIRED_SHIP_DATE_TODAY_OR_EARLIER_FIELD_NUMBER: _ClassVar[int]
    EXCLUDE_STOCK_FROM_AVAILABLE_TO_SELL_FIELD_NUMBER: _ClassVar[int]
    ADDRESS_FIELD_NUMBER: _ClassVar[int]
    RETURN_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    INVOICE_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    LABEL_ADDRESS_FIELD_NUMBER: _ClassVar[int]
    COMPANY_NAME_FIELD_NUMBER: _ClassVar[int]
    COMPANY_ALIAS_FIELD_NUMBER: _ClassVar[int]
    ACTIVE_FIELD_NUMBER: _ClassVar[int]
    PRODUCTS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_id: str
    identifier: str
    dynamic_slotting: bool
    invoice_email: str
    invoice_note: str
    invoice_logo_url: str
    phone_number: str
    profile: str
    language: str
    manual_order_prefix: str
    show_phone_on_invoice: bool
    only_pick_orders_with_required_ship_date_today_or_earlier: bool
    exclude_stock_from_available_to_sell: bool
    address: AddressResponse
    return_address: AddressResponse
    invoice_address: AddressResponse
    label_address: AddressResponse
    company_name: str
    company_alias: str
    active: bool
    products: ProductConnectionResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_id: _Optional[str] = ..., identifier: _Optional[str] = ..., dynamic_slotting: _Optional[bool] = ..., invoice_email: _Optional[str] = ..., invoice_note: _Optional[str] = ..., invoice_logo_url: _Optional[str] = ..., phone_number: _Optional[str] = ..., profile: _Optional[str] = ..., language: _Optional[str] = ..., manual_order_prefix: _Optional[str] = ..., show_phone_on_invoice: _Optional[bool] = ..., only_pick_orders_with_required_ship_date_today_or_earlier: _Optional[bool] = ..., exclude_stock_from_available_to_sell: _Optional[bool] = ..., address: _Optional[_Union[AddressResponse, _Mapping]] = ..., return_address: _Optional[_Union[AddressResponse, _Mapping]] = ..., invoice_address: _Optional[_Union[AddressResponse, _Mapping]] = ..., label_address: _Optional[_Union[AddressResponse, _Mapping]] = ..., company_name: _Optional[str] = ..., company_alias: _Optional[str] = ..., active: _Optional[bool] = ..., products: _Optional[_Union[ProductConnectionResponse, _Mapping]] = ...) -> None: ...

class WholesaleLineItemResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "line_item", "unit_of_measure", "staged_inventory")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    LINE_ITEM_FIELD_NUMBER: _ClassVar[int]
    UNIT_OF_MEASURE_FIELD_NUMBER: _ClassVar[int]
    STAGED_INVENTORY_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    line_item: LineItemResponse
    unit_of_measure: str
    staged_inventory: _containers.RepeatedCompositeFieldContainer[StagedInventoryItemTypeResponse]
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., line_item: _Optional[_Union[LineItemResponse, _Mapping]] = ..., unit_of_measure: _Optional[str] = ..., staged_inventory: _Optional[_Iterable[_Union[StagedInventoryItemTypeResponse, _Mapping]]] = ...) -> None: ...

class WholesaleLineItemsQuerySpecConnectionResponse(_message.Message):
    __slots__ = ("pageInfo", "edges", "total_count")
    PAGEINFO_FIELD_NUMBER: _ClassVar[int]
    EDGES_FIELD_NUMBER: _ClassVar[int]
    TOTAL_COUNT_FIELD_NUMBER: _ClassVar[int]
    pageInfo: PageInfoResponse
    edges: _containers.RepeatedCompositeFieldContainer[WholesaleLineItemsQuerySpecEdgeResponse]
    total_count: int
    def __init__(self, pageInfo: _Optional[_Union[PageInfoResponse, _Mapping]] = ..., edges: _Optional[_Iterable[_Union[WholesaleLineItemsQuerySpecEdgeResponse, _Mapping]]] = ..., total_count: _Optional[int] = ...) -> None: ...

class WholesaleLineItemsQuerySpecEdgeResponse(_message.Message):
    __slots__ = ("node", "cursor")
    NODE_FIELD_NUMBER: _ClassVar[int]
    CURSOR_FIELD_NUMBER: _ClassVar[int]
    node: WholesaleLineItemResponse
    cursor: str
    def __init__(self, node: _Optional[_Union[WholesaleLineItemResponse, _Mapping]] = ..., cursor: _Optional[str] = ...) -> None: ...

class WholesaleOrderResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "version", "fulfillment_flow", "shipping_option", "staging_location_id", "picking_flow", "outbound_progress", "pickup_date", "status", "status_message", "updated_at", "preparation_date", "is_packed_externally", "packing_layout", "order_type", "gs1_labels_required", "trading_partner_id", "trading_partner_name", "store_location_number", "store_address1", "store_city", "store_country", "store_state", "store_zip", "distribution_center", "distribution_center_number", "purchase_order_type", "vendor", "vendor_id", "requested_delivery_date", "ship_not_before_date", "ship_no_later_than_date", "depositor_order_number", "department", "department_number", "customer_po_number", "division", "service_level", "internal_supplier_number", "terms_of_sale", "retailer_notes", "quote_number", "sales_requirement_code", "reference_fields", "order_id", "order", "wholesale_shipping_details", "wholesale_line_items")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    VERSION_FIELD_NUMBER: _ClassVar[int]
    FULFILLMENT_FLOW_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_OPTION_FIELD_NUMBER: _ClassVar[int]
    STAGING_LOCATION_ID_FIELD_NUMBER: _ClassVar[int]
    PICKING_FLOW_FIELD_NUMBER: _ClassVar[int]
    OUTBOUND_PROGRESS_FIELD_NUMBER: _ClassVar[int]
    PICKUP_DATE_FIELD_NUMBER: _ClassVar[int]
    STATUS_FIELD_NUMBER: _ClassVar[int]
    STATUS_MESSAGE_FIELD_NUMBER: _ClassVar[int]
    UPDATED_AT_FIELD_NUMBER: _ClassVar[int]
    PREPARATION_DATE_FIELD_NUMBER: _ClassVar[int]
    IS_PACKED_EXTERNALLY_FIELD_NUMBER: _ClassVar[int]
    PACKING_LAYOUT_FIELD_NUMBER: _ClassVar[int]
    ORDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    GS1_LABELS_REQUIRED_FIELD_NUMBER: _ClassVar[int]
    TRADING_PARTNER_ID_FIELD_NUMBER: _ClassVar[int]
    TRADING_PARTNER_NAME_FIELD_NUMBER: _ClassVar[int]
    STORE_LOCATION_NUMBER_FIELD_NUMBER: _ClassVar[int]
    STORE_ADDRESS1_FIELD_NUMBER: _ClassVar[int]
    STORE_CITY_FIELD_NUMBER: _ClassVar[int]
    STORE_COUNTRY_FIELD_NUMBER: _ClassVar[int]
    STORE_STATE_FIELD_NUMBER: _ClassVar[int]
    STORE_ZIP_FIELD_NUMBER: _ClassVar[int]
    DISTRIBUTION_CENTER_FIELD_NUMBER: _ClassVar[int]
    DISTRIBUTION_CENTER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PURCHASE_ORDER_TYPE_FIELD_NUMBER: _ClassVar[int]
    VENDOR_FIELD_NUMBER: _ClassVar[int]
    VENDOR_ID_FIELD_NUMBER: _ClassVar[int]
    REQUESTED_DELIVERY_DATE_FIELD_NUMBER: _ClassVar[int]
    SHIP_NOT_BEFORE_DATE_FIELD_NUMBER: _ClassVar[int]
    SHIP_NO_LATER_THAN_DATE_FIELD_NUMBER: _ClassVar[int]
    DEPOSITOR_ORDER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_FIELD_NUMBER: _ClassVar[int]
    DEPARTMENT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    CUSTOMER_PO_NUMBER_FIELD_NUMBER: _ClassVar[int]
    DIVISION_FIELD_NUMBER: _ClassVar[int]
    SERVICE_LEVEL_FIELD_NUMBER: _ClassVar[int]
    INTERNAL_SUPPLIER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    TERMS_OF_SALE_FIELD_NUMBER: _ClassVar[int]
    RETAILER_NOTES_FIELD_NUMBER: _ClassVar[int]
    QUOTE_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SALES_REQUIREMENT_CODE_FIELD_NUMBER: _ClassVar[int]
    REFERENCE_FIELDS_FIELD_NUMBER: _ClassVar[int]
    ORDER_ID_FIELD_NUMBER: _ClassVar[int]
    ORDER_FIELD_NUMBER: _ClassVar[int]
    WHOLESALE_SHIPPING_DETAILS_FIELD_NUMBER: _ClassVar[int]
    WHOLESALE_LINE_ITEMS_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    version: str
    fulfillment_flow: str
    shipping_option: str
    staging_location_id: int
    picking_flow: str
    outbound_progress: str
    pickup_date: str
    status: str
    status_message: str
    updated_at: str
    preparation_date: str
    is_packed_externally: bool
    packing_layout: _struct_pb2.Value
    order_type: str
    gs1_labels_required: bool
    trading_partner_id: str
    trading_partner_name: str
    store_location_number: str
    store_address1: str
    store_city: str
    store_country: str
    store_state: str
    store_zip: str
    distribution_center: str
    distribution_center_number: str
    purchase_order_type: str
    vendor: str
    vendor_id: str
    requested_delivery_date: str
    ship_not_before_date: str
    ship_no_later_than_date: str
    depositor_order_number: str
    department: str
    department_number: str
    customer_po_number: str
    division: str
    service_level: str
    internal_supplier_number: str
    terms_of_sale: str
    retailer_notes: str
    quote_number: str
    sales_requirement_code: str
    reference_fields: _struct_pb2.Value
    order_id: str
    order: OrderRefResponse
    wholesale_shipping_details: _containers.RepeatedCompositeFieldContainer[WholesaleShippingDetailsResponse]
    wholesale_line_items: WholesaleLineItemsQuerySpecConnectionResponse
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., version: _Optional[str] = ..., fulfillment_flow: _Optional[str] = ..., shipping_option: _Optional[str] = ..., staging_location_id: _Optional[int] = ..., picking_flow: _Optional[str] = ..., outbound_progress: _Optional[str] = ..., pickup_date: _Optional[str] = ..., status: _Optional[str] = ..., status_message: _Optional[str] = ..., updated_at: _Optional[str] = ..., preparation_date: _Optional[str] = ..., is_packed_externally: _Optional[bool] = ..., packing_layout: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., order_type: _Optional[str] = ..., gs1_labels_required: _Optional[bool] = ..., trading_partner_id: _Optional[str] = ..., trading_partner_name: _Optional[str] = ..., store_location_number: _Optional[str] = ..., store_address1: _Optional[str] = ..., store_city: _Optional[str] = ..., store_country: _Optional[str] = ..., store_state: _Optional[str] = ..., store_zip: _Optional[str] = ..., distribution_center: _Optional[str] = ..., distribution_center_number: _Optional[str] = ..., purchase_order_type: _Optional[str] = ..., vendor: _Optional[str] = ..., vendor_id: _Optional[str] = ..., requested_delivery_date: _Optional[str] = ..., ship_not_before_date: _Optional[str] = ..., ship_no_later_than_date: _Optional[str] = ..., depositor_order_number: _Optional[str] = ..., department: _Optional[str] = ..., department_number: _Optional[str] = ..., customer_po_number: _Optional[str] = ..., division: _Optional[str] = ..., service_level: _Optional[str] = ..., internal_supplier_number: _Optional[str] = ..., terms_of_sale: _Optional[str] = ..., retailer_notes: _Optional[str] = ..., quote_number: _Optional[str] = ..., sales_requirement_code: _Optional[str] = ..., reference_fields: _Optional[_Union[_struct_pb2.Value, _Mapping]] = ..., order_id: _Optional[str] = ..., order: _Optional[_Union[OrderRefResponse, _Mapping]] = ..., wholesale_shipping_details: _Optional[_Iterable[_Union[WholesaleShippingDetailsResponse, _Mapping]]] = ..., wholesale_line_items: _Optional[_Union[WholesaleLineItemsQuerySpecConnectionResponse, _Mapping]] = ...) -> None: ...

class WholesaleShippingDetailsResponse(_message.Message):
    __slots__ = ("id", "legacy_id", "account_number", "scac", "carrier", "shipping_method", "bill_of_lading", "cost", "trailer_number", "pro_number", "gs1_company_prefix", "courier")
    ID_FIELD_NUMBER: _ClassVar[int]
    LEGACY_ID_FIELD_NUMBER: _ClassVar[int]
    ACCOUNT_NUMBER_FIELD_NUMBER: _ClassVar[int]
    SCAC_FIELD_NUMBER: _ClassVar[int]
    CARRIER_FIELD_NUMBER: _ClassVar[int]
    SHIPPING_METHOD_FIELD_NUMBER: _ClassVar[int]
    BILL_OF_LADING_FIELD_NUMBER: _ClassVar[int]
    COST_FIELD_NUMBER: _ClassVar[int]
    TRAILER_NUMBER_FIELD_NUMBER: _ClassVar[int]
    PRO_NUMBER_FIELD_NUMBER: _ClassVar[int]
    GS1_COMPANY_PREFIX_FIELD_NUMBER: _ClassVar[int]
    COURIER_FIELD_NUMBER: _ClassVar[int]
    id: str
    legacy_id: int
    account_number: str
    scac: str
    carrier: str
    shipping_method: str
    bill_of_lading: str
    cost: str
    trailer_number: str
    pro_number: str
    gs1_company_prefix: str
    courier: str
    def __init__(self, id: _Optional[str] = ..., legacy_id: _Optional[int] = ..., account_number: _Optional[str] = ..., scac: _Optional[str] = ..., carrier: _Optional[str] = ..., shipping_method: _Optional[str] = ..., bill_of_lading: _Optional[str] = ..., cost: _Optional[str] = ..., trailer_number: _Optional[str] = ..., pro_number: _Optional[str] = ..., gs1_company_prefix: _Optional[str] = ..., courier: _Optional[str] = ...) -> None: ...
