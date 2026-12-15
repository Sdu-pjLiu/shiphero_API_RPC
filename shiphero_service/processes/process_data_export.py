from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


DATA_EXPORTS_QUERY = load_query("data_exports")


LAKEHERO_DATA_EXPORT_QUERY = load_query("lakehero_data_export")


RECURRING_DATA_EXPORT_QUERY = load_query("recurring_data_export")


class DataExportProcess(QueryProcess):
    """数据导出官方接口的变量转发和返回映射。"""

    async def list_data_exports(self, **params: Any) -> dict[str, Any]:
        """查询数据导出任务及文件，仅转发本次明确提供的参数。"""
        return await self._query('data_exports', DATA_EXPORTS_QUERY, params)

    async def get_lakehero_data_export(self, **params: Any) -> dict[str, Any]:
        """查询LakeHero 数据导出信息，仅转发本次明确提供的参数。"""
        return await self._query('lakehero_data_export', LAKEHERO_DATA_EXPORT_QUERY, params)

    async def get_recurring_data_export(self, **params: Any) -> dict[str, Any]:
        """查询周期性数据导出信息，仅转发本次明确提供的参数。"""
        return await self._query('recurring_data_export', RECURRING_DATA_EXPORT_QUERY, params)
