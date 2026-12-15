from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


LABOR_JOBS_QUERY = load_query("labor_jobs")


LABOR_UNITS_QUERY = load_query("labor_units")


LABOR_WORKERS_QUERY = load_query("labor_workers")


PACKERS_PERFORMANCE_DASHBOARD_QUERY = load_query("packers_performance_dashboard")


PACKS_PER_DAY_QUERY = load_query("packs_per_day")


PICKERS_PERFORMANCE_DASHBOARD_QUERY = load_query("pickers_performance_dashboard")


PICKS_PER_DAY_QUERY = load_query("picks_per_day")


class LaborProcess(QueryProcess):
    """人员绩效官方接口的变量转发和返回映射。"""

    async def list_labor_jobs(self, **params: Any) -> dict[str, Any]:
        """查询人工作业任务，仅转发本次明确提供的参数。"""
        return await self._query('labor_jobs', LABOR_JOBS_QUERY, params)

    async def list_labor_units(self, **params: Any) -> dict[str, Any]:
        """查询人工服务计量单位，仅转发本次明确提供的参数。"""
        return await self._query('labor_units', LABOR_UNITS_QUERY, params)

    async def list_labor_workers(self, **params: Any) -> dict[str, Any]:
        """查询仓库作业人员，仅转发本次明确提供的参数。"""
        return await self._query('labor_workers', LABOR_WORKERS_QUERY, params)

    async def get_packers_performance_dashboard(self, **params: Any) -> dict[str, Any]:
        """查询打包人员绩效统计，仅转发本次明确提供的参数。"""
        return await self._query('packers_performance_dashboard', PACKERS_PERFORMANCE_DASHBOARD_QUERY, params)

    async def list_packs_per_day(self, **params: Any) -> dict[str, Any]:
        """查询每日打包数量，仅转发本次明确提供的参数。"""
        return await self._query('packs_per_day', PACKS_PER_DAY_QUERY, params)

    async def get_pickers_performance_dashboard(self, **params: Any) -> dict[str, Any]:
        """查询拣货人员绩效统计，仅转发本次明确提供的参数。"""
        return await self._query('pickers_performance_dashboard', PICKERS_PERFORMANCE_DASHBOARD_QUERY, params)

    async def list_picks_per_day(self, **params: Any) -> dict[str, Any]:
        """查询每日拣货数量，仅转发本次明确提供的参数。"""
        return await self._query('picks_per_day', PICKS_PER_DAY_QUERY, params)
