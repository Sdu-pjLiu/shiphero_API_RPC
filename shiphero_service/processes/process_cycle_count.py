from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


CYCLE_COUNT_RECOUNT_CREATE_QUERY = load_query("cycle_count_recount_create")
CYCLE_COUNT_LOCATIONS_CREATE_QUERY = load_query("cycle_count_locations_create")
CYCLE_COUNT_ITEMS_CREATE_QUERY = load_query("cycle_count_items_create")


CYCLE_COUNT_QUERY = load_query("cycle_count")


CYCLE_COUNTS_QUERY = load_query("cycle_counts")


class CycleCountProcess(QueryProcess):
    """组织盘点 API 参数，不在 RPC 服务内计算盘点业务。"""

    async def create_items_cycle_count(self, **params: Any) -> dict[str, Any]:
        """按商品和筛选条件异步创建盘点任务。"""
        return await self._query('cycle_count_items_create', CYCLE_COUNT_ITEMS_CREATE_QUERY, params)

    async def create_locations_cycle_count(self, **params: Any) -> dict[str, Any]:
        """按库位前缀和类型异步创建盘点任务。"""
        return await self._query('cycle_count_locations_create', CYCLE_COUNT_LOCATIONS_CREATE_QUERY, params)

    async def create_recount_cycle_count(self, **params: Any) -> dict[str, Any]:
        """为之前盘点存在差异的商品异步创建复盘任务。"""
        return await self._query('cycle_count_recount_create', CYCLE_COUNT_RECOUNT_CREATE_QUERY, params)

    async def get_cycle_count(self, **params: Any) -> dict[str, Any]:
        """查询指定循环盘点任务，仅转发本次明确提供的参数。"""
        return await self._query('cycle_count', CYCLE_COUNT_QUERY, params)

    async def list_cycle_counts(self, **params: Any) -> dict[str, Any]:
        """查询循环盘点任务列表，仅转发本次明确提供的参数。"""
        return await self._query('cycle_counts', CYCLE_COUNTS_QUERY, params)
