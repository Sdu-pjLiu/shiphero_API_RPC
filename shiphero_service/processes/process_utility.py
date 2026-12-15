from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


QUERY_NODE_QUERY = load_query("query_node")


UUID_QUERY = load_query("uuid")


MUTATION_NODE_QUERY = load_query("mutation_node")


class UtilityProcess(QueryProcess):
    """通用官方接口的变量转发和返回映射。"""

    async def get_node(self, **params: Any) -> dict[str, Any]:
        """查询按全局 ID 获取节点对象，仅转发本次明确提供的参数。"""
        return await self._query('node', QUERY_NODE_QUERY, params)

    async def get_uuid(self, **params: Any) -> dict[str, Any]:
        """查询旧版 ID 对应的全局标识，仅转发本次明确提供的参数。"""
        return await self._query('uuid', UUID_QUERY, params)

    async def get_mutation_node(self, **params: Any) -> dict[str, Any]:
        """按全局 ID 返回节点；不代表通用更新操作，仅转发本次明确提供的参数。"""
        return await self._query('node', MUTATION_NODE_QUERY, params)
