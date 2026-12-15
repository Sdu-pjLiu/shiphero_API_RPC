from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
WAREHOUSE_PROFILE_CREATE_QUERY = load_query("warehouse_profile_create")
WAREHOUSE_PRODUCT_DELETE_QUERY = load_query("warehouse_product_delete")
WAREHOUSE_CREATE_QUERY = load_query("warehouse_create")


class WarehouseProcess(QueryProcess):
    """转发仓库配置操作，业务权限和实体约束由上游处理。"""

    async def create_warehouse(self, **params: Any) -> dict[str, Any]:
        """创建实体仓库并配置发票面单地址。"""
        return await self._query('warehouse_create', WAREHOUSE_CREATE_QUERY, params)

    async def delete_warehouse_product(self, **params: Any) -> dict[str, Any]:
        """移除单个仓库的商品关联。"""
        return await self._query('warehouse_product_delete', WAREHOUSE_PRODUCT_DELETE_QUERY, params)

    async def create_warehouse_profile(self, **params: Any) -> dict[str, Any]:
        """为实体仓库创建非默认配置档案。"""
        return await self._query('warehouse_profile_create', WAREHOUSE_PROFILE_CREATE_QUERY, params)
