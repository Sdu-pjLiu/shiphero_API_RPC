from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


CARRIER_BOX_QUERY = load_query("carrier_box")


CARRIER_BOXES_QUERY = load_query("carrier_boxes")


CUSTOM_BOX_QUERY = load_query("custom_box")


CUSTOM_BOXES_QUERY = load_query("custom_boxes")


CARRIER_BOX_UPDATE_QUERY = load_query("carrier_box_update")


CUSTOM_BOX_CREATE_QUERY = load_query("custom_box_create")


CUSTOM_BOX_DELETE_QUERY = load_query("custom_box_delete")


CUSTOM_BOX_UPDATE_QUERY = load_query("custom_box_update")


class PackagingProcess(QueryProcess):
    """包装官方接口的变量转发和返回映射。"""

    async def get_carrier_box(self, **params: Any) -> dict[str, Any]:
        """查询指定承运商包装箱，仅转发本次明确提供的参数。"""
        return await self._query('carrier_box', CARRIER_BOX_QUERY, params)

    async def list_carrier_boxes(self, **params: Any) -> dict[str, Any]:
        """查询承运商包装箱列表，仅转发本次明确提供的参数。"""
        return await self._query('carrier_boxes', CARRIER_BOXES_QUERY, params)

    async def get_custom_box(self, **params: Any) -> dict[str, Any]:
        """查询指定自定义包装箱，仅转发本次明确提供的参数。"""
        return await self._query('custom_box', CUSTOM_BOX_QUERY, params)

    async def list_custom_boxes(self, **params: Any) -> dict[str, Any]:
        """查询自定义包装箱列表，仅转发本次明确提供的参数。"""
        return await self._query('custom_boxes', CUSTOM_BOXES_QUERY, params)

    async def update_carrier_box(self, **params: Any) -> dict[str, Any]:
        """更新承运商包装箱配置，仅转发本次明确提供的参数。"""
        return await self._query('carrier_box_update', CARRIER_BOX_UPDATE_QUERY, params)

    async def create_custom_box(self, **params: Any) -> dict[str, Any]:
        """创建自定义包装箱，仅转发本次明确提供的参数。"""
        return await self._query('custom_box_create', CUSTOM_BOX_CREATE_QUERY, params)

    async def delete_custom_box(self, **params: Any) -> dict[str, Any]:
        """删除自定义包装箱，仅转发本次明确提供的参数。"""
        return await self._query('custom_box_delete', CUSTOM_BOX_DELETE_QUERY, params)

    async def update_custom_box(self, **params: Any) -> dict[str, Any]:
        """更新自定义包装箱规格，仅转发本次明确提供的参数。"""
        return await self._query('custom_box_update', CUSTOM_BOX_UPDATE_QUERY, params)
