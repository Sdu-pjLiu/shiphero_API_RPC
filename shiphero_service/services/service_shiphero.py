from shiphero_service.services.forwarding import forward_rpc_errors
# 实现 ShipHero 查询和写入接口，调用业务处理模块并返回序列化结果。
from django_socio_grpc.decorators import grpc_action
from django_socio_grpc.generics import GenericService
from rest_framework.exceptions import ValidationError

from shiphero_service.processes.process_account import AccountProcess
from shiphero_service.processes.process_billing import BillingProcess
from shiphero_service.processes.process_container import ContainerProcess
from shiphero_service.processes.process_cycle_count import CycleCountProcess
from shiphero_service.processes.process_data_export import DataExportProcess
from shiphero_service.processes.process_inbound import InboundProcess
from shiphero_service.processes.process_inventory import InventoryProcess
from shiphero_service.processes.process_labor import LaborProcess
from shiphero_service.processes.process_lpn import LpnProcess
from shiphero_service.processes.process_order import OrderProcess
from shiphero_service.processes.process_packaging import PackagingProcess
from shiphero_service.processes.process_product import ProductProcess
from shiphero_service.processes.process_purchase import PurchaseProcess
from shiphero_service.processes.process_return import ReturnProcess
from shiphero_service.processes.process_shipment import ShipmentProcess
from shiphero_service.processes.process_shipping import ShippingProcess
from shiphero_service.processes.process_tote import ToteProcess
from shiphero_service.processes.process_utility import UtilityProcess
from shiphero_service.processes.process_warehouse import WarehouseProcess
from shiphero_service.processes.process_webhook import WebhookProcess
from shiphero_service.processes.process_wholesale import WholesaleProcess
from shiphero_service.processes.process_work_order import WorkOrderProcess
from shiphero_service.serializers.mutation_input import request_values
from shiphero_service.serializers.serializer_account import (
    GetAccountRequestSerializer,
    GetAccountResponseSerializer,
    GetMeRequestSerializer,
    GetMeResponseSerializer,
    GetUserQuotaResponseSerializer,
    GetUserRequestSerializer,
    GetUserResponseSerializer,
    ListUsersRequestSerializer,
    ListUsersResponseSerializer,
    UpdateUserRequestSerializer,
    UpdateUserResponseSerializer,
)
from shiphero_service.serializers.serializer_billing import (
    AddBillAdHocChargeRequestSerializer,
    AddBillAdHocChargeResponseSerializer,
    CreateBillExportRequestSerializer,
    CreateBillExportResponseSerializer,
    CreateBillRequestSerializer,
    CreateBillResponseSerializer,
    DeleteBillRequestSerializer,
    DeleteBillResponseSerializer,
    GetBillChargeRequestSerializer,
    GetBillChargeResponseSerializer,
    GetBillRequestSerializer,
    GetBillResponseSerializer,
    GetBillingProfileRequestSerializer,
    GetBillingProfileResponseSerializer,
    GetFulfillmentInvoiceRequestSerializer,
    GetFulfillmentInvoiceResponseSerializer,
    ListAdHocChargesRequestSerializer,
    ListAdHocChargesResponseSerializer,
    ListBillChargesRequestSerializer,
    ListBillChargesResponseSerializer,
    ListBillingProfilesRequestSerializer,
    ListBillingProfilesResponseSerializer,
    ListBillsRequestSerializer,
    ListBillsResponseSerializer,
    ListFulfillmentInvoicesRequestSerializer,
    ListFulfillmentInvoicesResponseSerializer,
    RecalculateBillRequestSerializer,
    RecalculateBillResponseSerializer,
    SubmitBillRequestSerializer,
    SubmitBillResponseSerializer,
    UpdateBillAdHocChargeRequestSerializer,
    UpdateBillAdHocChargeResponseSerializer,
    UpdateBillRequestSerializer,
    UpdateBillResponseSerializer,
)
from shiphero_service.serializers.serializer_container import (
    AddShippingLabelToContainerRequestSerializer,
    AddShippingLabelToContainerResponseSerializer,
    CreateShippingContainersRequestSerializer,
    CreateShippingContainersResponseSerializer,
    DeleteShippingContainersRequestSerializer,
    DeleteShippingContainersResponseSerializer,
    GetShippingContainerRequestSerializer,
    GetShippingContainerResponseSerializer,
    ListShippingContainersRequestSerializer,
    ListShippingContainersResponseSerializer,
    PrintShippingContainerBarcodeLabelsRequestSerializer,
    PrintShippingContainerBarcodeLabelsResponseSerializer,
    RemoveShippingLabelFromContainerRequestSerializer,
    RemoveShippingLabelFromContainerResponseSerializer,
)
from shiphero_service.serializers.serializer_cycle_count import (
    CreateItemsCycleCountRequestSerializer,
    CreateItemsCycleCountResponseSerializer,
    CreateLocationsCycleCountRequestSerializer,
    CreateLocationsCycleCountResponseSerializer,
    CreateRecountCycleCountRequestSerializer,
    CreateRecountCycleCountResponseSerializer,
    GetCycleCountRequestSerializer,
    GetCycleCountResponseSerializer,
    ListCycleCountsRequestSerializer,
    ListCycleCountsResponseSerializer,
)
from shiphero_service.serializers.serializer_data_export import (
    GetLakeheroDataExportRequestSerializer,
    GetLakeheroDataExportResponseSerializer,
    GetRecurringDataExportRequestSerializer,
    GetRecurringDataExportResponseSerializer,
    ListDataExportsRequestSerializer,
    ListDataExportsResponseSerializer,
)
from shiphero_service.serializers.serializer_inbound import (
    CreateInboundShipmentRequestSerializer,
    CreateInboundShipmentResponseSerializer,
    DeleteInboundShipmentRequestSerializer,
    DeleteInboundShipmentResponseSerializer,
    GetInboundShipmentLocationSummaryRequestSerializer,
    GetInboundShipmentLocationSummaryResponseSerializer,
    GetInboundShipmentRequestSerializer,
    GetInboundShipmentResponseSerializer,
    GetInboundShipmentSummaryRequestSerializer,
    GetInboundShipmentSummaryResponseSerializer,
    ListInboundShipmentImagesRequestSerializer,
    ListInboundShipmentImagesResponseSerializer,
    ListInboundShipmentsRequestSerializer,
    ListInboundShipmentsResponseSerializer,
    UpdateInboundShipmentRequestSerializer,
    UpdateInboundShipmentResponseSerializer,
)
from shiphero_service.serializers.serializer_inventory import (
    AbortInventorySnapshotRequestSerializer,
    AbortInventorySnapshotResponseSerializer,
    AbortInventorySyncRequestSerializer,
    AbortInventorySyncResponseSerializer,
    AddInventoryRequestSerializer,
    AddInventoryResponseSerializer,
    AddVendorProductRequestSerializer,
    AddVendorProductResponseSerializer,
    AssignLotToLocationRequestSerializer,
    AssignLotToLocationResponseSerializer,
    BulkCreateLocationsRequestSerializer,
    BulkCreateLocationsResponseSerializer,
    CreateLocationRequestSerializer,
    CreateLocationResponseSerializer,
    CreateLotRequestSerializer,
    CreateLotResponseSerializer,
    CreateVendorRequestSerializer,
    CreateVendorResponseSerializer,
    DeleteItemLocationsRequestSerializer,
    DeleteItemLocationsResponseSerializer,
    DeleteLocationRequestSerializer,
    DeleteLocationResponseSerializer,
    DeleteLotRequestSerializer,
    DeleteLotResponseSerializer,
    DeleteVendorRequestSerializer,
    DeleteVendorResponseSerializer,
    GenerateInventorySnapshotRequestSerializer,
    GenerateInventorySnapshotResponseSerializer,
    GetInventorySnapshotRequestSerializer,
    GetInventorySnapshotResponseSerializer,
    GetInventorySyncStatusRequestSerializer,
    GetInventorySyncStatusResponseSerializer,
    GetLocationRequestSerializer,
    GetLocationResponseSerializer,
    ListExpirationLotsRequestSerializer,
    ListExpirationLotsResponseSerializer,
    ListInventoryChangesRequestSerializer,
    ListInventoryChangesResponseSerializer,
    ListInventorySnapshotsRequestSerializer,
    ListInventorySnapshotsResponseSerializer,
    ListInventorySyncItemsStatusRequestSerializer,
    ListInventorySyncItemsStatusResponseSerializer,
    ListInventorySyncStatusesRequestSerializer,
    ListInventorySyncStatusesResponseSerializer,
    ListItemLocationsRequestSerializer,
    ListItemLocationsResponseSerializer,
    ListLocationsRequestSerializer,
    ListLocationsResponseSerializer,
    ListVendorsRequestSerializer,
    ListVendorsResponseSerializer,
    ListWarehouseProductsRequestSerializer,
    ListWarehouseProductsResponseSerializer,
    RemoveInventoryRequestSerializer,
    RemoveInventoryResponseSerializer,
    RemoveVendorProductRequestSerializer,
    RemoveVendorProductResponseSerializer,
    ReplaceInventoryRequestSerializer,
    ReplaceInventoryResponseSerializer,
    SubtractInventoryRequestSerializer,
    SubtractInventoryResponseSerializer,
    SyncInventoryRequestSerializer,
    SyncInventoryResponseSerializer,
    TransferInventoryRequestSerializer,
    TransferInventoryResponseSerializer,
    UpdateLocationRequestSerializer,
    UpdateLocationResponseSerializer,
    UpdateLotRequestSerializer,
    UpdateLotResponseSerializer,
    UpdateLotsRequestSerializer,
    UpdateLotsResponseSerializer,
)
from shiphero_service.serializers.serializer_labor import (
    GetPackersPerformanceDashboardRequestSerializer,
    GetPackersPerformanceDashboardResponseSerializer,
    GetPickersPerformanceDashboardRequestSerializer,
    GetPickersPerformanceDashboardResponseSerializer,
    ListLaborJobsRequestSerializer,
    ListLaborJobsResponseSerializer,
    ListLaborUnitsRequestSerializer,
    ListLaborUnitsResponseSerializer,
    ListLaborWorkersRequestSerializer,
    ListLaborWorkersResponseSerializer,
    ListPacksPerDayRequestSerializer,
    ListPacksPerDayResponseSerializer,
    ListPicksPerDayRequestSerializer,
    ListPicksPerDayResponseSerializer,
)
from shiphero_service.serializers.serializer_lpn import (
    CreateLicensePlateNumbersRequestSerializer,
    CreateLicensePlateNumbersResponseSerializer,
    ListLicensePlateNumbersRequestSerializer,
    ListLicensePlateNumbersResponseSerializer,
    MoveLicensePlateNumbersRequestSerializer,
    MoveLicensePlateNumbersResponseSerializer,
)
from shiphero_service.serializers.serializer_order import (
    AddOrderAttachmentRequestSerializer,
    AddOrderAttachmentResponseSerializer,
    AddOrderHistoryEntryRequestSerializer,
    AddOrderHistoryEntryResponseSerializer,
    AddOrderLineItemsRequestSerializer,
    AddOrderLineItemsResponseSerializer,
    AddOrderTagsRequestSerializer,
    AddOrderTagsResponseSerializer,
    BulkAddOrderTagsRequestSerializer,
    BulkAddOrderTagsResponseSerializer,
    BulkRemoveOrderTagsRequestSerializer,
    BulkRemoveOrderTagsResponseSerializer,
    CancelOrderRequestSerializer,
    CancelOrderResponseSerializer,
    ChangeOrderWarehouseRequestSerializer,
    ChangeOrderWarehouseResponseSerializer,
    ClearOrderTagsRequestSerializer,
    ClearOrderTagsResponseSerializer,
    CreateOrderFulfillmentStatusRequestSerializer,
    CreateOrderFulfillmentStatusResponseSerializer,
    CreateOrderRequestSerializer,
    CreateOrderResponseSerializer,
    FulfillOrderRequestSerializer,
    FulfillOrderResponseSerializer,
    GetOrderRequestSerializer,
    GetOrderResponseSerializer,
    ListMergeableOrdersRequestSerializer,
    ListMergeableOrdersResponseSerializer,
    ListOrderHistoryRequestSerializer,
    ListOrderHistoryResponseSerializer,
    ListOrdersRequestSerializer,
    ListOrdersResponseSerializer,
    MergeOrdersRequestSerializer,
    MergeOrdersResponseSerializer,
    RemoveOrderLineItemsRequestSerializer,
    RemoveOrderLineItemsResponseSerializer,
    SetOrderLineItemSkuRequestSerializer,
    SetOrderLineItemSkuResponseSerializer,
    UnmergeOrdersRequestSerializer,
    UnmergeOrdersResponseSerializer,
    UpdateOrderFulfillmentStatusRequestSerializer,
    UpdateOrderFulfillmentStatusResponseSerializer,
    UpdateOrderHoldsRequestSerializer,
    UpdateOrderHoldsResponseSerializer,
    UpdateOrderLineItemsRequestSerializer,
    UpdateOrderLineItemsResponseSerializer,
    UpdateOrderRequestSerializer,
    UpdateOrderResponseSerializer,
    UpdateOrderTagsRequestSerializer,
    UpdateOrderTagsResponseSerializer,
)
from shiphero_service.serializers.serializer_packaging import (
    CreateCustomBoxRequestSerializer,
    CreateCustomBoxResponseSerializer,
    DeleteCustomBoxRequestSerializer,
    DeleteCustomBoxResponseSerializer,
    GetCarrierBoxRequestSerializer,
    GetCarrierBoxResponseSerializer,
    GetCustomBoxRequestSerializer,
    GetCustomBoxResponseSerializer,
    ListCarrierBoxesRequestSerializer,
    ListCarrierBoxesResponseSerializer,
    ListCustomBoxesRequestSerializer,
    ListCustomBoxesResponseSerializer,
    UpdateCarrierBoxRequestSerializer,
    UpdateCarrierBoxResponseSerializer,
    UpdateCustomBoxRequestSerializer,
    UpdateCustomBoxResponseSerializer,
)
from shiphero_service.serializers.serializer_product import (
    AddAssemblyComponentsRequestSerializer,
    AddAssemblyComponentsResponseSerializer,
    AddProductToWarehouseRequestSerializer,
    AddProductToWarehouseResponseSerializer,
    BuildKitRequestSerializer,
    BuildKitResponseSerializer,
    ClearAssemblyComponentsRequestSerializer,
    ClearAssemblyComponentsResponseSerializer,
    ClearKitRequestSerializer,
    ClearKitResponseSerializer,
    CreateProductRequestSerializer,
    CreateProductResponseSerializer,
    DeleteProductImageRequestSerializer,
    DeleteProductImageResponseSerializer,
    DeleteProductRequestSerializer,
    DeleteProductResponseSerializer,
    GetProductRequestSerializer,
    GetProductResponseSerializer,
    ListProductProfilesRequestSerializer,
    ListProductProfilesResponseSerializer,
    ListProductStoresRequestSerializer,
    ListProductStoresResponseSerializer,
    ListProductsRequestSerializer,
    ListProductsResponseSerializer,
    RemoveAssemblyComponentsRequestSerializer,
    RemoveAssemblyComponentsResponseSerializer,
    RemoveKitComponentsRequestSerializer,
    RemoveKitComponentsResponseSerializer,
    UpdateAssemblyComponentsRequestSerializer,
    UpdateAssemblyComponentsResponseSerializer,
    UpdateProductRequestSerializer,
    UpdateProductResponseSerializer,
    UpdateWarehouseProductRequestSerializer,
    UpdateWarehouseProductResponseSerializer,
)
from shiphero_service.serializers.serializer_purchase import (
    AddPurchaseOrderAttachmentRequestSerializer,
    AddPurchaseOrderAttachmentResponseSerializer,
    CancelPurchaseOrderRequestSerializer,
    CancelPurchaseOrderResponseSerializer,
    ClosePurchaseOrderRequestSerializer,
    ClosePurchaseOrderResponseSerializer,
    CreatePurchaseOrderRequestSerializer,
    CreatePurchaseOrderResponseSerializer,
    GetPurchaseOrderRequestSerializer,
    GetPurchaseOrderResponseSerializer,
    ListPurchaseOrdersRequestSerializer,
    ListPurchaseOrdersResponseSerializer,
    SetPurchaseOrderFulfillmentStatusRequestSerializer,
    SetPurchaseOrderFulfillmentStatusResponseSerializer,
    UpdatePurchaseOrderRequestSerializer,
    UpdatePurchaseOrderResponseSerializer,
)
from shiphero_service.serializers.serializer_return import (
    AddReturnAttachmentRequestSerializer,
    AddReturnAttachmentResponseSerializer,
    CreateReturnExchangeRequestSerializer,
    CreateReturnExchangeResponseSerializer,
    CreateReturnRequestSerializer,
    CreateReturnResponseSerializer,
    GetReturnExchangeRequestSerializer,
    GetReturnExchangeResponseSerializer,
    GetReturnRequestSerializer,
    GetReturnResponseSerializer,
    ListReturnsRequestSerializer,
    ListReturnsResponseSerializer,
    ReceiveReturnLineItemRequestSerializer,
    ReceiveReturnLineItemResponseSerializer,
    UpdateReturnStatusRequestSerializer,
    UpdateReturnStatusResponseSerializer,
)
from shiphero_service.serializers.serializer_shipment import (
    CreateShipmentRequestSerializer,
    CreateShipmentResponseSerializer,
    CreateShipmentShippingLabelRequestSerializer,
    CreateShipmentShippingLabelResponseSerializer,
    GetShipmentRequestSerializer,
    GetShipmentResponseSerializer,
    ListShipmentsRequestSerializer,
    ListShipmentsResponseSerializer,
)
from shiphero_service.serializers.serializer_shipping import (
    CreateShippingPlanRequestSerializer,
    CreateShippingPlanResponseSerializer,
    GetShippingPlanRequestSerializer,
    GetShippingPlanResponseSerializer,
)
from shiphero_service.serializers.serializer_tote import (
    ClearToteContentsRequestSerializer,
    ClearToteContentsResponseSerializer,
    ClearToteRequestSerializer,
    ClearToteResponseSerializer,
    CreateToteRequestSerializer,
    CreateToteResponseSerializer,
    DeleteToteRequestSerializer,
    DeleteToteResponseSerializer,
    GetToteRequestSerializer,
    GetToteResponseSerializer,
    ListToteHistoryRequestSerializer,
    ListToteHistoryResponseSerializer,
    ListTotesRequestSerializer,
    ListTotesResponseSerializer,
    TransferToteToLocationRequestSerializer,
    TransferToteToLocationResponseSerializer,
    UpdateToteRequestSerializer,
    UpdateToteResponseSerializer,
)
from shiphero_service.serializers.serializer_utility import (
    GetMutationNodeRequestSerializer,
    GetMutationNodeResponseSerializer,
    GetNodeRequestSerializer,
    GetNodeResponseSerializer,
    GetUuidRequestSerializer,
    GetUuidResponseSerializer,
)
from shiphero_service.serializers.serializer_warehouse import (
    CreateWarehouseProfileRequestSerializer,
    CreateWarehouseProfileResponseSerializer,
    CreateWarehouseRequestSerializer,
    CreateWarehouseResponseSerializer,
    DeleteWarehouseProductRequestSerializer,
    DeleteWarehouseProductResponseSerializer,
)
from shiphero_service.serializers.serializer_webhook import (
    CreateWebhookRequestSerializer,
    CreateWebhookResponseSerializer,
    DeleteWebhookRequestSerializer,
    DeleteWebhookResponseSerializer,
    DisableWebhookRequestSerializer,
    DisableWebhookResponseSerializer,
    EnableWebhookRequestSerializer,
    EnableWebhookResponseSerializer,
    ListWebhooksCallLogsRequestSerializer,
    ListWebhooksCallLogsResponseSerializer,
    ListWebhooksRequestSerializer,
    ListWebhooksResponseSerializer,
    UpdateWebhookUrlRequestSerializer,
    UpdateWebhookUrlResponseSerializer,
)
from shiphero_service.serializers.serializer_wholesale import (
    AutoAllocateWholesaleOrderForPickingRequestSerializer,
    AutoAllocateWholesaleOrderForPickingResponseSerializer,
    CreateWholesaleOrderRequestSerializer,
    CreateWholesaleOrderResponseSerializer,
    EditWholesaleOrderOutboundScheduleRequestSerializer,
    EditWholesaleOrderOutboundScheduleResponseSerializer,
    FulfillWholesaleOrderRequestSerializer,
    FulfillWholesaleOrderResponseSerializer,
    GenerateWholesaleOrderBolDocumentRequestSerializer,
    GenerateWholesaleOrderBolDocumentResponseSerializer,
    GenerateWholesaleOrderLabelsRequestSerializer,
    GenerateWholesaleOrderLabelsResponseSerializer,
    GetWholesaleOrderRequestSerializer,
    GetWholesaleOrderResponseSerializer,
    ImportWholesaleOrderPackingLayoutRequestSerializer,
    ImportWholesaleOrderPackingLayoutResponseSerializer,
    ListWholesaleOrdersRequestSerializer,
    ListWholesaleOrdersResponseSerializer,
    ListWholesaleStagingLocationCandidatesRequestSerializer,
    ListWholesaleStagingLocationCandidatesResponseSerializer,
    MarkWholesaleOrderAsPackedRequestSerializer,
    MarkWholesaleOrderAsPackedResponseSerializer,
    PrintWholesaleOrderLabelsRequestSerializer,
    PrintWholesaleOrderLabelsResponseSerializer,
    PrintWholesaleOrderManualPickingSheetRequestSerializer,
    PrintWholesaleOrderManualPickingSheetResponseSerializer,
    PrintWholesaleOrderPackingListRequestSerializer,
    PrintWholesaleOrderPackingListResponseSerializer,
    PrintWholesaleOrderPackingSlipRequestSerializer,
    PrintWholesaleOrderPackingSlipResponseSerializer,
    SetWholesaleOrderReadyToPickRequestSerializer,
    SetWholesaleOrderReadyToPickResponseSerializer,
    TransferWholesaleOrderPicksToStagingRequestSerializer,
    TransferWholesaleOrderPicksToStagingResponseSerializer,
    UpdateWholesaleOrderPickingFlowRequestSerializer,
    UpdateWholesaleOrderPickingFlowResponseSerializer,
    UpdateWholesaleOrderRequestSerializer,
    UpdateWholesaleOrderResponseSerializer,
    UpdateWholesaleOrderStagingLocationRequestSerializer,
    UpdateWholesaleOrderStagingLocationResponseSerializer,
)
from shiphero_service.serializers.serializer_work_order import (
    AddWorkOrderFeesRequestSerializer,
    AddWorkOrderFeesResponseSerializer,
    AutoAssignWorkOrderPickLocationsRequestSerializer,
    AutoAssignWorkOrderPickLocationsResponseSerializer,
    CompleteWorkOrderRequestSerializer,
    CompleteWorkOrderResponseSerializer,
    CreateWorkOrderRequestSerializer,
    CreateWorkOrderResponseSerializer,
    GetWorkOrderRequestSerializer,
    GetWorkOrderResponseSerializer,
    ListWorkOrdersRequestSerializer,
    ListWorkOrdersResponseSerializer,
    RemoveWorkOrderFeesRequestSerializer,
    RemoveWorkOrderFeesResponseSerializer,
    UpdateWorkOrderFeesRequestSerializer,
    UpdateWorkOrderFeesResponseSerializer,
)


