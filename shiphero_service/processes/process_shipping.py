from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


SHIPPING_PLAN_QUERY = load_query("shipping_plan")


SHIPPING_PLAN_CREATE_QUERY = load_query("shipping_plan_create")


class ShippingProcess(QueryProcess):

    async def get_shipping_plan(self, **params: Any) -> dict[str, Any]:
        """按编号查询运输计划及明细、包裹、托盘和运单。"""
        return await self._query('shipping_plan', SHIPPING_PLAN_QUERY, params)

    async def create_shipping_plan(self, **params: Any) -> dict[str, Any]:
        """创建运输计划，仅转发本次明确提供的参数。"""
        return await self._query('shipping_plan_create', SHIPPING_PLAN_CREATE_QUERY, params)
