from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
WORK_ORDER_ADD_FEES_QUERY = load_query("work_order_add_fees")
WORK_ORDER_QUERY = load_query("work_order")
WORK_ORDERS_QUERY = load_query("work_orders")
WORK_ORDER_AUTO_ASSIGN_PICK_LOCATIONS_QUERY = load_query("work_order_auto_assign_pick_locations")
WORK_ORDER_COMPLETE_QUERY = load_query("work_order_complete")
WORK_ORDER_CREATE_QUERY = load_query("work_order_create")
WORK_ORDER_REMOVE_FEES_QUERY = load_query("work_order_remove_fees")
WORK_ORDER_UPDATE_FEES_QUERY = load_query("work_order_update_fees")


class WorkOrderProcess(QueryProcess):

    async def get_work_order(self, **params: Any) -> dict[str, Any]:
        """根据整数编号查询工单及其组装信息和费用。"""
        return await self._query("work_order", WORK_ORDER_QUERY, params)

    async def list_work_orders(self, **params: Any) -> dict[str, Any]:
        """根据工单编号、状态、类型、客户和时间范围查询工单首页。"""
        return await self._query('work_orders', WORK_ORDERS_QUERY, params)

    async def auto_assign_work_order_pick_locations(self, **params: Any) -> dict[str, Any]:
        """自动分配工单拣货库位。"""
        return await self._query('work_order_auto_assign_pick_locations', WORK_ORDER_AUTO_ASSIGN_PICK_LOCATIONS_QUERY, params)

    async def complete_work_order(self, **params: Any) -> dict[str, Any]:
        """完成工单。"""
        return await self._query('work_order_complete', WORK_ORDER_COMPLETE_QUERY, params)

    async def create_work_order(self, **params: Any) -> dict[str, Any]:
        """创建工单。"""
        return await self._query('work_order_create', WORK_ORDER_CREATE_QUERY, params)

    async def remove_work_order_fees(self, **params: Any) -> dict[str, Any]:
        """移除工单费用。"""
        return await self._query('work_order_remove_fees', WORK_ORDER_REMOVE_FEES_QUERY, params)

    async def update_work_order_fees(self, **params: Any) -> dict[str, Any]:
        """更新工单费用。"""
        return await self._query('work_order_update_fees', WORK_ORDER_UPDATE_FEES_QUERY, params)

    async def add_work_order_fees(self, **params: Any) -> dict[str, Any]:
        """添加工单费用。"""
        return await self._query('work_order_add_fees', WORK_ORDER_ADD_FEES_QUERY, params)
