# 实现 ShipHero 查询接口，调用业务处理模块并返回序列化结果。
from asgiref.sync import sync_to_async
from django_socio_grpc.decorators import grpc_action
from django_socio_grpc.generics import GenericService
from rest_framework.exceptions import ValidationError

from shiphero_service.processes.process_account import AccountProcess
from shiphero_service.serializers.serializer_account import (
    GetAccountRequestSerializer,
    GetAccountResponseSerializer,
)
from shiphero_service.processes.process_billing import BillingProcess
from shiphero_service.serializers.serializer_billing import (
    ListAdHocChargesRequestSerializer,
    ListAdHocChargesResponseSerializer,
    GetBillRequestSerializer,
    GetBillResponseSerializer,
    GetBillChargeRequestSerializer,
    GetBillChargeResponseSerializer,
    ListBillChargesRequestSerializer,
    ListBillChargesResponseSerializer,
)
from shiphero_service.processes.process_order import OrderProcess
from shiphero_service.serializers.serializer_order import (
    GetOrderRequestSerializer,
    GetOrderResponseSerializer,
    ListOrdersRequestSerializer,
    ListOrdersResponseSerializer,
)


class ShipHeroRpcService(GenericService):
    @grpc_action(
        request=GetOrderRequestSerializer,
        response=GetOrderResponseSerializer,
        request_name="GetOrderRequest",
        response_name="GetOrderResponse",
    )
    async def GetOrder(self, request, context):
        """按 ShipHero Public API ID 查询单个订单。"""
        # 仅转发通过 RPC 入参校验的数据。
        serializer = GetOrderRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        params = serializer.validated_data
        # GraphQL 单查要求非空 String!。
        if not params.get("id"):
            raise ValidationError({"id": "订单 ID 不能为空"})
        result = await sync_to_async(OrderProcess().get_order, thread_sensitive=False)(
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
    async def ListOrders(self, request, context):
        """按筛选条件查询首批订单。"""
        serializer = ListOrdersRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        result = await sync_to_async(OrderProcess().list_orders, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await ListOrdersResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetAccountRequestSerializer,
        response=GetAccountResponseSerializer,
        request_name="GetAccountRequest",
        response_name="GetAccountResponse",
    )
    async def GetAccount(self, request, context):
        """查询当前账户、客户和仓库信息。"""
        serializer = GetAccountRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        result = await sync_to_async(AccountProcess().get_account, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await GetAccountResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListAdHocChargesRequestSerializer,
        response=ListAdHocChargesResponseSerializer,
        request_name="ListAdHocChargesRequest",
        response_name="ListAdHocChargesResponse",
    )
    async def ListAdHocCharges(self, request, context):
        """按编号、客户、账单或日期查询一页临时费用。"""
        serializer = ListAdHocChargesRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        result = await sync_to_async(BillingProcess().list_ad_hoc_charges, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await ListAdHocChargesResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetBillRequestSerializer,
        response=GetBillResponseSerializer,
        request_name="GetBillRequest",
        response_name="GetBillResponse",
    )
    async def GetBill(self, request, context):
        """按账单编号查询账单、分类汇总和导出记录。"""
        serializer = GetBillRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("id"):
            raise ValidationError({"id": "账单编号不能为空"})
        result = await sync_to_async(BillingProcess().get_bill, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await GetBillResponseSerializer(instance=result).amessage

    @grpc_action(
        request=GetBillChargeRequestSerializer,
        response=GetBillChargeResponseSerializer,
        request_name="GetBillChargeRequest",
        response_name="GetBillChargeResponse",
    )
    async def GetBillCharge(self, request, context):
        """按费用编号查询单条账单费用。"""
        serializer = GetBillChargeRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("id"):
            raise ValidationError({"id": "费用编号不能为空"})
        result = await sync_to_async(BillingProcess().get_bill_charge, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await GetBillChargeResponseSerializer(instance=result).amessage

    @grpc_action(
        request=ListBillChargesRequestSerializer,
        response=ListBillChargesResponseSerializer,
        request_name="ListBillChargesRequest",
        response_name="ListBillChargesResponse",
    )
    async def ListBillCharges(self, request, context):
        """按账单编号查询一页费用。"""
        serializer = ListBillChargesRequestSerializer(message=request)
        serializer.is_valid(raise_exception=True)
        if not serializer.validated_data.get("bill_id"):
            raise ValidationError({"bill_id": "账单编号不能为空"})
        result = await sync_to_async(BillingProcess().list_bill_charges, thread_sensitive=False)(
            **serializer.validated_data
        )
        return await ListBillChargesResponseSerializer(instance=result).amessage
