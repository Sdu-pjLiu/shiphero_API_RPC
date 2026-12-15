from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
INBOUND_SHIPMENT_QUERY = load_query("inbound_shipment")
INBOUND_SHIPMENT_IMAGES_QUERY = load_query("inbound_shipment_images")
INBOUND_SHIPMENT_LOCATION_SUMMARY_QUERY = load_query("inbound_shipment_location_summary")
INBOUND_SHIPMENT_SUMMARY_QUERY = load_query("inbound_shipment_summary")
INBOUND_SHIPMENTS_QUERY = load_query("inbound_shipments")
INBOUND_SHIPMENT_CREATE_QUERY = load_query("inbound_shipment_create")
INBOUND_SHIPMENT_DELETE_QUERY = load_query("inbound_shipment_delete")
INBOUND_SHIPMENT_UPDATE_QUERY = load_query("inbound_shipment_update")


class InboundProcess(QueryProcess):

    async def get_inbound_shipment(self, **params: Any) -> dict[str, Any]:
        """按公开编号查询入库货件及关联采购单。"""
        return await self._query('inbound_shipment', INBOUND_SHIPMENT_QUERY, params)

    async def list_inbound_shipment_images(self, **params: Any) -> dict[str, Any]:
        """按入库货件编号查询图片列表。"""
        return await self._query('inbound_shipment_images', INBOUND_SHIPMENT_IMAGES_QUERY, params)

    async def get_inbound_shipment_location_summary(self, **params: Any) -> dict[str, Any]:
        """按货件和归属筛选查询库位汇总。"""
        return await self._query("inbound_shipment_location_summary", INBOUND_SHIPMENT_LOCATION_SUMMARY_QUERY, params)

    async def get_inbound_shipment_summary(self, **params: Any) -> dict[str, Any]:
        """按货件、容器及收货条件查询入库汇总。"""
        return await self._query("inbound_shipment_summary", INBOUND_SHIPMENT_SUMMARY_QUERY, params)

    async def list_inbound_shipments(self, **params: Any) -> dict[str, Any]:
        """按客户、仓库、状态和时间区间查询入库货件首页。"""
        return await self._query('inbound_shipments', INBOUND_SHIPMENTS_QUERY, params)

    async def create_inbound_shipment(self, **params: Any) -> dict[str, Any]:
        """创建入库货件并返回关联采购单。"""
        return await self._query('inbound_shipment_create', INBOUND_SHIPMENT_CREATE_QUERY, params)

    async def delete_inbound_shipment(self, **params: Any) -> dict[str, Any]:
        """删除待到达或已到达的入库货件。"""
        return await self._query('inbound_shipment_delete', INBOUND_SHIPMENT_DELETE_QUERY, params)

    async def update_inbound_shipment(self, **params: Any) -> dict[str, Any]:
        """更新入库货件的仓库、采购单和运输信息。"""
        return await self._query('inbound_shipment_update', INBOUND_SHIPMENT_UPDATE_QUERY, params)