class ShipHeroRpcService(GenericService):
    @grpc_action(
        request=GetOrderRequestSerializer,
        response=GetOrderResponseSerializer,
        request_name="GetOrderRequest",
        response_name="GetOrderResponse",
    )
    @forward_rpc_errors(GetOrderResponseSerializer, operation='order', mutation=False)
    async def GetOrder(self, request, context):
        """按 ShipHero Public API ID 查询单个订单。"""
        # 仅转发通过 RPC 入参校验的数据。
        serializer = GetOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        # GraphQL 单查要求非空 String!。
        if not params.get("id"):
            raise ValidationError({"id": "订单 ID 不能为空"})
        result = await OrderProcess().get_order(
            **params
        )
        # 上游 JSON 已映射为响应字段，直接序列化为 Protobuf。
        return await GetOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListOrdersRequestSerializer,
        response=ListOrdersResponseSerializer,
        request_name="ListOrdersRequest",
        response_name="ListOrdersResponse",
    )
    @forward_rpc_errors(ListOrdersResponseSerializer, operation='orders', mutation=False)
    async def ListOrders(self, request, context):
        """按筛选条件查询首批订单。"""
        serializer = ListOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await OrderProcess().list_orders(
            **serializer.validated_data
        )
        return await ListOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetAccountRequestSerializer,
        response=GetAccountResponseSerializer,
        request_name="GetAccountRequest",
        response_name="GetAccountResponse",
    )
    @forward_rpc_errors(GetAccountResponseSerializer, operation='account', mutation=False)
    async def GetAccount(self, request, context):
        """查询当前账户、客户和仓库信息。"""
        serializer = GetAccountRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await AccountProcess().get_account(
            **serializer.validated_data
        )
        return await GetAccountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListAdHocChargesRequestSerializer,
        response=ListAdHocChargesResponseSerializer,
        request_name="ListAdHocChargesRequest",
        response_name="ListAdHocChargesResponse",
    )
    @forward_rpc_errors(ListAdHocChargesResponseSerializer, operation='ad_hoc_charges', mutation=False)
    async def ListAdHocCharges(self, request, context):
        """按编号、客户、账单或日期查询一页临时费用。"""
        serializer = ListAdHocChargesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().list_ad_hoc_charges(
            **serializer.validated_data
        )
        return await ListAdHocChargesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetBillRequestSerializer,
        response=GetBillResponseSerializer,
        request_name="GetBillRequest",
        response_name="GetBillResponse",
    )
    @forward_rpc_errors(GetBillResponseSerializer, operation='bill', mutation=False)
    async def GetBill(self, request, context):
        """按账单编号查询账单、分类汇总和导出记录。"""
        serializer = GetBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("id"):
            raise ValidationError({"id": "账单编号不能为空"})
        result = await BillingProcess().get_bill(
            **serializer.validated_data
        )
        return await GetBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetBillChargeRequestSerializer,
        response=GetBillChargeResponseSerializer,
        request_name="GetBillChargeRequest",
        response_name="GetBillChargeResponse",
    )
    @forward_rpc_errors(GetBillChargeResponseSerializer, operation='bill_charge', mutation=False)
    async def GetBillCharge(self, request, context):
        """按费用编号查询单条账单费用。"""
        serializer = GetBillChargeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("id"):
            raise ValidationError({"id": "费用编号不能为空"})
        result = await BillingProcess().get_bill_charge(
            **serializer.validated_data
        )
        return await GetBillChargeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListBillChargesRequestSerializer,
        response=ListBillChargesResponseSerializer,
        request_name="ListBillChargesRequest",
        response_name="ListBillChargesResponse",
    )
    @forward_rpc_errors(ListBillChargesResponseSerializer, operation='bill_charges', mutation=False)
    async def ListBillCharges(self, request, context):
        """按账单编号查询一页费用。"""
        serializer = ListBillChargesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("bill_id"):
            raise ValidationError({"bill_id": "账单编号不能为空"})
        result = await BillingProcess().list_bill_charges(
            **serializer.validated_data
        )
        return await ListBillChargesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetBillingProfileRequestSerializer,
        response=GetBillingProfileResponseSerializer,
        request_name="GetBillingProfileRequest",
        response_name="GetBillingProfileResponse",
    )
    @forward_rpc_errors(GetBillingProfileResponseSerializer, operation='billing_profile', mutation=False)
    async def GetBillingProfile(self, request, context):
        """按公开编号查询费率卡和当前费率首页。"""
        serializer = GetBillingProfileRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("id"):
            raise ValidationError({"id": "费率卡编号不能为空"})
        result = await BillingProcess().get_billing_profile(**params)
        return await GetBillingProfileResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListBillingProfilesRequestSerializer,
        response=ListBillingProfilesResponseSerializer,
        request_name="ListBillingProfilesRequest",
        response_name="ListBillingProfilesResponse",
    )
    @forward_rpc_errors(ListBillingProfilesResponseSerializer, operation='billing_profiles', mutation=False)
    async def ListBillingProfiles(self, request, context):
        """按客户、名称和归档状态查询费率卡首页。"""
        serializer = ListBillingProfilesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await BillingProcess().list_billing_profiles(**params)
        return await ListBillingProfilesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListBillsRequestSerializer,
        response=ListBillsResponseSerializer,
        request_name="ListBillsRequest",
        response_name="ListBillsResponse",
    )
    @forward_rpc_errors(ListBillsResponseSerializer, operation='bills', mutation=False)
    async def ListBills(self, request, context):
        """按日期、客户、状态及过期标志查询账单首页。"""
        serializer = ListBillsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await BillingProcess().list_bills(**params)
        return await ListBillsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListExpirationLotsRequestSerializer,
        response=ListExpirationLotsResponseSerializer,
        request_name="ListExpirationLotsRequest",
        response_name="ListExpirationLotsResponse",
    )
    @forward_rpc_errors(ListExpirationLotsResponseSerializer, operation='expiration_lots', mutation=False)
    async def ListExpirationLots(self, request, context):
        """按SKU或采购单公开编号查询有效期批次首页。"""
        serializer = ListExpirationLotsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_expiration_lots(**params)
        return await ListExpirationLotsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetInboundShipmentRequestSerializer,
        response=GetInboundShipmentResponseSerializer,
        request_name="GetInboundShipmentRequest",
        response_name="GetInboundShipmentResponse",
    )
    @forward_rpc_errors(GetInboundShipmentResponseSerializer, operation='inbound_shipment', mutation=False)
    async def GetInboundShipment(self, request, context):
        """按公开编号查询入库货件及关联采购单。"""
        serializer = GetInboundShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("id"):
            raise ValidationError({"id": "公开编号不能为空"})
        result = await InboundProcess().get_inbound_shipment(**params)
        return await GetInboundShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInboundShipmentImagesRequestSerializer,
        response=ListInboundShipmentImagesResponseSerializer,
        request_name="ListInboundShipmentImagesRequest",
        response_name="ListInboundShipmentImagesResponse",
    )
    @forward_rpc_errors(ListInboundShipmentImagesResponseSerializer, operation='inbound_shipment_images', mutation=False)
    async def ListInboundShipmentImages(self, request, context):
        """按入库货件编号查询图片列表。"""
        serializer = ListInboundShipmentImagesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("inbound_shipment_id"):
            raise ValidationError({"inbound_shipment_id": "入库货件编号不能为空"})
        result = await InboundProcess().list_inbound_shipment_images(**params)
        return await ListInboundShipmentImagesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetInboundShipmentLocationSummaryRequestSerializer,
        response=GetInboundShipmentLocationSummaryResponseSerializer,
        request_name="GetInboundShipmentLocationSummaryRequest",
        response_name="GetInboundShipmentLocationSummaryResponse",
    )
    @forward_rpc_errors(GetInboundShipmentLocationSummaryResponseSerializer, operation='inbound_shipment_location_summary', mutation=False)
    async def GetInboundShipmentLocationSummary(self, request, context):
        """按货件和归属筛选查询库位汇总。"""
        serializer = GetInboundShipmentLocationSummaryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("inbound_shipment_id"):
            raise ValidationError({"inbound_shipment_id": "入库货件编号不能为空"})
        result = await InboundProcess().get_inbound_shipment_location_summary(**params)
        return await GetInboundShipmentLocationSummaryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetInboundShipmentSummaryRequestSerializer,
        response=GetInboundShipmentSummaryResponseSerializer,
        request_name="GetInboundShipmentSummaryRequest",
        response_name="GetInboundShipmentSummaryResponse",
    )
    @forward_rpc_errors(GetInboundShipmentSummaryResponseSerializer, operation='inbound_shipment_summary', mutation=False)
    async def GetInboundShipmentSummary(self, request, context):
        """按货件、容器及收货条件查询入库汇总。"""
        serializer = GetInboundShipmentSummaryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("inbound_shipment_id"):
            raise ValidationError({"inbound_shipment_id": "入库货件编号不能为空"})
        result = await InboundProcess().get_inbound_shipment_summary(**params)
        return await GetInboundShipmentSummaryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInboundShipmentsRequestSerializer,
        response=ListInboundShipmentsResponseSerializer,
        request_name="ListInboundShipmentsRequest",
        response_name="ListInboundShipmentsResponse",
    )
    @forward_rpc_errors(ListInboundShipmentsResponseSerializer, operation='inbound_shipments', mutation=False)
    async def ListInboundShipments(self, request, context):
        """按客户、仓库、状态和时间区间查询入库货件首页。"""
        serializer = ListInboundShipmentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InboundProcess().list_inbound_shipments(**params)
        return await ListInboundShipmentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInventoryChangesRequestSerializer,
        response=ListInventoryChangesResponseSerializer,
        request_name="ListInventoryChangesRequest",
        response_name="ListInventoryChangesResponse",
    )
    @forward_rpc_errors(ListInventoryChangesResponseSerializer, operation='inventory_changes', mutation=False)
    async def ListInventoryChanges(self, request, context):
        """按商品、仓库、库位和时间范围查询库存变更首页。"""
        serializer = ListInventoryChangesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_inventory_changes(**params)
        return await ListInventoryChangesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetInventorySnapshotRequestSerializer,
        response=GetInventorySnapshotResponseSerializer,
        request_name="GetInventorySnapshotRequest",
        response_name="GetInventorySnapshotResponse",
    )
    @forward_rpc_errors(GetInventorySnapshotResponseSerializer, operation='inventory_snapshot', mutation=False)
    async def GetInventorySnapshot(self, request, context):
        """按快照编号查询库存快照。"""
        serializer = GetInventorySnapshotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("snapshot_id"):
            raise ValidationError({"snapshot_id": "快照编号不能为空"})
        result = await InventoryProcess().get_inventory_snapshot(**params)
        return await GetInventorySnapshotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInventorySnapshotsRequestSerializer,
        response=ListInventorySnapshotsResponseSerializer,
        request_name="ListInventorySnapshotsRequest",
        response_name="ListInventorySnapshotsResponse",
    )
    @forward_rpc_errors(ListInventorySnapshotsResponseSerializer, operation='inventory_snapshots', mutation=False)
    async def ListInventorySnapshots(self, request, context):
        """按仓库、客户和状态查询库存快照首页。"""
        serializer = ListInventorySnapshotsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_inventory_snapshots(**params)
        return await ListInventorySnapshotsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListItemLocationsRequestSerializer,
        response=ListItemLocationsResponseSerializer,
        request_name="ListItemLocationsRequest",
        response_name="ListItemLocationsResponse",
    )
    @forward_rpc_errors(ListItemLocationsResponseSerializer, operation='item_locations', mutation=False)
    async def ListItemLocations(self, request, context):
        """根据商品和库位筛选库存关联记录首页。"""
        serializer = ListItemLocationsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_item_locations(**params)
        return await ListItemLocationsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetLocationRequestSerializer,
        response=GetLocationResponseSerializer,
        request_name="GetLocationRequest",
        response_name="GetLocationResponse",
    )
    @forward_rpc_errors(GetLocationResponseSerializer, operation='location', mutation=False)
    async def GetLocation(self, request, context):
        """按公开编号或名称查询库位。"""
        serializer = GetLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().get_location(**params)
        return await GetLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListLocationsRequestSerializer,
        response=ListLocationsResponseSerializer,
        request_name="ListLocationsRequest",
        response_name="ListLocationsResponse",
    )
    @forward_rpc_errors(ListLocationsResponseSerializer, operation='locations', mutation=False)
    async def ListLocations(self, request, context):
        """按库位编号、仓库、商品、名称、类型及可用状态查询库位首页。"""
        serializer = ListLocationsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_locations(**params)
        return await ListLocationsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetMeRequestSerializer,
        response=GetMeResponseSerializer,
        request_name="GetMeRequest",
        response_name="GetMeResponse",
    )
    @forward_rpc_errors(GetMeResponseSerializer, operation='me', mutation=False)
    async def GetMe(self, request, context):
        """查询当前认证用户及其账户和权限范围。"""
        serializer = GetMeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await AccountProcess().get_me(**params)
        return await GetMeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListMergeableOrdersRequestSerializer,
        response=ListMergeableOrdersResponseSerializer,
        request_name="ListMergeableOrdersRequest",
        response_name="ListMergeableOrdersResponse",
    )
    @forward_rpc_errors(ListMergeableOrdersResponseSerializer, operation='mergeable_orders', mutation=False)
    async def ListMergeableOrders(self, request, context):
        """查询可合并订单首页及其候选订单。"""
        serializer = ListMergeableOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().list_mergeable_orders(**params)
        return await ListMergeableOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListOrderHistoryRequestSerializer,
        response=ListOrderHistoryResponseSerializer,
        request_name="ListOrderHistoryRequest",
        response_name="ListOrderHistoryResponse",
    )
    @forward_rpc_errors(ListOrderHistoryResponseSerializer, operation='order_history', mutation=False)
    async def ListOrderHistory(self, request, context):
        """按订单、用户和日期查询订单历史首页。"""
        serializer = ListOrderHistoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().list_order_history(**params)
        return await ListOrderHistoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetProductRequestSerializer,
        response=GetProductResponseSerializer,
        request_name="GetProductRequest",
        response_name="GetProductResponse",
    )
    @forward_rpc_errors(GetProductResponseSerializer, operation='product', mutation=False)
    async def GetProduct(self, request, context):
        """按商品编号、商品编码或条码查询商品。"""
        serializer = GetProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().get_product(**params)
        return await GetProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListProductProfilesRequestSerializer,
        response=ListProductProfilesResponseSerializer,
        request_name="ListProductProfilesRequest",
        response_name="ListProductProfilesResponse",
    )
    @forward_rpc_errors(ListProductProfilesResponseSerializer, operation='product_profiles', mutation=False)
    async def ListProductProfiles(self, request, context):
        """查询商品计费分类首页。"""
        serializer = ListProductProfilesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().list_product_profiles(**params)
        return await ListProductProfilesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListProductStoresRequestSerializer,
        response=ListProductStoresResponseSerializer,
        request_name="ListProductStoresRequest",
        response_name="ListProductStoresResponse",
    )
    @forward_rpc_errors(ListProductStoresResponseSerializer, operation='product_stores', mutation=False)
    async def ListProductStores(self, request, context):
        """按商品编码查询已关联店铺首页。"""
        serializer = ListProductStoresRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("sku"):
            raise ValidationError({"sku": "商品编码不能为空"})
        result = await ProductProcess().list_product_stores(**params)
        return await ListProductStoresResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListProductsRequestSerializer,
        response=ListProductsResponseSerializer,
        request_name="ListProductsRequest",
        response_name="ListProductsResponse",
    )
    @forward_rpc_errors(ListProductsResponseSerializer, operation='products', mutation=False)
    async def ListProducts(self, request, context):
        """按商品、时间、客户和标签查询商品首页。"""
        serializer = ListProductsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().list_products(**params)
        return await ListProductsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetPurchaseOrderRequestSerializer,
        response=GetPurchaseOrderResponseSerializer,
        request_name="GetPurchaseOrderRequest",
        response_name="GetPurchaseOrderResponse",
    )
    @forward_rpc_errors(GetPurchaseOrderResponseSerializer, operation='purchase_order', mutation=False)
    async def GetPurchaseOrder(self, request, context):
        """按公开编号或采购单号查询采购详情。"""
        serializer = GetPurchaseOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().get_purchase_order(**params)
        return await GetPurchaseOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListPurchaseOrdersRequestSerializer,
        response=ListPurchaseOrdersResponseSerializer,
        request_name="ListPurchaseOrdersRequest",
        response_name="ListPurchaseOrdersResponse",
    )
    @forward_rpc_errors(ListPurchaseOrdersResponseSerializer, operation='purchase_orders', mutation=False)
    async def ListPurchaseOrders(self, request, context):
        """按采购单号、商品、仓库及时间范围查询采购单首页。"""
        serializer = ListPurchaseOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().list_purchase_orders(**params)
        return await ListPurchaseOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetReturnRequestSerializer,
        response=GetReturnResponseSerializer,
        request_name="GetReturnRequest",
        response_name="GetReturnResponse",
    )
    @forward_rpc_errors(GetReturnResponseSerializer, operation='return', mutation=False)
    async def GetReturn(self, request, context):
        """按退货编号查询退货详情。"""
        serializer = GetReturnRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("id"):
            raise ValidationError({"id": "公开编号不能为空"})
        result = await ReturnProcess().get_return(**params)
        return await GetReturnResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetReturnExchangeRequestSerializer,
        response=GetReturnExchangeResponseSerializer,
        request_name="GetReturnExchangeRequest",
        response_name="GetReturnExchangeResponse",
    )
    @forward_rpc_errors(GetReturnExchangeResponseSerializer, operation='return_exchange', mutation=False)
    async def GetReturnExchange(self, request, context):
        """按换货编号查询换货订单及原退货单。"""
        serializer = GetReturnExchangeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("id"):
            raise ValidationError({"id": "公开编号不能为空"})
        result = await ReturnProcess().get_return_exchange(**params)
        return await GetReturnExchangeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListReturnsRequestSerializer,
        response=ListReturnsResponseSerializer,
        request_name="ListReturnsRequest",
        response_name="ListReturnsResponse",
    )
    @forward_rpc_errors(ListReturnsResponseSerializer, operation='returns', mutation=False)
    async def ListReturns(self, request, context):
        """按订单、仓库、客户、运单号和时间范围查询退货首页。"""
        serializer = ListReturnsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().list_returns(**params)
        return await ListReturnsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetShipmentRequestSerializer,
        response=GetShipmentResponseSerializer,
        request_name="GetShipmentRequest",
        response_name="GetShipmentResponse",
    )
    @forward_rpc_errors(GetShipmentResponseSerializer, operation='shipment', mutation=False)
    async def GetShipment(self, request, context):
        """按货件公开编号查询发货详情。"""
        serializer = GetShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ShipmentProcess().get_shipment(**params)
        return await GetShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListShipmentsRequestSerializer,
        response=ListShipmentsResponseSerializer,
        request_name="ListShipmentsRequest",
        response_name="ListShipmentsResponse",
    )
    @forward_rpc_errors(ListShipmentsResponseSerializer, operation='shipments', mutation=False)
    async def ListShipments(self, request, context):
        """根据订单、时间、运单和作废状态查询发货首页。"""
        serializer = ListShipmentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ShipmentProcess().list_shipments(**params)
        return await ListShipmentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetShippingPlanRequestSerializer,
        response=GetShippingPlanResponseSerializer,
        request_name="GetShippingPlanRequest",
        response_name="GetShippingPlanResponse",
    )
    @forward_rpc_errors(GetShippingPlanResponseSerializer, operation='shipping_plan', mutation=False)
    async def GetShippingPlan(self, request, context):
        """按编号查询运输计划及明细、包裹、托盘和运单。"""
        serializer = GetShippingPlanRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ShippingProcess().get_shipping_plan(**params)
        return await GetShippingPlanResponseSerializer(instance=result).amessage

    @grpc_action(request=[], response=GetUserQuotaResponseSerializer, response_name="GetUserQuotaResponse")
    @forward_rpc_errors(GetUserQuotaResponseSerializer, operation='user_quota', mutation=False)
    async def GetUserQuota(self, request, context):
        """查询当前用户额度，无请求参数。"""
        result = await AccountProcess().get_user_quota()
        return await GetUserQuotaResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListVendorsRequestSerializer,
        response=ListVendorsResponseSerializer,
        request_name="ListVendorsRequest",
        response_name="ListVendorsResponse",
    )
    @forward_rpc_errors(ListVendorsResponseSerializer, operation='vendors', mutation=False)
    async def ListVendors(self, request, context):
        """查询供应商首页及地址。"""
        serializer = ListVendorsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_vendors(**params)
        return await ListVendorsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWarehouseProductsRequestSerializer,
        response=ListWarehouseProductsResponseSerializer,
        request_name="ListWarehouseProductsRequest",
        response_name="ListWarehouseProductsResponse",
    )
    @forward_rpc_errors(ListWarehouseProductsResponseSerializer, operation='warehouse_products', mutation=False)
    async def ListWarehouseProducts(self, request, context):
        """按仓库、商品、客户及变更时间查询仓库商品首页。"""
        serializer = ListWarehouseProductsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().list_warehouse_products(**params)
        return await ListWarehouseProductsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWebhooksRequestSerializer,
        response=ListWebhooksResponseSerializer,
        request_name="ListWebhooksRequest",
        response_name="ListWebhooksResponse",
    )
    @forward_rpc_errors(ListWebhooksResponseSerializer, operation='webhooks', mutation=False)
    async def ListWebhooks(self, request, context):
        """按客户查询回调订阅首页。"""
        serializer = ListWebhooksRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().list_webhooks(**params)
        return await ListWebhooksResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWebhooksCallLogsRequestSerializer,
        response=ListWebhooksCallLogsResponseSerializer,
        request_name="ListWebhooksCallLogsRequest",
        response_name="ListWebhooksCallLogsResponse",
    )
    @forward_rpc_errors(ListWebhooksCallLogsResponseSerializer, operation='webhooks_call_logs', mutation=False)
    async def ListWebhooksCallLogs(self, request, context):
        """按订阅和UTC时间范围查询回调日志。"""
        serializer = ListWebhooksCallLogsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if not params.get("webhook_id"):
            raise ValidationError({"webhook_id": "订阅编号不能为空"})
        result = await WebhookProcess().list_webhooks_call_logs(**params)
        return await ListWebhooksCallLogsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetWholesaleOrderRequestSerializer,
        response=GetWholesaleOrderResponseSerializer,
        request_name="GetWholesaleOrderRequest",
        response_name="GetWholesaleOrderResponse",
    )
    @forward_rpc_errors(GetWholesaleOrderResponseSerializer, operation='wholesale_order', mutation=False)
    async def GetWholesaleOrder(self, request, context):
        """按批发单编号或订单编号查询批发单。"""
        serializer = GetWholesaleOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().get_wholesale_order(**params)
        return await GetWholesaleOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWholesaleOrdersRequestSerializer,
        response=ListWholesaleOrdersResponseSerializer,
        request_name="ListWholesaleOrdersRequest",
        response_name="ListWholesaleOrdersResponse",
    )
    @forward_rpc_errors(ListWholesaleOrdersResponseSerializer, operation='wholesale_orders', mutation=False)
    async def ListWholesaleOrders(self, request, context):
        """按客户、外部订单号和时间范围查询批发单首页。"""
        serializer = ListWholesaleOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().list_wholesale_orders(**params)
        return await ListWholesaleOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetWorkOrderRequestSerializer,
        response=GetWorkOrderResponseSerializer,
        request_name="GetWorkOrderRequest",
        response_name="GetWorkOrderResponse",
    )
    @forward_rpc_errors(GetWorkOrderResponseSerializer, operation='work_order', mutation=False)
    async def GetWorkOrder(self, request, context):
        """根据整数编号查询工单及其组装信息和费用。"""
        serializer = GetWorkOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        if params.get("id") is None:
            raise ValidationError({"id": "工单整数编号不能为空"})
        result = await WorkOrderProcess().get_work_order(**params)
        return await GetWorkOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWorkOrdersRequestSerializer,
        response=ListWorkOrdersResponseSerializer,
        request_name="ListWorkOrdersRequest",
        response_name="ListWorkOrdersResponse",
    )
    @forward_rpc_errors(ListWorkOrdersResponseSerializer, operation='work_orders', mutation=False)
    async def ListWorkOrders(self, request, context):
        """根据工单编号、状态、类型、客户和时间范围查询工单首页。"""
        serializer = ListWorkOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().list_work_orders(**params)
        return await ListWorkOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateInboundShipmentRequestSerializer,
        response=CreateInboundShipmentResponseSerializer,
        request_name="CreateInboundShipmentRequest",
        response_name="CreateInboundShipmentResponse",
    )
    @forward_rpc_errors(CreateInboundShipmentResponseSerializer, operation='inbound_shipment_create', mutation=True)
    async def CreateInboundShipment(self, request, context):
        """创建入库货件并返回关联采购单。"""
        serializer = CreateInboundShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InboundProcess().create_inbound_shipment(**params)
        return await CreateInboundShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteInboundShipmentRequestSerializer,
        response=DeleteInboundShipmentResponseSerializer,
        request_name="DeleteInboundShipmentRequest",
        response_name="DeleteInboundShipmentResponse",
    )
    @forward_rpc_errors(DeleteInboundShipmentResponseSerializer, operation='inbound_shipment_delete', mutation=True)
    async def DeleteInboundShipment(self, request, context):
        """删除待到达或已到达的入库货件。"""
        serializer = DeleteInboundShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InboundProcess().delete_inbound_shipment(**params)
        return await DeleteInboundShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateInboundShipmentRequestSerializer,
        response=UpdateInboundShipmentResponseSerializer,
        request_name="UpdateInboundShipmentRequest",
        response_name="UpdateInboundShipmentResponse",
    )
    @forward_rpc_errors(UpdateInboundShipmentResponseSerializer, operation='inbound_shipment_update', mutation=True)
    async def UpdateInboundShipment(self, request, context):
        """更新入库货件的仓库、采购单和运输信息。"""
        serializer = UpdateInboundShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InboundProcess().update_inbound_shipment(**params)
        return await UpdateInboundShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AbortInventorySnapshotRequestSerializer,
        response=AbortInventorySnapshotResponseSerializer,
        request_name="AbortInventorySnapshotRequest",
        response_name="AbortInventorySnapshotResponse",
    )
    @forward_rpc_errors(AbortInventorySnapshotResponseSerializer, operation='inventory_abort_snapshot', mutation=True)
    async def AbortInventorySnapshot(self, request, context):
        """取消生成中的库存快照。"""
        serializer = AbortInventorySnapshotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().abort_inventory_snapshot(**params)
        return await AbortInventorySnapshotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GenerateInventorySnapshotRequestSerializer,
        response=GenerateInventorySnapshotResponseSerializer,
        request_name="GenerateInventorySnapshotRequest",
        response_name="GenerateInventorySnapshotResponse",
    )
    @forward_rpc_errors(GenerateInventorySnapshotResponseSerializer, operation='inventory_generate_snapshot', mutation=True)
    async def GenerateInventorySnapshot(self, request, context):
        """提交库存快照生成任务。"""
        serializer = GenerateInventorySnapshotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().generate_inventory_snapshot(**params)
        return await GenerateInventorySnapshotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateLotRequestSerializer,
        response=CreateLotResponseSerializer,
        request_name="CreateLotRequest",
        response_name="CreateLotResponse",
    )
    @forward_rpc_errors(CreateLotResponseSerializer, operation='lot_create', mutation=True)
    async def CreateLot(self, request, context):
        """按商品编码创建批次。"""
        serializer = CreateLotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().create_lot(**params)
        return await CreateLotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteLotRequestSerializer,
        response=DeleteLotResponseSerializer,
        request_name="DeleteLotRequest",
        response_name="DeleteLotResponse",
    )
    @forward_rpc_errors(DeleteLotResponseSerializer, operation='lot_delete', mutation=True)
    async def DeleteLot(self, request, context):
        """按公开编号删除批次。"""
        serializer = DeleteLotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().delete_lot(**params)
        return await DeleteLotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateLotRequestSerializer,
        response=UpdateLotResponseSerializer,
        request_name="UpdateLotRequest",
        response_name="UpdateLotResponse",
    )
    @forward_rpc_errors(UpdateLotResponseSerializer, operation='lot_update', mutation=True)
    async def UpdateLot(self, request, context):
        """按公开编号更新批次。"""
        serializer = UpdateLotRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().update_lot(**params)
        return await UpdateLotResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateLotsRequestSerializer,
        response=UpdateLotsResponseSerializer,
        request_name="UpdateLotsRequest",
        response_name="UpdateLotsResponse",
    )
    @forward_rpc_errors(UpdateLotsResponseSerializer, operation='lots_update', mutation=True)
    async def UpdateLots(self, request, context):
        """批量更新批次启用状态。"""
        serializer = UpdateLotsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().update_lots(**params)
        return await UpdateLotsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddOrderAttachmentRequestSerializer,
        response=AddOrderAttachmentResponseSerializer,
        request_name="AddOrderAttachmentRequest",
        response_name="AddOrderAttachmentResponse",
    )
    @forward_rpc_errors(AddOrderAttachmentResponseSerializer, operation='order_add_attachment', mutation=True)
    async def AddOrderAttachment(self, request, context):
        """为订单增加附件。"""
        serializer = AddOrderAttachmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().add_order_attachment(**params)
        return await AddOrderAttachmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddOrderHistoryEntryRequestSerializer,
        response=AddOrderHistoryEntryResponseSerializer,
        request_name="AddOrderHistoryEntryRequest",
        response_name="AddOrderHistoryEntryResponse",
    )
    @forward_rpc_errors(AddOrderHistoryEntryResponseSerializer, operation='order_add_history_entry', mutation=True)
    async def AddOrderHistoryEntry(self, request, context):
        """追加订单历史备注。"""
        serializer = AddOrderHistoryEntryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().add_order_history_entry(**params)
        return await AddOrderHistoryEntryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddOrderLineItemsRequestSerializer,
        response=AddOrderLineItemsResponseSerializer,
        request_name="AddOrderLineItemsRequest",
        response_name="AddOrderLineItemsResponse",
    )
    @forward_rpc_errors(AddOrderLineItemsResponseSerializer, operation='order_add_line_items', mutation=True)
    async def AddOrderLineItems(self, request, context):
        """向订单追加商品明细。"""
        serializer = AddOrderLineItemsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().add_order_line_items(**params)
        return await AddOrderLineItemsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddOrderTagsRequestSerializer,
        response=AddOrderTagsResponseSerializer,
        request_name="AddOrderTagsRequest",
        response_name="AddOrderTagsResponse",
    )
    @forward_rpc_errors(AddOrderTagsResponseSerializer, operation='order_add_tags', mutation=True)
    async def AddOrderTags(self, request, context):
        """追加订单标签并保留原标签。"""
        serializer = AddOrderTagsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().add_order_tags(**params)
        return await AddOrderTagsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=BulkAddOrderTagsRequestSerializer,
        response=BulkAddOrderTagsResponseSerializer,
        request_name="BulkAddOrderTagsRequest",
        response_name="BulkAddOrderTagsResponse",
    )
    @forward_rpc_errors(BulkAddOrderTagsResponseSerializer, operation='order_bulk_add_tags', mutation=True)
    async def BulkAddOrderTags(self, request, context):
        """批量为最多50个订单追加标签。"""
        serializer = BulkAddOrderTagsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().bulk_add_order_tags(**params)
        return await BulkAddOrderTagsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=BulkRemoveOrderTagsRequestSerializer,
        response=BulkRemoveOrderTagsResponseSerializer,
        request_name="BulkRemoveOrderTagsRequest",
        response_name="BulkRemoveOrderTagsResponse",
    )
    @forward_rpc_errors(BulkRemoveOrderTagsResponseSerializer, operation='order_bulk_remove_tags', mutation=True)
    async def BulkRemoveOrderTags(self, request, context):
        """批量移除最多50个订单的指定标签。"""
        serializer = BulkRemoveOrderTagsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().bulk_remove_order_tags(**params)
        return await BulkRemoveOrderTagsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CancelOrderRequestSerializer,
        response=CancelOrderResponseSerializer,
        request_name="CancelOrderRequest",
        response_name="CancelOrderResponse",
    )
    @forward_rpc_errors(CancelOrderResponseSerializer, operation='order_cancel', mutation=True)
    async def CancelOrder(self, request, context):
        """按订单编号取消订单。"""
        serializer = CancelOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().cancel_order(**params)
        return await CancelOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ChangeOrderWarehouseRequestSerializer,
        response=ChangeOrderWarehouseResponseSerializer,
        request_name="ChangeOrderWarehouseRequest",
        response_name="ChangeOrderWarehouseResponse",
    )
    @forward_rpc_errors(ChangeOrderWarehouseResponseSerializer, operation='order_change_warehouse', mutation=True)
    async def ChangeOrderWarehouse(self, request, context):
        """更换订单全部明细的仓库并清除待发货记录。"""
        serializer = ChangeOrderWarehouseRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().change_order_warehouse(**params)
        return await ChangeOrderWarehouseResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClearOrderTagsRequestSerializer,
        response=ClearOrderTagsResponseSerializer,
        request_name="ClearOrderTagsRequest",
        response_name="ClearOrderTagsResponse",
    )
    @forward_rpc_errors(ClearOrderTagsResponseSerializer, operation='order_clear_tags', mutation=True)
    async def ClearOrderTags(self, request, context):
        """清空指定订单的全部标签。"""
        serializer = ClearOrderTagsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().clear_order_tags(**params)
        return await ClearOrderTagsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateOrderRequestSerializer,
        response=CreateOrderResponseSerializer,
        request_name="CreateOrderRequest",
        response_name="CreateOrderResponse",
    )
    @forward_rpc_errors(CreateOrderResponseSerializer, operation='order_create', mutation=True)
    async def CreateOrder(self, request, context):
        """创建订单及商品明细。"""
        serializer = CreateOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().create_order(**params)
        return await CreateOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateOrderFulfillmentStatusRequestSerializer,
        response=CreateOrderFulfillmentStatusResponseSerializer,
        request_name="CreateOrderFulfillmentStatusRequest",
        response_name="CreateOrderFulfillmentStatusResponse",
    )
    @forward_rpc_errors(CreateOrderFulfillmentStatusResponseSerializer, operation='order_fulfillment_status_create', mutation=True)
    async def CreateOrderFulfillmentStatus(self, request, context):
        """创建自定义履约状态。"""
        serializer = CreateOrderFulfillmentStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().create_order_fulfillment_status(**params)
        return await CreateOrderFulfillmentStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=MergeOrdersRequestSerializer,
        response=MergeOrdersResponseSerializer,
        request_name="MergeOrdersRequest",
        response_name="MergeOrdersResponse",
    )
    @forward_rpc_errors(MergeOrdersResponseSerializer, operation='order_merge', mutation=True)
    async def MergeOrders(self, request, context):
        """将一个或多个子订单合并到主订单。"""
        serializer = MergeOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().merge_orders(**params)
        return await MergeOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveOrderLineItemsRequestSerializer,
        response=RemoveOrderLineItemsResponseSerializer,
        request_name="RemoveOrderLineItemsRequest",
        response_name="RemoveOrderLineItemsResponse",
    )
    @forward_rpc_errors(RemoveOrderLineItemsResponseSerializer, operation='order_remove_line_items', mutation=True)
    async def RemoveOrderLineItems(self, request, context):
        """按明细编号移除订单商品。"""
        serializer = RemoveOrderLineItemsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().remove_order_line_items(**params)
        return await RemoveOrderLineItemsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SetOrderLineItemSkuRequestSerializer,
        response=SetOrderLineItemSkuResponseSerializer,
        request_name="SetOrderLineItemSkuRequest",
        response_name="SetOrderLineItemSkuResponse",
    )
    @forward_rpc_errors(SetOrderLineItemSkuResponseSerializer, operation='order_set_line_item_sku', mutation=True)
    async def SetOrderLineItemSku(self, request, context):
        """替换订单明细的商品编码。"""
        serializer = SetOrderLineItemSkuRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().set_order_line_item_sku(**params)
        return await SetOrderLineItemSkuResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UnmergeOrdersRequestSerializer,
        response=UnmergeOrdersResponseSerializer,
        request_name="UnmergeOrdersRequest",
        response_name="UnmergeOrdersResponse",
    )
    @forward_rpc_errors(UnmergeOrdersResponseSerializer, operation='order_unmerge', mutation=True)
    async def UnmergeOrders(self, request, context):
        """解除订单合并关系。"""
        serializer = UnmergeOrdersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().unmerge_orders(**params)
        return await UnmergeOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateOrderRequestSerializer,
        response=UpdateOrderResponseSerializer,
        request_name="UpdateOrderRequest",
        response_name="UpdateOrderResponse",
    )
    @forward_rpc_errors(UpdateOrderResponseSerializer, operation='order_update', mutation=True)
    async def UpdateOrder(self, request, context):
        """更新订单信息及地址。"""
        serializer = UpdateOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().update_order(**params)
        return await UpdateOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateOrderFulfillmentStatusRequestSerializer,
        response=UpdateOrderFulfillmentStatusResponseSerializer,
        request_name="UpdateOrderFulfillmentStatusRequest",
        response_name="UpdateOrderFulfillmentStatusResponse",
    )
    @forward_rpc_errors(UpdateOrderFulfillmentStatusResponseSerializer, operation='order_update_fulfillment_status', mutation=True)
    async def UpdateOrderFulfillmentStatus(self, request, context):
        """更新订单履约状态。"""
        serializer = UpdateOrderFulfillmentStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().update_order_fulfillment_status(**params)
        return await UpdateOrderFulfillmentStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateOrderHoldsRequestSerializer,
        response=UpdateOrderHoldsResponseSerializer,
        request_name="UpdateOrderHoldsRequest",
        response_name="UpdateOrderHoldsResponse",
    )
    @forward_rpc_errors(UpdateOrderHoldsResponseSerializer, operation='order_update_holds', mutation=True)
    async def UpdateOrderHolds(self, request, context):
        """设置或解除订单暂停标志。"""
        serializer = UpdateOrderHoldsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().update_order_holds(**params)
        return await UpdateOrderHoldsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateOrderLineItemsRequestSerializer,
        response=UpdateOrderLineItemsResponseSerializer,
        request_name="UpdateOrderLineItemsRequest",
        response_name="UpdateOrderLineItemsResponse",
    )
    @forward_rpc_errors(UpdateOrderLineItemsResponseSerializer, operation='order_update_line_items', mutation=True)
    async def UpdateOrderLineItems(self, request, context):
        """按明细编号更新订单中的商品。"""
        serializer = UpdateOrderLineItemsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().update_order_line_items(**params)
        return await UpdateOrderLineItemsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateOrderTagsRequestSerializer,
        response=UpdateOrderTagsResponseSerializer,
        request_name="UpdateOrderTagsRequest",
        response_name="UpdateOrderTagsResponse",
    )
    @forward_rpc_errors(UpdateOrderTagsResponseSerializer, operation='order_update_tags', mutation=True)
    async def UpdateOrderTags(self, request, context):
        """替换订单全部标签。"""
        serializer = UpdateOrderTagsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await OrderProcess().update_order_tags(**params)
        return await UpdateOrderTagsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddProductToWarehouseRequestSerializer,
        response=AddProductToWarehouseResponseSerializer,
        request_name="AddProductToWarehouseRequest",
        response_name="AddProductToWarehouseResponse",
    )
    @forward_rpc_errors(AddProductToWarehouseResponseSerializer, operation='product_add_to_warehouse', mutation=True)
    async def AddProductToWarehouse(self, request, context):
        """为已有商品关联仓库。"""
        serializer = AddProductToWarehouseRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().add_product_to_warehouse(**params)
        return await AddProductToWarehouseResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateProductRequestSerializer,
        response=CreateProductResponseSerializer,
        request_name="CreateProductRequest",
        response_name="CreateProductResponse",
    )
    @forward_rpc_errors(CreateProductResponseSerializer, operation='product_create', mutation=True)
    async def CreateProduct(self, request, context):
        """创建商品并关联仓库。"""
        serializer = CreateProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().create_product(**params)
        return await CreateProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteProductRequestSerializer,
        response=DeleteProductResponseSerializer,
        request_name="DeleteProductRequest",
        response_name="DeleteProductResponse",
    )
    @forward_rpc_errors(DeleteProductResponseSerializer, operation='product_delete', mutation=True)
    async def DeleteProduct(self, request, context):
        """删除商品并从所有仓库移除。"""
        serializer = DeleteProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().delete_product(**params)
        return await DeleteProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteProductImageRequestSerializer,
        response=DeleteProductImageResponseSerializer,
        request_name="DeleteProductImageRequest",
        response_name="DeleteProductImageResponse",
    )
    @forward_rpc_errors(DeleteProductImageResponseSerializer, operation='product_delete_image', mutation=True)
    async def DeleteProductImage(self, request, context):
        """按商品编码和图片路径删除单张图片。"""
        serializer = DeleteProductImageRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().delete_product_image(**params)
        return await DeleteProductImageResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateProductRequestSerializer,
        response=UpdateProductResponseSerializer,
        request_name="UpdateProductRequest",
        response_name="UpdateProductResponse",
    )
    @forward_rpc_errors(UpdateProductResponseSerializer, operation='product_update', mutation=True)
    async def UpdateProduct(self, request, context):
        """按商品编码更新商品资料。"""
        serializer = UpdateProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().update_product(**params)
        return await UpdateProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddPurchaseOrderAttachmentRequestSerializer,
        response=AddPurchaseOrderAttachmentResponseSerializer,
        request_name="AddPurchaseOrderAttachmentRequest",
        response_name="AddPurchaseOrderAttachmentResponse",
    )
    @forward_rpc_errors(AddPurchaseOrderAttachmentResponseSerializer, operation='purchase_order_add_attachment', mutation=True)
    async def AddPurchaseOrderAttachment(self, request, context):
        """上传采购单附件。"""
        serializer = AddPurchaseOrderAttachmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().add_purchase_order_attachment(**params)
        return await AddPurchaseOrderAttachmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CancelPurchaseOrderRequestSerializer,
        response=CancelPurchaseOrderResponseSerializer,
        request_name="CancelPurchaseOrderRequest",
        response_name="CancelPurchaseOrderResponse",
    )
    @forward_rpc_errors(CancelPurchaseOrderResponseSerializer, operation='purchase_order_cancel', mutation=True)
    async def CancelPurchaseOrder(self, request, context):
        """取消采购单。"""
        serializer = CancelPurchaseOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().cancel_purchase_order(**params)
        return await CancelPurchaseOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClosePurchaseOrderRequestSerializer,
        response=ClosePurchaseOrderResponseSerializer,
        request_name="ClosePurchaseOrderRequest",
        response_name="ClosePurchaseOrderResponse",
    )
    @forward_rpc_errors(ClosePurchaseOrderResponseSerializer, operation='purchase_order_close', mutation=True)
    async def ClosePurchaseOrder(self, request, context):
        """关闭采购单。"""
        serializer = ClosePurchaseOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().close_purchase_order(**params)
        return await ClosePurchaseOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreatePurchaseOrderRequestSerializer,
        response=CreatePurchaseOrderResponseSerializer,
        request_name="CreatePurchaseOrderRequest",
        response_name="CreatePurchaseOrderResponse",
    )
    @forward_rpc_errors(CreatePurchaseOrderResponseSerializer, operation='purchase_order_create', mutation=True)
    async def CreatePurchaseOrder(self, request, context):
        """创建采购单及采购明细。"""
        serializer = CreatePurchaseOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().create_purchase_order(**params)
        return await CreatePurchaseOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SetPurchaseOrderFulfillmentStatusRequestSerializer,
        response=SetPurchaseOrderFulfillmentStatusResponseSerializer,
        request_name="SetPurchaseOrderFulfillmentStatusRequest",
        response_name="SetPurchaseOrderFulfillmentStatusResponse",
    )
    @forward_rpc_errors(SetPurchaseOrderFulfillmentStatusResponseSerializer, operation='purchase_order_set_fulfillment_status', mutation=True)
    async def SetPurchaseOrderFulfillmentStatus(self, request, context):
        """设置采购单履约状态。"""
        serializer = SetPurchaseOrderFulfillmentStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().set_purchase_order_fulfillment_status(**params)
        return await SetPurchaseOrderFulfillmentStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdatePurchaseOrderRequestSerializer,
        response=UpdatePurchaseOrderResponseSerializer,
        request_name="UpdatePurchaseOrderRequest",
        response_name="UpdatePurchaseOrderResponse",
    )
    @forward_rpc_errors(UpdatePurchaseOrderResponseSerializer, operation='purchase_order_update', mutation=True)
    async def UpdatePurchaseOrder(self, request, context):
        """更新采购单和明细。"""
        serializer = UpdatePurchaseOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await PurchaseProcess().update_purchase_order(**params)
        return await UpdatePurchaseOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddReturnAttachmentRequestSerializer,
        response=AddReturnAttachmentResponseSerializer,
        request_name="AddReturnAttachmentRequest",
        response_name="AddReturnAttachmentResponse",
    )
    @forward_rpc_errors(AddReturnAttachmentResponseSerializer, operation='return_add_attachment', mutation=True)
    async def AddReturnAttachment(self, request, context):
        """为退货单或退货明细添加附件。"""
        serializer = AddReturnAttachmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().add_return_attachment(**params)
        return await AddReturnAttachmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateReturnRequestSerializer,
        response=CreateReturnResponseSerializer,
        request_name="CreateReturnRequest",
        response_name="CreateReturnResponse",
    )
    @forward_rpc_errors(CreateReturnResponseSerializer, operation='return_create', mutation=True)
    async def CreateReturn(self, request, context):
        """创建退货单及明细。"""
        serializer = CreateReturnRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().create_return(**params)
        return await CreateReturnResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateReturnExchangeRequestSerializer,
        response=CreateReturnExchangeResponseSerializer,
        request_name="CreateReturnExchangeRequest",
        response_name="CreateReturnExchangeResponse",
    )
    @forward_rpc_errors(CreateReturnExchangeResponseSerializer, operation='return_create_exchange', mutation=True)
    async def CreateReturnExchange(self, request, context):
        """为退货单创建换货订单。"""
        serializer = CreateReturnExchangeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().create_return_exchange(**params)
        return await CreateReturnExchangeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ReceiveReturnLineItemRequestSerializer,
        response=ReceiveReturnLineItemResponseSerializer,
        request_name="ReceiveReturnLineItemRequest",
        response_name="ReceiveReturnLineItemResponse",
    )
    @forward_rpc_errors(ReceiveReturnLineItemResponseSerializer, operation='return_receive_line_item', mutation=True)
    async def ReceiveReturnLineItem(self, request, context):
        """接收指定退货明细并按参数回补库存。"""
        serializer = ReceiveReturnLineItemRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().receive_return_line_item(**params)
        return await ReceiveReturnLineItemResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateReturnStatusRequestSerializer,
        response=UpdateReturnStatusResponseSerializer,
        request_name="UpdateReturnStatusRequest",
        response_name="UpdateReturnStatusResponse",
    )
    @forward_rpc_errors(UpdateReturnStatusResponseSerializer, operation='return_update_status', mutation=True)
    async def UpdateReturnStatus(self, request, context):
        """更新退货单状态。"""
        serializer = UpdateReturnStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ReturnProcess().update_return_status(**params)
        return await UpdateReturnStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateShipmentRequestSerializer,
        response=CreateShipmentResponseSerializer,
        request_name="CreateShipmentRequest",
        response_name="CreateShipmentResponse",
    )
    @forward_rpc_errors(CreateShipmentResponseSerializer, operation='shipment_create', mutation=True)
    async def CreateShipment(self, request, context):
        """创建货件及可选配送面单。"""
        serializer = CreateShipmentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ShipmentProcess().create_shipment(**params)
        return await CreateShipmentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateShipmentShippingLabelRequestSerializer,
        response=CreateShipmentShippingLabelResponseSerializer,
        request_name="CreateShipmentShippingLabelRequest",
        response_name="CreateShipmentShippingLabelResponse",
    )
    @forward_rpc_errors(CreateShipmentShippingLabelResponseSerializer, operation='shipment_create_shipping_label', mutation=True)
    async def CreateShipmentShippingLabel(self, request, context):
        """为指定货件创建配送面单。"""
        serializer = CreateShipmentShippingLabelRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ShipmentProcess().create_shipment_shipping_label(**params)
        return await CreateShipmentShippingLabelResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddVendorProductRequestSerializer,
        response=AddVendorProductResponseSerializer,
        request_name="AddVendorProductRequest",
        response_name="AddVendorProductResponse",
    )
    @forward_rpc_errors(AddVendorProductResponseSerializer, operation='vendor_add_product', mutation=True)
    async def AddVendorProduct(self, request, context):
        """为供应商关联商品。"""
        serializer = AddVendorProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().add_vendor_product(**params)
        return await AddVendorProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateVendorRequestSerializer,
        response=CreateVendorResponseSerializer,
        request_name="CreateVendorRequest",
        response_name="CreateVendorResponse",
    )
    @forward_rpc_errors(CreateVendorResponseSerializer, operation='vendor_create', mutation=True)
    async def CreateVendor(self, request, context):
        """创建供应商。"""
        serializer = CreateVendorRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().create_vendor(**params)
        return await CreateVendorResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteVendorRequestSerializer,
        response=DeleteVendorResponseSerializer,
        request_name="DeleteVendorRequest",
        response_name="DeleteVendorResponse",
    )
    @forward_rpc_errors(DeleteVendorResponseSerializer, operation='vendor_delete', mutation=True)
    async def DeleteVendor(self, request, context):
        """按编号删除供应商。"""
        serializer = DeleteVendorRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().delete_vendor(**params)
        return await DeleteVendorResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveVendorProductRequestSerializer,
        response=RemoveVendorProductResponseSerializer,
        request_name="RemoveVendorProductRequest",
        response_name="RemoveVendorProductResponse",
    )
    @forward_rpc_errors(RemoveVendorProductResponseSerializer, operation='vendor_remove_product', mutation=True)
    async def RemoveVendorProduct(self, request, context):
        """解除供应商和商品关联。"""
        serializer = RemoveVendorProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await InventoryProcess().remove_vendor_product(**params)
        return await RemoveVendorProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWarehouseProductRequestSerializer,
        response=UpdateWarehouseProductResponseSerializer,
        request_name="UpdateWarehouseProductRequest",
        response_name="UpdateWarehouseProductResponse",
    )
    @forward_rpc_errors(UpdateWarehouseProductResponseSerializer, operation='warehouse_product_update', mutation=True)
    async def UpdateWarehouseProduct(self, request, context):
        """更新单个仓库中的商品配置。"""
        serializer = UpdateWarehouseProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await ProductProcess().update_warehouse_product(**params)
        return await UpdateWarehouseProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateWebhookRequestSerializer,
        response=CreateWebhookResponseSerializer,
        request_name="CreateWebhookRequest",
        response_name="CreateWebhookResponse",
    )
    @forward_rpc_errors(CreateWebhookResponseSerializer, operation='webhook_create', mutation=True)
    async def CreateWebhook(self, request, context):
        """注册回调订阅。"""
        serializer = CreateWebhookRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().create_webhook(**params)
        return await CreateWebhookResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteWebhookRequestSerializer,
        response=DeleteWebhookResponseSerializer,
        request_name="DeleteWebhookRequest",
        response_name="DeleteWebhookResponse",
    )
    @forward_rpc_errors(DeleteWebhookResponseSerializer, operation='webhook_delete', mutation=True)
    async def DeleteWebhook(self, request, context):
        """按名称删除回调订阅。"""
        serializer = DeleteWebhookRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().delete_webhook(**params)
        return await DeleteWebhookResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DisableWebhookRequestSerializer,
        response=DisableWebhookResponseSerializer,
        request_name="DisableWebhookRequest",
        response_name="DisableWebhookResponse",
    )
    @forward_rpc_errors(DisableWebhookResponseSerializer, operation='webhook_disable', mutation=True)
    async def DisableWebhook(self, request, context):
        """按编号停用回调订阅。"""
        serializer = DisableWebhookRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().disable_webhook(**params)
        return await DisableWebhookResponseSerializer(instance=result).amessage

    @grpc_action(
        request=EnableWebhookRequestSerializer,
        response=EnableWebhookResponseSerializer,
        request_name="EnableWebhookRequest",
        response_name="EnableWebhookResponse",
    )
    @forward_rpc_errors(EnableWebhookResponseSerializer, operation='webhook_enable', mutation=True)
    async def EnableWebhook(self, request, context):
        """按编号启用回调订阅。"""
        serializer = EnableWebhookRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().enable_webhook(**params)
        return await EnableWebhookResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWebhookUrlRequestSerializer,
        response=UpdateWebhookUrlResponseSerializer,
        request_name="UpdateWebhookUrlRequest",
        response_name="UpdateWebhookUrlResponse",
    )
    @forward_rpc_errors(UpdateWebhookUrlResponseSerializer, operation='webhook_update_url', mutation=True)
    async def UpdateWebhookUrl(self, request, context):
        """更新订阅回调地址。"""
        serializer = UpdateWebhookUrlRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WebhookProcess().update_webhook_url(**params)
        return await UpdateWebhookUrlResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateWholesaleOrderRequestSerializer,
        response=CreateWholesaleOrderResponseSerializer,
        request_name="CreateWholesaleOrderRequest",
        response_name="CreateWholesaleOrderResponse",
    )
    @forward_rpc_errors(CreateWholesaleOrderResponseSerializer, operation='wholesale_order_create', mutation=True)
    async def CreateWholesaleOrder(self, request, context):
        """创建批发订单。"""
        serializer = CreateWholesaleOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().create_wholesale_order(**params)
        return await CreateWholesaleOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=EditWholesaleOrderOutboundScheduleRequestSerializer,
        response=EditWholesaleOrderOutboundScheduleResponseSerializer,
        request_name="EditWholesaleOrderOutboundScheduleRequest",
        response_name="EditWholesaleOrderOutboundScheduleResponse",
    )
    @forward_rpc_errors(EditWholesaleOrderOutboundScheduleResponseSerializer, operation='wholesale_order_edit_outbound_schedule', mutation=True)
    async def EditWholesaleOrderOutboundSchedule(self, request, context):
        """修改批发订单出库进度与提货日期。"""
        serializer = EditWholesaleOrderOutboundScheduleRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().edit_wholesale_order_outbound_schedule(**params)
        return await EditWholesaleOrderOutboundScheduleResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GenerateWholesaleOrderBolDocumentRequestSerializer,
        response=GenerateWholesaleOrderBolDocumentResponseSerializer,
        request_name="GenerateWholesaleOrderBolDocumentRequest",
        response_name="GenerateWholesaleOrderBolDocumentResponse",
    )
    @forward_rpc_errors(GenerateWholesaleOrderBolDocumentResponseSerializer, operation='wholesale_order_generate_bol_document', mutation=True)
    async def GenerateWholesaleOrderBolDocument(self, request, context):
        """生成批发订单提单并返回PDF地址。"""
        serializer = GenerateWholesaleOrderBolDocumentRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().generate_wholesale_order_bol_document(**params)
        return await GenerateWholesaleOrderBolDocumentResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GenerateWholesaleOrderLabelsRequestSerializer,
        response=GenerateWholesaleOrderLabelsResponseSerializer,
        request_name="GenerateWholesaleOrderLabelsRequest",
        response_name="GenerateWholesaleOrderLabelsResponse",
    )
    @forward_rpc_errors(GenerateWholesaleOrderLabelsResponseSerializer, operation='wholesale_order_generate_labels', mutation=True)
    async def GenerateWholesaleOrderLabels(self, request, context):
        """异步生成批发订单配送及箱标签。"""
        serializer = GenerateWholesaleOrderLabelsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().generate_wholesale_order_labels(**params)
        return await GenerateWholesaleOrderLabelsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=PrintWholesaleOrderPackingListRequestSerializer,
        response=PrintWholesaleOrderPackingListResponseSerializer,
        request_name="PrintWholesaleOrderPackingListRequest",
        response_name="PrintWholesaleOrderPackingListResponse",
    )
    @forward_rpc_errors(PrintWholesaleOrderPackingListResponseSerializer, operation='wholesale_order_print_packing_list', mutation=True)
    async def PrintWholesaleOrderPackingList(self, request, context):
        """生成批发订单装箱清单。"""
        serializer = PrintWholesaleOrderPackingListRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().print_wholesale_order_packing_list(**params)
        return await PrintWholesaleOrderPackingListResponseSerializer(instance=result).amessage

    @grpc_action(
        request=PrintWholesaleOrderPackingSlipRequestSerializer,
        response=PrintWholesaleOrderPackingSlipResponseSerializer,
        request_name="PrintWholesaleOrderPackingSlipRequest",
        response_name="PrintWholesaleOrderPackingSlipResponse",
    )
    @forward_rpc_errors(PrintWholesaleOrderPackingSlipResponseSerializer, operation='wholesale_order_print_packing_slip', mutation=True)
    async def PrintWholesaleOrderPackingSlip(self, request, context):
        """生成批发订单装箱单PDF。"""
        serializer = PrintWholesaleOrderPackingSlipRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().print_wholesale_order_packing_slip(**params)
        return await PrintWholesaleOrderPackingSlipResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWholesaleOrderRequestSerializer,
        response=UpdateWholesaleOrderResponseSerializer,
        request_name="UpdateWholesaleOrderRequest",
        response_name="UpdateWholesaleOrderResponse",
    )
    @forward_rpc_errors(UpdateWholesaleOrderResponseSerializer, operation='wholesale_order_update', mutation=True)
    async def UpdateWholesaleOrder(self, request, context):
        """更新批发订单和明细计量单位。"""
        serializer = UpdateWholesaleOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WholesaleProcess().update_wholesale_order(**params)
        return await UpdateWholesaleOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AutoAssignWorkOrderPickLocationsRequestSerializer,
        response=AutoAssignWorkOrderPickLocationsResponseSerializer,
        request_name="AutoAssignWorkOrderPickLocationsRequest",
        response_name="AutoAssignWorkOrderPickLocationsResponse",
    )
    @forward_rpc_errors(AutoAssignWorkOrderPickLocationsResponseSerializer, operation='work_order_auto_assign_pick_locations', mutation=True)
    async def AutoAssignWorkOrderPickLocations(self, request, context):
        """自动分配工单拣货库位。"""
        serializer = AutoAssignWorkOrderPickLocationsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().auto_assign_work_order_pick_locations(**params)
        return await AutoAssignWorkOrderPickLocationsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CompleteWorkOrderRequestSerializer,
        response=CompleteWorkOrderResponseSerializer,
        request_name="CompleteWorkOrderRequest",
        response_name="CompleteWorkOrderResponse",
    )
    @forward_rpc_errors(CompleteWorkOrderResponseSerializer, operation='work_order_complete', mutation=True)
    async def CompleteWorkOrder(self, request, context):
        """完成工单。"""
        serializer = CompleteWorkOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().complete_work_order(**params)
        return await CompleteWorkOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateWorkOrderRequestSerializer,
        response=CreateWorkOrderResponseSerializer,
        request_name="CreateWorkOrderRequest",
        response_name="CreateWorkOrderResponse",
    )
    @forward_rpc_errors(CreateWorkOrderResponseSerializer, operation='work_order_create', mutation=True)
    async def CreateWorkOrder(self, request, context):
        """创建工单。"""
        serializer = CreateWorkOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().create_work_order(**params)
        return await CreateWorkOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveWorkOrderFeesRequestSerializer,
        response=RemoveWorkOrderFeesResponseSerializer,
        request_name="RemoveWorkOrderFeesRequest",
        response_name="RemoveWorkOrderFeesResponse",
    )
    @forward_rpc_errors(RemoveWorkOrderFeesResponseSerializer, operation='work_order_remove_fees', mutation=True)
    async def RemoveWorkOrderFees(self, request, context):
        """移除工单费用。"""
        serializer = RemoveWorkOrderFeesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().remove_work_order_fees(**params)
        return await RemoveWorkOrderFeesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWorkOrderFeesRequestSerializer,
        response=UpdateWorkOrderFeesResponseSerializer,
        request_name="UpdateWorkOrderFeesRequest",
        response_name="UpdateWorkOrderFeesResponse",
    )
    @forward_rpc_errors(UpdateWorkOrderFeesResponseSerializer, operation='work_order_update_fees', mutation=True)
    async def UpdateWorkOrderFees(self, request, context):
        """更新工单费用。"""
        serializer = UpdateWorkOrderFeesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        result = await WorkOrderProcess().update_work_order_fees(**params)
        return await UpdateWorkOrderFeesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInventorySyncItemsStatusRequestSerializer,
        response=ListInventorySyncItemsStatusResponseSerializer,
        request_name="ListInventorySyncItemsStatusRequest",
        response_name="ListInventorySyncItemsStatusResponse",
    )
    @forward_rpc_errors(ListInventorySyncItemsStatusResponseSerializer, operation='inventory_sync_items_status', mutation=False)
    async def ListInventorySyncItemsStatus(self, request, context):
        """按同步任务公开编号查询明细状态当前页。"""
        serializer = ListInventorySyncItemsStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().list_inventory_sync_items_status(**serializer.validated_data)
        return await ListInventorySyncItemsStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetInventorySyncStatusRequestSerializer,
        response=GetInventorySyncStatusResponseSerializer,
        request_name="GetInventorySyncStatusRequest",
        response_name="GetInventorySyncStatusResponse",
    )
    @forward_rpc_errors(GetInventorySyncStatusResponseSerializer, operation='inventory_sync_status', mutation=False)
    async def GetInventorySyncStatus(self, request, context):
        """查询库存同步任务状态，任务编号按官方定义可省略。"""
        serializer = GetInventorySyncStatusRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().get_inventory_sync_status(**serializer.validated_data)
        return await GetInventorySyncStatusResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListInventorySyncStatusesRequestSerializer,
        response=ListInventorySyncStatusesResponseSerializer,
        request_name="ListInventorySyncStatusesRequest",
        response_name="ListInventorySyncStatusesResponse",
    )
    @forward_rpc_errors(ListInventorySyncStatusesResponseSerializer, operation='inventory_sync_statuses', mutation=False)
    async def ListInventorySyncStatuses(self, request, context):
        """按仓库、客户和状态查询同步任务当前页。"""
        serializer = ListInventorySyncStatusesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().list_inventory_sync_statuses(**serializer.validated_data)
        return await ListInventorySyncStatusesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetUserRequestSerializer,
        response=GetUserResponseSerializer,
        request_name="GetUserRequest",
        response_name="GetUserResponse",
    )
    @forward_rpc_errors(GetUserResponseSerializer, operation='user', mutation=False)
    async def GetUser(self, request, context):
        """按公开编号或邮箱查询用户并保留账户和仓库关联。"""
        serializer = GetUserRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await AccountProcess().get_user(**serializer.validated_data)
        return await GetUserResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListUsersRequestSerializer,
        response=ListUsersResponseSerializer,
        request_name="ListUsersRequest",
        response_name="ListUsersResponse",
    )
    @forward_rpc_errors(ListUsersResponseSerializer, operation='users', mutation=False)
    async def ListUsers(self, request, context):
        """查询用户当前页，保留 false 筛选与账户关联。"""
        serializer = ListUsersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await AccountProcess().list_users(**serializer.validated_data)
        return await ListUsersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListWholesaleStagingLocationCandidatesRequestSerializer,
        response=ListWholesaleStagingLocationCandidatesResponseSerializer,
        request_name="ListWholesaleStagingLocationCandidatesRequest",
        response_name="ListWholesaleStagingLocationCandidatesResponse",
    )
    @forward_rpc_errors(ListWholesaleStagingLocationCandidatesResponseSerializer, operation='wholesale_staging_location_candidates', mutation=False)
    async def ListWholesaleStagingLocationCandidates(self, request, context):
        """限定发货仓库查询候选暂存库位。"""
        serializer = ListWholesaleStagingLocationCandidatesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().list_wholesale_staging_location_candidates(**serializer.validated_data)
        return await ListWholesaleStagingLocationCandidatesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddAssemblyComponentsRequestSerializer,
        response=AddAssemblyComponentsResponseSerializer,
        request_name="AddAssemblyComponentsRequest",
        response_name="AddAssemblyComponentsResponse",
    )
    @forward_rpc_errors(AddAssemblyComponentsResponseSerializer, operation='assembly_add_components', mutation=True)
    async def AddAssemblyComponents(self, request, context):
        """为组装商品添加一个或多个组件。"""
        serializer = AddAssemblyComponentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().add_assembly_components(**serializer.validated_data)
        return await AddAssemblyComponentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClearAssemblyComponentsRequestSerializer,
        response=ClearAssemblyComponentsResponseSerializer,
        request_name="ClearAssemblyComponentsRequest",
        response_name="ClearAssemblyComponentsResponse",
    )
    @forward_rpc_errors(ClearAssemblyComponentsResponseSerializer, operation='assembly_clear_components', mutation=True)
    async def ClearAssemblyComponents(self, request, context):
        """清空组装商品组件。"""
        serializer = ClearAssemblyComponentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().clear_assembly_components(**serializer.validated_data)
        return await ClearAssemblyComponentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveAssemblyComponentsRequestSerializer,
        response=RemoveAssemblyComponentsResponseSerializer,
        request_name="RemoveAssemblyComponentsRequest",
        response_name="RemoveAssemblyComponentsResponse",
    )
    @forward_rpc_errors(RemoveAssemblyComponentsResponseSerializer, operation='assembly_remove_components', mutation=True)
    async def RemoveAssemblyComponents(self, request, context):
        """移除指定组装组件。"""
        serializer = RemoveAssemblyComponentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().remove_assembly_components(**serializer.validated_data)
        return await RemoveAssemblyComponentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateAssemblyComponentsRequestSerializer,
        response=UpdateAssemblyComponentsResponseSerializer,
        request_name="UpdateAssemblyComponentsRequest",
        response_name="UpdateAssemblyComponentsResponse",
    )
    @forward_rpc_errors(UpdateAssemblyComponentsResponseSerializer, operation='assembly_update_components', mutation=True)
    async def UpdateAssemblyComponents(self, request, context):
        """更新组装组件数量。"""
        serializer = UpdateAssemblyComponentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().update_assembly_components(**serializer.validated_data)
        return await UpdateAssemblyComponentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateItemsCycleCountRequestSerializer,
        response=CreateItemsCycleCountResponseSerializer,
        request_name="CreateItemsCycleCountRequest",
        response_name="CreateItemsCycleCountResponse",
    )
    @forward_rpc_errors(CreateItemsCycleCountResponseSerializer, operation='cycle_count_items_create', mutation=True)
    async def CreateItemsCycleCount(self, request, context):
        """按商品和筛选条件异步创建盘点任务。"""
        serializer = CreateItemsCycleCountRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await CycleCountProcess().create_items_cycle_count(**serializer.validated_data)
        return await CreateItemsCycleCountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateLocationsCycleCountRequestSerializer,
        response=CreateLocationsCycleCountResponseSerializer,
        request_name="CreateLocationsCycleCountRequest",
        response_name="CreateLocationsCycleCountResponse",
    )
    @forward_rpc_errors(CreateLocationsCycleCountResponseSerializer, operation='cycle_count_locations_create', mutation=True)
    async def CreateLocationsCycleCount(self, request, context):
        """按库位前缀和类型异步创建盘点任务。"""
        serializer = CreateLocationsCycleCountRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await CycleCountProcess().create_locations_cycle_count(**serializer.validated_data)
        return await CreateLocationsCycleCountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateRecountCycleCountRequestSerializer,
        response=CreateRecountCycleCountResponseSerializer,
        request_name="CreateRecountCycleCountRequest",
        response_name="CreateRecountCycleCountResponse",
    )
    @forward_rpc_errors(CreateRecountCycleCountResponseSerializer, operation='cycle_count_recount_create', mutation=True)
    async def CreateRecountCycleCount(self, request, context):
        """为之前盘点存在差异的商品异步创建复盘任务。"""
        serializer = CreateRecountCycleCountRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await CycleCountProcess().create_recount_cycle_count(**serializer.validated_data)
        return await CreateRecountCycleCountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddInventoryRequestSerializer,
        response=AddInventoryResponseSerializer,
        request_name="AddInventoryRequest",
        response_name="AddInventoryResponse",
    )
    @forward_rpc_errors(AddInventoryResponseSerializer, operation='inventory_add', mutation=True)
    async def AddInventory(self, request, context):
        """向库位或物流容器增加库存。"""
        serializer = AddInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().add_inventory(**serializer.validated_data)
        return await AddInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveInventoryRequestSerializer,
        response=RemoveInventoryResponseSerializer,
        request_name="RemoveInventoryRequest",
        response_name="RemoveInventoryResponse",
    )
    @forward_rpc_errors(RemoveInventoryResponseSerializer, operation='inventory_remove', mutation=True)
    async def RemoveInventory(self, request, context):
        """从库位或物流容器移除库存。"""
        serializer = RemoveInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().remove_inventory(**serializer.validated_data)
        return await RemoveInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ReplaceInventoryRequestSerializer,
        response=ReplaceInventoryResponseSerializer,
        request_name="ReplaceInventoryRequest",
        response_name="ReplaceInventoryResponse",
    )
    @forward_rpc_errors(ReplaceInventoryResponseSerializer, operation='inventory_replace', mutation=True)
    async def ReplaceInventory(self, request, context):
        """替换库位或物流容器的库存数量。"""
        serializer = ReplaceInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().replace_inventory(**serializer.validated_data)
        return await ReplaceInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SubtractInventoryRequestSerializer,
        response=SubtractInventoryResponseSerializer,
        request_name="SubtractInventoryRequest",
        response_name="SubtractInventoryResponse",
    )
    @forward_rpc_errors(SubtractInventoryResponseSerializer, operation='inventory_subtract', mutation=True)
    async def SubtractInventory(self, request, context):
        """扣减库位或物流容器库存。"""
        serializer = SubtractInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().subtract_inventory(**serializer.validated_data)
        return await SubtractInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SyncInventoryRequestSerializer,
        response=SyncInventoryResponseSerializer,
        request_name="SyncInventoryRequest",
        response_name="SyncInventoryResponse",
    )
    @forward_rpc_errors(SyncInventoryResponseSerializer, operation='inventory_sync', mutation=True)
    async def SyncInventory(self, request, context):
        """从文件地址启动后台库存同步。"""
        serializer = SyncInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().sync_inventory(**serializer.validated_data)
        return await SyncInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AbortInventorySyncRequestSerializer,
        response=AbortInventorySyncResponseSerializer,
        request_name="AbortInventorySyncRequest",
        response_name="AbortInventorySyncResponse",
    )
    @forward_rpc_errors(AbortInventorySyncResponseSerializer, operation='inventory_sync_abort', mutation=True)
    async def AbortInventorySync(self, request, context):
        """中止待处理或执行中的库存同步。"""
        serializer = AbortInventorySyncRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().abort_inventory_sync(**serializer.validated_data)
        return await AbortInventorySyncResponseSerializer(instance=result).amessage

    @grpc_action(
        request=TransferInventoryRequestSerializer,
        response=TransferInventoryResponseSerializer,
        request_name="TransferInventoryRequest",
        response_name="TransferInventoryResponse",
    )
    @forward_rpc_errors(TransferInventoryResponseSerializer, operation='inventory_transfer', mutation=True)
    async def TransferInventory(self, request, context):
        """在同一仓库的库位或物流容器间转移库存。"""
        serializer = TransferInventoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().transfer_inventory(**serializer.validated_data)
        return await TransferInventoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteItemLocationsRequestSerializer,
        response=DeleteItemLocationsResponseSerializer,
        request_name="DeleteItemLocationsRequest",
        response_name="DeleteItemLocationsResponse",
    )
    @forward_rpc_errors(DeleteItemLocationsResponseSerializer, operation='item_location_delete', mutation=True)
    async def DeleteItemLocations(self, request, context):
        """删除库存数量为零的商品库位关联。"""
        serializer = DeleteItemLocationsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().delete_item_locations(**serializer.validated_data)
        return await DeleteItemLocationsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=BuildKitRequestSerializer,
        response=BuildKitResponseSerializer,
        request_name="BuildKitRequest",
        response_name="BuildKitResponse",
    )
    @forward_rpc_errors(BuildKitResponseSerializer, operation='kit_build', mutation=True)
    async def BuildKit(self, request, context):
        """为已有商品添加组合商品组件。"""
        serializer = BuildKitRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().build_kit(**serializer.validated_data)
        return await BuildKitResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClearKitRequestSerializer,
        response=ClearKitResponseSerializer,
        request_name="ClearKitRequest",
        response_name="ClearKitResponse",
    )
    @forward_rpc_errors(ClearKitResponseSerializer, operation='kit_clear', mutation=True)
    async def ClearKit(self, request, context):
        """清空组合商品在所有仓库中的组件。"""
        serializer = ClearKitRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().clear_kit(**serializer.validated_data)
        return await ClearKitResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveKitComponentsRequestSerializer,
        response=RemoveKitComponentsResponseSerializer,
        request_name="RemoveKitComponentsRequest",
        response_name="RemoveKitComponentsResponse",
    )
    @forward_rpc_errors(RemoveKitComponentsResponseSerializer, operation='kit_remove_components', mutation=True)
    async def RemoveKitComponents(self, request, context):
        """移除组合商品的指定组件。"""
        serializer = RemoveKitComponentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ProductProcess().remove_kit_components(**serializer.validated_data)
        return await RemoveKitComponentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateLocationRequestSerializer,
        response=CreateLocationResponseSerializer,
        request_name="CreateLocationRequest",
        response_name="CreateLocationResponse",
    )
    @forward_rpc_errors(CreateLocationResponseSerializer, operation='location_create', mutation=True)
    async def CreateLocation(self, request, context):
        """创建仓库库位。"""
        serializer = CreateLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().create_location(**serializer.validated_data)
        return await CreateLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteLocationRequestSerializer,
        response=DeleteLocationResponseSerializer,
        request_name="DeleteLocationRequest",
        response_name="DeleteLocationResponse",
    )
    @forward_rpc_errors(DeleteLocationResponseSerializer, operation='location_delete', mutation=True)
    async def DeleteLocation(self, request, context):
        """删除未存放商品的库位。"""
        serializer = DeleteLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().delete_location(**serializer.validated_data)
        return await DeleteLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateLocationRequestSerializer,
        response=UpdateLocationResponseSerializer,
        request_name="UpdateLocationRequest",
        response_name="UpdateLocationResponse",
    )
    @forward_rpc_errors(UpdateLocationResponseSerializer, operation='location_update', mutation=True)
    async def UpdateLocation(self, request, context):
        """更新库位属性与尺寸。"""
        serializer = UpdateLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().update_location(**serializer.validated_data)
        return await UpdateLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AssignLotToLocationRequestSerializer,
        response=AssignLotToLocationResponseSerializer,
        request_name="AssignLotToLocationRequest",
        response_name="AssignLotToLocationResponse",
    )
    @forward_rpc_errors(AssignLotToLocationResponseSerializer, operation='lot_assign_to_location', mutation=True)
    async def AssignLotToLocation(self, request, context):
        """将批次分配给库位。"""
        serializer = AssignLotToLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().assign_lot_to_location(**serializer.validated_data)
        return await AssignLotToLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateUserRequestSerializer,
        response=UpdateUserResponseSerializer,
        request_name="UpdateUserRequest",
        response_name="UpdateUserResponse",
    )
    @forward_rpc_errors(UpdateUserResponseSerializer, operation='user_update', mutation=True)
    async def UpdateUser(self, request, context):
        """更新用户资料薪资与拣货默认配置。"""
        serializer = UpdateUserRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await AccountProcess().update_user(**serializer.validated_data)
        return await UpdateUserResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateWarehouseRequestSerializer,
        response=CreateWarehouseResponseSerializer,
        request_name="CreateWarehouseRequest",
        response_name="CreateWarehouseResponse",
    )
    @forward_rpc_errors(CreateWarehouseResponseSerializer, operation='warehouse_create', mutation=True)
    async def CreateWarehouse(self, request, context):
        """创建实体仓库并配置发票面单地址。"""
        serializer = CreateWarehouseRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WarehouseProcess().create_warehouse(**serializer.validated_data)
        return await CreateWarehouseResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteWarehouseProductRequestSerializer,
        response=DeleteWarehouseProductResponseSerializer,
        request_name="DeleteWarehouseProductRequest",
        response_name="DeleteWarehouseProductResponse",
    )
    @forward_rpc_errors(DeleteWarehouseProductResponseSerializer, operation='warehouse_product_delete', mutation=True)
    async def DeleteWarehouseProduct(self, request, context):
        """移除单个仓库的商品关联。"""
        serializer = DeleteWarehouseProductRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WarehouseProcess().delete_warehouse_product(**serializer.validated_data)
        return await DeleteWarehouseProductResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateWarehouseProfileRequestSerializer,
        response=CreateWarehouseProfileResponseSerializer,
        request_name="CreateWarehouseProfileRequest",
        response_name="CreateWarehouseProfileResponse",
    )
    @forward_rpc_errors(CreateWarehouseProfileResponseSerializer, operation='warehouse_profile_create', mutation=True)
    async def CreateWarehouseProfile(self, request, context):
        """为实体仓库创建非默认配置档案。"""
        serializer = CreateWarehouseProfileRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WarehouseProcess().create_warehouse_profile(**serializer.validated_data)
        return await CreateWarehouseProfileResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AutoAllocateWholesaleOrderForPickingRequestSerializer,
        response=AutoAllocateWholesaleOrderForPickingResponseSerializer,
        request_name="AutoAllocateWholesaleOrderForPickingRequest",
        response_name="AutoAllocateWholesaleOrderForPickingResponse",
    )
    @forward_rpc_errors(AutoAllocateWholesaleOrderForPickingResponseSerializer, operation='wholesale_order_auto_allocate_for_picking', mutation=True)
    async def AutoAllocateWholesaleOrderForPicking(self, request, context):
        """按库位批次及库存排序自动分配批发订单拣货库存。"""
        serializer = AutoAllocateWholesaleOrderForPickingRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().auto_allocate_wholesale_order_for_picking(**serializer.validated_data)
        return await AutoAllocateWholesaleOrderForPickingResponseSerializer(instance=result).amessage

    @grpc_action(
        request=FulfillWholesaleOrderRequestSerializer,
        response=FulfillWholesaleOrderResponseSerializer,
        request_name="FulfillWholesaleOrderRequest",
        response_name="FulfillWholesaleOrderResponse",
    )
    @forward_rpc_errors(FulfillWholesaleOrderResponseSerializer, operation='wholesale_order_fulfill', mutation=True)
    async def FulfillWholesaleOrder(self, request, context):
        """履约批发订单的待处理发货单。"""
        serializer = FulfillWholesaleOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().fulfill_wholesale_order(**serializer.validated_data)
        return await FulfillWholesaleOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ImportWholesaleOrderPackingLayoutRequestSerializer,
        response=ImportWholesaleOrderPackingLayoutResponseSerializer,
        request_name="ImportWholesaleOrderPackingLayoutRequest",
        response_name="ImportWholesaleOrderPackingLayoutResponse",
    )
    @forward_rpc_errors(ImportWholesaleOrderPackingLayoutResponseSerializer, operation='wholesale_order_import_packing_layout', mutation=True)
    async def ImportWholesaleOrderPackingLayout(self, request, context):
        """导入批发订单托盘包裹和装箱明细结构。"""
        serializer = ImportWholesaleOrderPackingLayoutRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().import_wholesale_order_packing_layout(**serializer.validated_data)
        return await ImportWholesaleOrderPackingLayoutResponseSerializer(instance=result).amessage

    @grpc_action(
        request=MarkWholesaleOrderAsPackedRequestSerializer,
        response=MarkWholesaleOrderAsPackedResponseSerializer,
        request_name="MarkWholesaleOrderAsPackedRequest",
        response_name="MarkWholesaleOrderAsPackedResponse",
    )
    @forward_rpc_errors(MarkWholesaleOrderAsPackedResponseSerializer, operation='wholesale_order_mark_as_packed', mutation=True)
    async def MarkWholesaleOrderAsPacked(self, request, context):
        """标记批发订单已装箱。"""
        serializer = MarkWholesaleOrderAsPackedRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().mark_wholesale_order_as_packed(**serializer.validated_data)
        return await MarkWholesaleOrderAsPackedResponseSerializer(instance=result).amessage

    @grpc_action(
        request=PrintWholesaleOrderLabelsRequestSerializer,
        response=PrintWholesaleOrderLabelsResponseSerializer,
        request_name="PrintWholesaleOrderLabelsRequest",
        response_name="PrintWholesaleOrderLabelsResponse",
    )
    @forward_rpc_errors(PrintWholesaleOrderLabelsResponseSerializer, operation='wholesale_order_print_labels', mutation=True)
    async def PrintWholesaleOrderLabels(self, request, context):
        """获取批发订单标签文件地址。"""
        serializer = PrintWholesaleOrderLabelsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().print_wholesale_order_labels(**serializer.validated_data)
        return await PrintWholesaleOrderLabelsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=PrintWholesaleOrderManualPickingSheetRequestSerializer,
        response=PrintWholesaleOrderManualPickingSheetResponseSerializer,
        request_name="PrintWholesaleOrderManualPickingSheetRequest",
        response_name="PrintWholesaleOrderManualPickingSheetResponse",
    )
    @forward_rpc_errors(PrintWholesaleOrderManualPickingSheetResponseSerializer, operation='wholesale_order_print_manual_picking_sheet', mutation=True)
    async def PrintWholesaleOrderManualPickingSheet(self, request, context):
        """生成批发订单手工拣货单。"""
        serializer = PrintWholesaleOrderManualPickingSheetRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().print_wholesale_order_manual_picking_sheet(**serializer.validated_data)
        return await PrintWholesaleOrderManualPickingSheetResponseSerializer(instance=result).amessage

    @grpc_action(
        request=TransferWholesaleOrderPicksToStagingRequestSerializer,
        response=TransferWholesaleOrderPicksToStagingResponseSerializer,
        request_name="TransferWholesaleOrderPicksToStagingRequest",
        response_name="TransferWholesaleOrderPicksToStagingResponse",
    )
    @forward_rpc_errors(TransferWholesaleOrderPicksToStagingResponseSerializer, operation='wholesale_order_transfer_picks_to_staging', mutation=True)
    async def TransferWholesaleOrderPicksToStaging(self, request, context):
        """将批发订单已拣商品移入暂存区。"""
        serializer = TransferWholesaleOrderPicksToStagingRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().transfer_wholesale_order_picks_to_staging(**serializer.validated_data)
        return await TransferWholesaleOrderPicksToStagingResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWholesaleOrderPickingFlowRequestSerializer,
        response=UpdateWholesaleOrderPickingFlowResponseSerializer,
        request_name="UpdateWholesaleOrderPickingFlowRequest",
        response_name="UpdateWholesaleOrderPickingFlowResponse",
    )
    @forward_rpc_errors(UpdateWholesaleOrderPickingFlowResponseSerializer, operation='wholesale_order_update_picking_flow', mutation=True)
    async def UpdateWholesaleOrderPickingFlow(self, request, context):
        """更新批发订单拣货流程。"""
        serializer = UpdateWholesaleOrderPickingFlowRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().update_wholesale_order_picking_flow(**serializer.validated_data)
        return await UpdateWholesaleOrderPickingFlowResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateWholesaleOrderStagingLocationRequestSerializer,
        response=UpdateWholesaleOrderStagingLocationResponseSerializer,
        request_name="UpdateWholesaleOrderStagingLocationRequest",
        response_name="UpdateWholesaleOrderStagingLocationResponse",
    )
    @forward_rpc_errors(UpdateWholesaleOrderStagingLocationResponseSerializer, operation='wholesale_order_update_staging_location', mutation=True)
    async def UpdateWholesaleOrderStagingLocation(self, request, context):
        """设置批发订单暂存库位。"""
        serializer = UpdateWholesaleOrderStagingLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().update_wholesale_order_staging_location(**serializer.validated_data)
        return await UpdateWholesaleOrderStagingLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SetWholesaleOrderReadyToPickRequestSerializer,
        response=SetWholesaleOrderReadyToPickResponseSerializer,
        request_name="SetWholesaleOrderReadyToPickRequest",
        response_name="SetWholesaleOrderReadyToPickResponse",
    )
    @forward_rpc_errors(SetWholesaleOrderReadyToPickResponseSerializer, operation='wholesale_set_as_ready_to_pick', mutation=True)
    async def SetWholesaleOrderReadyToPick(self, request, context):
        """设置批发订单待拣货状态。"""
        serializer = SetWholesaleOrderReadyToPickRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WholesaleProcess().set_wholesale_order_ready_to_pick(**serializer.validated_data)
        return await SetWholesaleOrderReadyToPickResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddWorkOrderFeesRequestSerializer,
        response=AddWorkOrderFeesResponseSerializer,
        request_name="AddWorkOrderFeesRequest",
        response_name="AddWorkOrderFeesResponse",
    )
    @forward_rpc_errors(AddWorkOrderFeesResponseSerializer, operation='work_order_add_fees', mutation=True)
    async def AddWorkOrderFees(self, request, context):
        """添加工单费用。"""
        serializer = AddWorkOrderFeesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await WorkOrderProcess().add_work_order_fees(**serializer.validated_data)
        return await AddWorkOrderFeesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetCarrierBoxRequestSerializer,
        response=GetCarrierBoxResponseSerializer,
        request_name="GetCarrierBoxRequest",
        response_name="GetCarrierBoxResponse",
    )
    @forward_rpc_errors(GetCarrierBoxResponseSerializer, operation='carrier_box', mutation=False)
    async def GetCarrierBox(self, request, context):
        """查询指定承运商包装箱。"""
        serializer = GetCarrierBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().get_carrier_box(**serializer.validated_data)
        return await GetCarrierBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListCarrierBoxesRequestSerializer,
        response=ListCarrierBoxesResponseSerializer,
        request_name="ListCarrierBoxesRequest",
        response_name="ListCarrierBoxesResponse",
    )
    @forward_rpc_errors(ListCarrierBoxesResponseSerializer, operation='carrier_boxes', mutation=False)
    async def ListCarrierBoxes(self, request, context):
        """查询承运商包装箱列表。"""
        serializer = ListCarrierBoxesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().list_carrier_boxes(**serializer.validated_data)
        return await ListCarrierBoxesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetCustomBoxRequestSerializer,
        response=GetCustomBoxResponseSerializer,
        request_name="GetCustomBoxRequest",
        response_name="GetCustomBoxResponse",
    )
    @forward_rpc_errors(GetCustomBoxResponseSerializer, operation='custom_box', mutation=False)
    async def GetCustomBox(self, request, context):
        """查询指定自定义包装箱。"""
        serializer = GetCustomBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().get_custom_box(**serializer.validated_data)
        return await GetCustomBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListCustomBoxesRequestSerializer,
        response=ListCustomBoxesResponseSerializer,
        request_name="ListCustomBoxesRequest",
        response_name="ListCustomBoxesResponse",
    )
    @forward_rpc_errors(ListCustomBoxesResponseSerializer, operation='custom_boxes', mutation=False)
    async def ListCustomBoxes(self, request, context):
        """查询自定义包装箱列表。"""
        serializer = ListCustomBoxesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().list_custom_boxes(**serializer.validated_data)
        return await ListCustomBoxesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetCycleCountRequestSerializer,
        response=GetCycleCountResponseSerializer,
        request_name="GetCycleCountRequest",
        response_name="GetCycleCountResponse",
    )
    @forward_rpc_errors(GetCycleCountResponseSerializer, operation='cycle_count', mutation=False)
    async def GetCycleCount(self, request, context):
        """查询指定循环盘点任务。"""
        serializer = GetCycleCountRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await CycleCountProcess().get_cycle_count(**serializer.validated_data)
        return await GetCycleCountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListCycleCountsRequestSerializer,
        response=ListCycleCountsResponseSerializer,
        request_name="ListCycleCountsRequest",
        response_name="ListCycleCountsResponse",
    )
    @forward_rpc_errors(ListCycleCountsResponseSerializer, operation='cycle_counts', mutation=False)
    async def ListCycleCounts(self, request, context):
        """查询循环盘点任务列表。"""
        serializer = ListCycleCountsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await CycleCountProcess().list_cycle_counts(**serializer.validated_data)
        return await ListCycleCountsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListDataExportsRequestSerializer,
        response=ListDataExportsResponseSerializer,
        request_name="ListDataExportsRequest",
        response_name="ListDataExportsResponse",
    )
    @forward_rpc_errors(ListDataExportsResponseSerializer, operation='data_exports', mutation=False)
    async def ListDataExports(self, request, context):
        """查询数据导出任务及文件。"""
        serializer = ListDataExportsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await DataExportProcess().list_data_exports(**serializer.validated_data)
        return await ListDataExportsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetFulfillmentInvoiceRequestSerializer,
        response=GetFulfillmentInvoiceResponseSerializer,
        request_name="GetFulfillmentInvoiceRequest",
        response_name="GetFulfillmentInvoiceResponse",
    )
    @forward_rpc_errors(GetFulfillmentInvoiceResponseSerializer, operation='fulfillment_invoice', mutation=False)
    async def GetFulfillmentInvoice(self, request, context):
        """查询指定履约账单。"""
        serializer = GetFulfillmentInvoiceRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().get_fulfillment_invoice(**serializer.validated_data)
        return await GetFulfillmentInvoiceResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListFulfillmentInvoicesRequestSerializer,
        response=ListFulfillmentInvoicesResponseSerializer,
        request_name="ListFulfillmentInvoicesRequest",
        response_name="ListFulfillmentInvoicesResponse",
    )
    @forward_rpc_errors(ListFulfillmentInvoicesResponseSerializer, operation='fulfillment_invoices', mutation=False)
    async def ListFulfillmentInvoices(self, request, context):
        """查询履约账单列表。"""
        serializer = ListFulfillmentInvoicesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().list_fulfillment_invoices(**serializer.validated_data)
        return await ListFulfillmentInvoicesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListLaborJobsRequestSerializer,
        response=ListLaborJobsResponseSerializer,
        request_name="ListLaborJobsRequest",
        response_name="ListLaborJobsResponse",
    )
    @forward_rpc_errors(ListLaborJobsResponseSerializer, operation='labor_jobs', mutation=False)
    async def ListLaborJobs(self, request, context):
        """查询人工作业任务。"""
        serializer = ListLaborJobsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().list_labor_jobs(**serializer.validated_data)
        return await ListLaborJobsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListLaborUnitsRequestSerializer,
        response=ListLaborUnitsResponseSerializer,
        request_name="ListLaborUnitsRequest",
        response_name="ListLaborUnitsResponse",
    )
    @forward_rpc_errors(ListLaborUnitsResponseSerializer, operation='labor_units', mutation=False)
    async def ListLaborUnits(self, request, context):
        """查询人工服务计量单位。"""
        serializer = ListLaborUnitsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().list_labor_units(**serializer.validated_data)
        return await ListLaborUnitsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListLaborWorkersRequestSerializer,
        response=ListLaborWorkersResponseSerializer,
        request_name="ListLaborWorkersRequest",
        response_name="ListLaborWorkersResponse",
    )
    @forward_rpc_errors(ListLaborWorkersResponseSerializer, operation='labor_workers', mutation=False)
    async def ListLaborWorkers(self, request, context):
        """查询仓库作业人员。"""
        serializer = ListLaborWorkersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().list_labor_workers(**serializer.validated_data)
        return await ListLaborWorkersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetLakeheroDataExportRequestSerializer,
        response=GetLakeheroDataExportResponseSerializer,
        request_name="GetLakeheroDataExportRequest",
        response_name="GetLakeheroDataExportResponse",
    )
    @forward_rpc_errors(GetLakeheroDataExportResponseSerializer, operation='lakehero_data_export', mutation=False)
    async def GetLakeheroDataExport(self, request, context):
        """查询LakeHero 数据导出信息。"""
        serializer = GetLakeheroDataExportRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await DataExportProcess().get_lakehero_data_export(**serializer.validated_data)
        return await GetLakeheroDataExportResponseSerializer(instance=result).amessage


    @grpc_action(
        request=ListLicensePlateNumbersRequestSerializer,
        response=ListLicensePlateNumbersResponseSerializer,
        request_name="ListLicensePlateNumbersRequest",
        response_name="ListLicensePlateNumbersResponse",
    )
    @forward_rpc_errors(ListLicensePlateNumbersResponseSerializer, operation='license_plate_numbers', mutation=False)
    async def ListLicensePlateNumbers(self, request, context):
        """查询物流容器编号及关联信息。"""
        serializer = ListLicensePlateNumbersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LpnProcess().list_license_plate_numbers(**serializer.validated_data)
        return await ListLicensePlateNumbersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetNodeRequestSerializer,
        response=GetNodeResponseSerializer,
        request_name="GetNodeRequest",
        response_name="GetNodeResponse",
    )
    @forward_rpc_errors(GetNodeResponseSerializer, operation='node', mutation=False)
    async def GetNode(self, request, context):
        """查询按全局 ID 获取节点对象。"""
        serializer = GetNodeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await UtilityProcess().get_node(**serializer.validated_data)
        return await GetNodeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetPackersPerformanceDashboardRequestSerializer,
        response=GetPackersPerformanceDashboardResponseSerializer,
        request_name="GetPackersPerformanceDashboardRequest",
        response_name="GetPackersPerformanceDashboardResponse",
    )
    @forward_rpc_errors(GetPackersPerformanceDashboardResponseSerializer, operation='packers_performance_dashboard', mutation=False)
    async def GetPackersPerformanceDashboard(self, request, context):
        """查询打包人员绩效统计。"""
        serializer = GetPackersPerformanceDashboardRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().get_packers_performance_dashboard(**serializer.validated_data)
        return await GetPackersPerformanceDashboardResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListPacksPerDayRequestSerializer,
        response=ListPacksPerDayResponseSerializer,
        request_name="ListPacksPerDayRequest",
        response_name="ListPacksPerDayResponse",
    )
    @forward_rpc_errors(ListPacksPerDayResponseSerializer, operation='packs_per_day', mutation=False)
    async def ListPacksPerDay(self, request, context):
        """查询每日打包数量。"""
        serializer = ListPacksPerDayRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().list_packs_per_day(**serializer.validated_data)
        return await ListPacksPerDayResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetPickersPerformanceDashboardRequestSerializer,
        response=GetPickersPerformanceDashboardResponseSerializer,
        request_name="GetPickersPerformanceDashboardRequest",
        response_name="GetPickersPerformanceDashboardResponse",
    )
    @forward_rpc_errors(GetPickersPerformanceDashboardResponseSerializer, operation='pickers_performance_dashboard', mutation=False)
    async def GetPickersPerformanceDashboard(self, request, context):
        """查询拣货人员绩效统计。"""
        serializer = GetPickersPerformanceDashboardRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().get_pickers_performance_dashboard(**serializer.validated_data)
        return await GetPickersPerformanceDashboardResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListPicksPerDayRequestSerializer,
        response=ListPicksPerDayResponseSerializer,
        request_name="ListPicksPerDayRequest",
        response_name="ListPicksPerDayResponse",
    )
    @forward_rpc_errors(ListPicksPerDayResponseSerializer, operation='picks_per_day', mutation=False)
    async def ListPicksPerDay(self, request, context):
        """查询每日拣货数量。"""
        serializer = ListPicksPerDayRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LaborProcess().list_picks_per_day(**serializer.validated_data)
        return await ListPicksPerDayResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetRecurringDataExportRequestSerializer,
        response=GetRecurringDataExportResponseSerializer,
        request_name="GetRecurringDataExportRequest",
        response_name="GetRecurringDataExportResponse",
    )
    @forward_rpc_errors(GetRecurringDataExportResponseSerializer, operation='recurring_data_export', mutation=False)
    async def GetRecurringDataExport(self, request, context):
        """查询周期性数据导出信息。"""
        serializer = GetRecurringDataExportRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await DataExportProcess().get_recurring_data_export(**serializer.validated_data)
        return await GetRecurringDataExportResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetShippingContainerRequestSerializer,
        response=GetShippingContainerResponseSerializer,
        request_name="GetShippingContainerRequest",
        response_name="GetShippingContainerResponse",
    )
    @forward_rpc_errors(GetShippingContainerResponseSerializer, operation='shipping_container', mutation=False)
    async def GetShippingContainer(self, request, context):
        """查询指定运输容器。"""
        serializer = GetShippingContainerRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().get_shipping_container(**serializer.validated_data)
        return await GetShippingContainerResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListShippingContainersRequestSerializer,
        response=ListShippingContainersResponseSerializer,
        request_name="ListShippingContainersRequest",
        response_name="ListShippingContainersResponse",
    )
    @forward_rpc_errors(ListShippingContainersResponseSerializer, operation='shipping_containers', mutation=False)
    async def ListShippingContainers(self, request, context):
        """查询运输容器列表。"""
        serializer = ListShippingContainersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().list_shipping_containers(**serializer.validated_data)
        return await ListShippingContainersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetToteRequestSerializer,
        response=GetToteResponseSerializer,
        request_name="GetToteRequest",
        response_name="GetToteResponse",
    )
    @forward_rpc_errors(GetToteResponseSerializer, operation='tote', mutation=False)
    async def GetTote(self, request, context):
        """查询指定周转箱。"""
        serializer = GetToteRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().get_tote(**serializer.validated_data)
        return await GetToteResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListToteHistoryRequestSerializer,
        response=ListToteHistoryResponseSerializer,
        request_name="ListToteHistoryRequest",
        response_name="ListToteHistoryResponse",
    )
    @forward_rpc_errors(ListToteHistoryResponseSerializer, operation='tote_history', mutation=False)
    async def ListToteHistory(self, request, context):
        """查询周转箱历史记录。"""
        serializer = ListToteHistoryRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().list_tote_history(**serializer.validated_data)
        return await ListToteHistoryResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListTotesRequestSerializer,
        response=ListTotesResponseSerializer,
        request_name="ListTotesRequest",
        response_name="ListTotesResponse",
    )
    @forward_rpc_errors(ListTotesResponseSerializer, operation='totes', mutation=False)
    async def ListTotes(self, request, context):
        """查询周转箱列表。"""
        serializer = ListTotesRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().list_totes(**serializer.validated_data)
        return await ListTotesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetUuidRequestSerializer,
        response=GetUuidResponseSerializer,
        request_name="GetUuidRequest",
        response_name="GetUuidResponse",
    )
    @forward_rpc_errors(GetUuidResponseSerializer, operation='uuid', mutation=False)
    async def GetUuid(self, request, context):
        """查询旧版 ID 对应的全局标识。"""
        serializer = GetUuidRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await UtilityProcess().get_uuid(**serializer.validated_data)
        return await GetUuidResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddBillAdHocChargeRequestSerializer,
        response=AddBillAdHocChargeResponseSerializer,
        request_name="AddBillAdHocChargeRequest",
        response_name="AddBillAdHocChargeResponse",
    )
    @forward_rpc_errors(AddBillAdHocChargeResponseSerializer, operation='bill_add_ad_hoc_charge', mutation=True)
    async def AddBillAdHocCharge(self, request, context):
        """为账单添加临时费用。"""
        serializer = AddBillAdHocChargeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().add_bill_ad_hoc_charge(**serializer.validated_data)
        return await AddBillAdHocChargeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateBillRequestSerializer,
        response=CreateBillResponseSerializer,
        request_name="CreateBillRequest",
        response_name="CreateBillResponse",
    )
    @forward_rpc_errors(CreateBillResponseSerializer, operation='bill_create', mutation=True)
    async def CreateBill(self, request, context):
        """创建账单。"""
        serializer = CreateBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().create_bill(**serializer.validated_data)
        return await CreateBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteBillRequestSerializer,
        response=DeleteBillResponseSerializer,
        request_name="DeleteBillRequest",
        response_name="DeleteBillResponse",
    )
    @forward_rpc_errors(DeleteBillResponseSerializer, operation='bill_delete', mutation=True)
    async def DeleteBill(self, request, context):
        """删除账单。"""
        serializer = DeleteBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().delete_bill(**serializer.validated_data)
        return await DeleteBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateBillExportRequestSerializer,
        response=CreateBillExportResponseSerializer,
        request_name="CreateBillExportRequest",
        response_name="CreateBillExportResponse",
    )
    @forward_rpc_errors(CreateBillExportResponseSerializer, operation='bill_export_create', mutation=True)
    async def CreateBillExport(self, request, context):
        """创建账单导出任务。"""
        serializer = CreateBillExportRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().create_bill_export(**serializer.validated_data)
        return await CreateBillExportResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RecalculateBillRequestSerializer,
        response=RecalculateBillResponseSerializer,
        request_name="RecalculateBillRequest",
        response_name="RecalculateBillResponse",
    )
    @forward_rpc_errors(RecalculateBillResponseSerializer, operation='bill_recalculate', mutation=True)
    async def RecalculateBill(self, request, context):
        """重新计算账单费用。"""
        serializer = RecalculateBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().recalculate_bill(**serializer.validated_data)
        return await RecalculateBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=SubmitBillRequestSerializer,
        response=SubmitBillResponseSerializer,
        request_name="SubmitBillRequest",
        response_name="SubmitBillResponse",
    )
    @forward_rpc_errors(SubmitBillResponseSerializer, operation='bill_submit', mutation=True)
    async def SubmitBill(self, request, context):
        """提交账单。"""
        serializer = SubmitBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().submit_bill(**serializer.validated_data)
        return await SubmitBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateBillRequestSerializer,
        response=UpdateBillResponseSerializer,
        request_name="UpdateBillRequest",
        response_name="UpdateBillResponse",
    )
    @forward_rpc_errors(UpdateBillResponseSerializer, operation='bill_update', mutation=True)
    async def UpdateBill(self, request, context):
        """更新账单信息。"""
        serializer = UpdateBillRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().update_bill(**serializer.validated_data)
        return await UpdateBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateBillAdHocChargeRequestSerializer,
        response=UpdateBillAdHocChargeResponseSerializer,
        request_name="UpdateBillAdHocChargeRequest",
        response_name="UpdateBillAdHocChargeResponse",
    )
    @forward_rpc_errors(UpdateBillAdHocChargeResponseSerializer, operation='bill_update_ad_hoc_charge', mutation=True)
    async def UpdateBillAdHocCharge(self, request, context):
        """更新账单临时费用。"""
        serializer = UpdateBillAdHocChargeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await BillingProcess().update_bill_ad_hoc_charge(**serializer.validated_data)
        return await UpdateBillAdHocChargeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateCarrierBoxRequestSerializer,
        response=UpdateCarrierBoxResponseSerializer,
        request_name="UpdateCarrierBoxRequest",
        response_name="UpdateCarrierBoxResponse",
    )
    @forward_rpc_errors(UpdateCarrierBoxResponseSerializer, operation='carrier_box_update', mutation=True)
    async def UpdateCarrierBox(self, request, context):
        """更新承运商包装箱配置。"""
        serializer = UpdateCarrierBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().update_carrier_box(**serializer.validated_data)
        return await UpdateCarrierBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClearToteRequestSerializer,
        response=ClearToteResponseSerializer,
        request_name="ClearToteRequest",
        response_name="ClearToteResponse",
    )
    @forward_rpc_errors(ClearToteResponseSerializer, operation='clear_tote', mutation=True)
    async def ClearTote(self, request, context):
        """清空周转箱（与 tote_clear 功能相同）。"""
        serializer = ClearToteRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().clear_tote(**serializer.validated_data)
        return await ClearToteResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateCustomBoxRequestSerializer,
        response=CreateCustomBoxResponseSerializer,
        request_name="CreateCustomBoxRequest",
        response_name="CreateCustomBoxResponse",
    )
    @forward_rpc_errors(CreateCustomBoxResponseSerializer, operation='custom_box_create', mutation=True)
    async def CreateCustomBox(self, request, context):
        """创建自定义包装箱。"""
        serializer = CreateCustomBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().create_custom_box(**serializer.validated_data)
        return await CreateCustomBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteCustomBoxRequestSerializer,
        response=DeleteCustomBoxResponseSerializer,
        request_name="DeleteCustomBoxRequest",
        response_name="DeleteCustomBoxResponse",
    )
    @forward_rpc_errors(DeleteCustomBoxResponseSerializer, operation='custom_box_delete', mutation=True)
    async def DeleteCustomBox(self, request, context):
        """删除自定义包装箱。"""
        serializer = DeleteCustomBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().delete_custom_box(**serializer.validated_data)
        return await DeleteCustomBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateCustomBoxRequestSerializer,
        response=UpdateCustomBoxResponseSerializer,
        request_name="UpdateCustomBoxRequest",
        response_name="UpdateCustomBoxResponse",
    )
    @forward_rpc_errors(UpdateCustomBoxResponseSerializer, operation='custom_box_update', mutation=True)
    async def UpdateCustomBox(self, request, context):
        """更新自定义包装箱规格。"""
        serializer = UpdateCustomBoxRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await PackagingProcess().update_custom_box(**serializer.validated_data)
        return await UpdateCustomBoxResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateLicensePlateNumbersRequestSerializer,
        response=CreateLicensePlateNumbersResponseSerializer,
        request_name="CreateLicensePlateNumbersRequest",
        response_name="CreateLicensePlateNumbersResponse",
    )
    @forward_rpc_errors(CreateLicensePlateNumbersResponseSerializer, operation='license_plate_numbers_create', mutation=True)
    async def CreateLicensePlateNumbers(self, request, context):
        """创建物流容器编号。"""
        serializer = CreateLicensePlateNumbersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LpnProcess().create_license_plate_numbers(**serializer.validated_data)
        return await CreateLicensePlateNumbersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=MoveLicensePlateNumbersRequestSerializer,
        response=MoveLicensePlateNumbersResponseSerializer,
        request_name="MoveLicensePlateNumbersRequest",
        response_name="MoveLicensePlateNumbersResponse",
    )
    @forward_rpc_errors(MoveLicensePlateNumbersResponseSerializer, operation='license_plate_numbers_move', mutation=True)
    async def MoveLicensePlateNumbers(self, request, context):
        """移动 LPN 对应物流单元。"""
        serializer = MoveLicensePlateNumbersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await LpnProcess().move_license_plate_numbers(**serializer.validated_data)
        return await MoveLicensePlateNumbersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=BulkCreateLocationsRequestSerializer,
        response=BulkCreateLocationsResponseSerializer,
        request_name="BulkCreateLocationsRequest",
        response_name="BulkCreateLocationsResponse",
    )
    @forward_rpc_errors(BulkCreateLocationsResponseSerializer, operation='location_bulk_create', mutation=True)
    async def BulkCreateLocations(self, request, context):
        """批量创建库位。"""
        serializer = BulkCreateLocationsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await InventoryProcess().bulk_create_locations(**serializer.validated_data)
        return await BulkCreateLocationsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetMutationNodeRequestSerializer,
        response=GetMutationNodeResponseSerializer,
        request_name="GetMutationNodeRequest",
        response_name="GetMutationNodeResponse",
    )
    @forward_rpc_errors(GetMutationNodeResponseSerializer, operation='node', mutation=True)
    async def GetMutationNode(self, request, context):
        """按全局 ID 返回节点；不代表通用更新操作。"""
        serializer = GetMutationNodeRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await UtilityProcess().get_mutation_node(**serializer.validated_data)
        return await GetMutationNodeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=FulfillOrderRequestSerializer,
        response=FulfillOrderResponseSerializer,
        request_name="FulfillOrderRequest",
        response_name="FulfillOrderResponse",
    )
    @forward_rpc_errors(FulfillOrderResponseSerializer, operation='order_fulfill', mutation=True)
    async def FulfillOrder(self, request, context):
        """执行订单履约。"""
        serializer = FulfillOrderRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await OrderProcess().fulfill_order(**serializer.validated_data)
        return await FulfillOrderResponseSerializer(instance=result).amessage

    @grpc_action(
        request=AddShippingLabelToContainerRequestSerializer,
        response=AddShippingLabelToContainerResponseSerializer,
        request_name="AddShippingLabelToContainerRequest",
        response_name="AddShippingLabelToContainerResponse",
    )
    @forward_rpc_errors(AddShippingLabelToContainerResponseSerializer, operation='shipping_container_add_shipping_label', mutation=True)
    async def AddShippingLabelToContainer(self, request, context):
        """为运输容器添加面单。"""
        serializer = AddShippingLabelToContainerRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().add_shipping_label_to_container(**serializer.validated_data)
        return await AddShippingLabelToContainerResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateShippingContainersRequestSerializer,
        response=CreateShippingContainersResponseSerializer,
        request_name="CreateShippingContainersRequest",
        response_name="CreateShippingContainersResponse",
    )
    @forward_rpc_errors(CreateShippingContainersResponseSerializer, operation='shipping_container_create', mutation=True)
    async def CreateShippingContainers(self, request, context):
        """创建运输容器。"""
        serializer = CreateShippingContainersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().create_shipping_containers(**serializer.validated_data)
        return await CreateShippingContainersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteShippingContainersRequestSerializer,
        response=DeleteShippingContainersResponseSerializer,
        request_name="DeleteShippingContainersRequest",
        response_name="DeleteShippingContainersResponse",
    )
    @forward_rpc_errors(DeleteShippingContainersResponseSerializer, operation='shipping_container_delete', mutation=True)
    async def DeleteShippingContainers(self, request, context):
        """删除运输容器。"""
        serializer = DeleteShippingContainersRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().delete_shipping_containers(**serializer.validated_data)
        return await DeleteShippingContainersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=PrintShippingContainerBarcodeLabelsRequestSerializer,
        response=PrintShippingContainerBarcodeLabelsResponseSerializer,
        request_name="PrintShippingContainerBarcodeLabelsRequest",
        response_name="PrintShippingContainerBarcodeLabelsResponse",
    )
    @forward_rpc_errors(PrintShippingContainerBarcodeLabelsResponseSerializer, operation='shipping_container_print_barcode_labels', mutation=True)
    async def PrintShippingContainerBarcodeLabels(self, request, context):
        """打印运输容器条码标签。"""
        serializer = PrintShippingContainerBarcodeLabelsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().print_shipping_container_barcode_labels(**serializer.validated_data)
        return await PrintShippingContainerBarcodeLabelsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=RemoveShippingLabelFromContainerRequestSerializer,
        response=RemoveShippingLabelFromContainerResponseSerializer,
        request_name="RemoveShippingLabelFromContainerRequest",
        response_name="RemoveShippingLabelFromContainerResponse",
    )
    @forward_rpc_errors(RemoveShippingLabelFromContainerResponseSerializer, operation='shipping_container_remove_shipping_label', mutation=True)
    async def RemoveShippingLabelFromContainer(self, request, context):
        """移除运输容器关联面单。"""
        serializer = RemoveShippingLabelFromContainerRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ContainerProcess().remove_shipping_label_from_container(**serializer.validated_data)
        return await RemoveShippingLabelFromContainerResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateShippingPlanRequestSerializer,
        response=CreateShippingPlanResponseSerializer,
        request_name="CreateShippingPlanRequest",
        response_name="CreateShippingPlanResponse",
    )
    @forward_rpc_errors(CreateShippingPlanResponseSerializer, operation='shipping_plan_create', mutation=True)
    async def CreateShippingPlan(self, request, context):
        """创建运输计划。"""
        serializer = CreateShippingPlanRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ShippingProcess().create_shipping_plan(**serializer.validated_data)
        return await CreateShippingPlanResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ClearToteContentsRequestSerializer,
        response=ClearToteContentsResponseSerializer,
        request_name="ClearToteContentsRequest",
        response_name="ClearToteContentsResponse",
    )
    @forward_rpc_errors(ClearToteContentsResponseSerializer, operation='tote_clear', mutation=True)
    async def ClearToteContents(self, request, context):
        """清空周转箱。"""
        serializer = ClearToteContentsRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().clear_tote_contents(**serializer.validated_data)
        return await ClearToteContentsResponseSerializer(instance=result).amessage

    @grpc_action(
        request=CreateToteRequestSerializer,
        response=CreateToteResponseSerializer,
        request_name="CreateToteRequest",
        response_name="CreateToteResponse",
    )
    @forward_rpc_errors(CreateToteResponseSerializer, operation='tote_create', mutation=True)
    async def CreateTote(self, request, context):
        """创建周转箱。"""
        serializer = CreateToteRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().create_tote(**serializer.validated_data)
        return await CreateToteResponseSerializer(instance=result).amessage

    @grpc_action(
        request=DeleteToteRequestSerializer,
        response=DeleteToteResponseSerializer,
        request_name="DeleteToteRequest",
        response_name="DeleteToteResponse",
    )
    @forward_rpc_errors(DeleteToteResponseSerializer, operation='tote_delete', mutation=True)
    async def DeleteTote(self, request, context):
        """删除周转箱。"""
        serializer = DeleteToteRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().delete_tote(**serializer.validated_data)
        return await DeleteToteResponseSerializer(instance=result).amessage

    @grpc_action(
        request=TransferToteToLocationRequestSerializer,
        response=TransferToteToLocationResponseSerializer,
        request_name="TransferToteToLocationRequest",
        response_name="TransferToteToLocationResponse",
    )
    @forward_rpc_errors(TransferToteToLocationResponseSerializer, operation='tote_transfer_to_location', mutation=True)
    async def TransferToteToLocation(self, request, context):
        """将周转箱库存转移至库位。"""
        serializer = TransferToteToLocationRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().transfer_tote_to_location(**serializer.validated_data)
        return await TransferToteToLocationResponseSerializer(instance=result).amessage

    @grpc_action(
        request=UpdateToteRequestSerializer,
        response=UpdateToteResponseSerializer,
        request_name="UpdateToteRequest",
        response_name="UpdateToteResponse",
    )
    @forward_rpc_errors(UpdateToteResponseSerializer, operation='tote_update', mutation=True)
    async def UpdateTote(self, request, context):
        """更新周转箱。"""
        serializer = UpdateToteRequestSerializer(data=request_values(request))
        serializer.is_valid(raise_exception=True)
        result = await ToteProcess().update_tote(**serializer.validated_data)
        return await UpdateToteResponseSerializer(instance=result).amessage
