from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
SHIPMENT_QUERY = load_query("shipment")
SHIPMENTS_QUERY = load_query("shipments")
SHIPMENT_CREATE_QUERY = load_query("shipment_create")
SHIPMENT_CREATE_SHIPPING_LABEL_QUERY = load_query("shipment_create_shipping_label")


class ShipmentProcess(QueryProcess):

    async def get_shipment(self, **params: Any) -> dict[str, Any]:
        """按货件公开编号查询发货详情。"""
        return await self._query('shipment', SHIPMENT_QUERY, params)

    async def list_shipments(self, **params: Any) -> dict[str, Any]:
        """根据订单、时间、运单和作废状态查询发货首页。"""
        return await self._query('shipments', SHIPMENTS_QUERY, params)

    async def create_shipment(self, **params: Any) -> dict[str, Any]:
        """创建货件及可选配送面单。"""
        return await self._query('shipment_create', SHIPMENT_CREATE_QUERY, params)

    async def create_shipment_shipping_label(self, **params: Any) -> dict[str, Any]:
        """为指定货件创建配送面单。"""
        return await self._query('shipment_create_shipping_label', SHIPMENT_CREATE_SHIPPING_LABEL_QUERY, params)
