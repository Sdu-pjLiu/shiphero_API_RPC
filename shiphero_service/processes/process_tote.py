from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


TOTE_QUERY = load_query("tote")


TOTE_HISTORY_QUERY = load_query("tote_history")


TOTES_QUERY = load_query("totes")


CLEAR_TOTE_QUERY = load_query("clear_tote")


TOTE_CLEAR_QUERY = load_query("tote_clear")


TOTE_CREATE_QUERY = load_query("tote_create")


TOTE_DELETE_QUERY = load_query("tote_delete")


TOTE_TRANSFER_TO_LOCATION_QUERY = load_query("tote_transfer_to_location")


TOTE_UPDATE_QUERY = load_query("tote_update")


class ToteProcess(QueryProcess):
    """周转箱官方接口的变量转发和返回映射。"""

    async def get_tote(self, **params: Any) -> dict[str, Any]:
        """查询指定周转箱，仅转发本次明确提供的参数。"""
        return await self._query('tote', TOTE_QUERY, params)

    async def list_tote_history(self, **params: Any) -> dict[str, Any]:
        """查询周转箱历史记录，仅转发本次明确提供的参数。"""
        return await self._query('tote_history', TOTE_HISTORY_QUERY, params)

    async def list_totes(self, **params: Any) -> dict[str, Any]:
        """查询周转箱列表，仅转发本次明确提供的参数。"""
        return await self._query('totes', TOTES_QUERY, params)

    async def clear_tote(self, **params: Any) -> dict[str, Any]:
        """清空周转箱（与 tote_clear 功能相同），仅转发本次明确提供的参数。"""
        return await self._query('clear_tote', CLEAR_TOTE_QUERY, params)

    async def clear_tote_contents(self, **params: Any) -> dict[str, Any]:
        """清空周转箱，仅转发本次明确提供的参数。"""
        return await self._query('tote_clear', TOTE_CLEAR_QUERY, params)

    async def create_tote(self, **params: Any) -> dict[str, Any]:
        """创建周转箱，仅转发本次明确提供的参数。"""
        return await self._query('tote_create', TOTE_CREATE_QUERY, params)

    async def delete_tote(self, **params: Any) -> dict[str, Any]:
        """删除周转箱，仅转发本次明确提供的参数。"""
        return await self._query('tote_delete', TOTE_DELETE_QUERY, params)

    async def transfer_tote_to_location(self, **params: Any) -> dict[str, Any]:
        """将周转箱库存转移至库位，仅转发本次明确提供的参数。"""
        return await self._query('tote_transfer_to_location', TOTE_TRANSFER_TO_LOCATION_QUERY, params)

    async def update_tote(self, **params: Any) -> dict[str, Any]:
        """更新周转箱，仅转发本次明确提供的参数。"""
        return await self._query('tote_update', TOTE_UPDATE_QUERY, params)
