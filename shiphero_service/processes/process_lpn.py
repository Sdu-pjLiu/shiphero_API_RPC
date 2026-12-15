from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


LICENSE_PLATE_NUMBERS_QUERY = load_query("license_plate_numbers")


LICENSE_PLATE_NUMBERS_CREATE_QUERY = load_query("license_plate_numbers_create")


LICENSE_PLATE_NUMBERS_MOVE_QUERY = load_query("license_plate_numbers_move")


class LpnProcess(QueryProcess):
    """LPN官方接口的变量转发和返回映射。"""

    async def list_license_plate_numbers(self, **params: Any) -> dict[str, Any]:
        """查询物流容器编号及关联信息，仅转发本次明确提供的参数。"""
        return await self._query('license_plate_numbers', LICENSE_PLATE_NUMBERS_QUERY, params)

    async def create_license_plate_numbers(self, **params: Any) -> dict[str, Any]:
        """创建物流容器编号，仅转发本次明确提供的参数。"""
        return await self._query('license_plate_numbers_create', LICENSE_PLATE_NUMBERS_CREATE_QUERY, params)

    async def move_license_plate_numbers(self, **params: Any) -> dict[str, Any]:
        """移动 LPN 对应物流单元，仅转发本次明确提供的参数。"""
        return await self._query('license_plate_numbers_move', LICENSE_PLATE_NUMBERS_MOVE_QUERY, params)
