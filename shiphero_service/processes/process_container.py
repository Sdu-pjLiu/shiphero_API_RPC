from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


SHIPPING_CONTAINER_QUERY = load_query("shipping_container")


SHIPPING_CONTAINERS_QUERY = load_query("shipping_containers")


SHIPPING_CONTAINER_ADD_SHIPPING_LABEL_QUERY = load_query("shipping_container_add_shipping_label")


SHIPPING_CONTAINER_CREATE_QUERY = load_query("shipping_container_create")


SHIPPING_CONTAINER_DELETE_QUERY = load_query("shipping_container_delete")


SHIPPING_CONTAINER_PRINT_BARCODE_LABELS_QUERY = load_query("shipping_container_print_barcode_labels")


SHIPPING_CONTAINER_REMOVE_SHIPPING_LABEL_QUERY = load_query("shipping_container_remove_shipping_label")


class ContainerProcess(QueryProcess):
    """运输容器官方接口的变量转发和返回映射。"""

    async def get_shipping_container(self, **params: Any) -> dict[str, Any]:
        """查询指定运输容器，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container', SHIPPING_CONTAINER_QUERY, params)

    async def list_shipping_containers(self, **params: Any) -> dict[str, Any]:
        """查询运输容器列表，仅转发本次明确提供的参数。"""
        return await self._query('shipping_containers', SHIPPING_CONTAINERS_QUERY, params)

    async def add_shipping_label_to_container(self, **params: Any) -> dict[str, Any]:
        """为运输容器添加面单，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container_add_shipping_label', SHIPPING_CONTAINER_ADD_SHIPPING_LABEL_QUERY, params)

    async def create_shipping_containers(self, **params: Any) -> dict[str, Any]:
        """创建运输容器，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container_create', SHIPPING_CONTAINER_CREATE_QUERY, params)

    async def delete_shipping_containers(self, **params: Any) -> dict[str, Any]:
        """删除运输容器，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container_delete', SHIPPING_CONTAINER_DELETE_QUERY, params)

    async def print_shipping_container_barcode_labels(self, **params: Any) -> dict[str, Any]:
        """打印运输容器条码标签，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container_print_barcode_labels', SHIPPING_CONTAINER_PRINT_BARCODE_LABELS_QUERY, params)

    async def remove_shipping_label_from_container(self, **params: Any) -> dict[str, Any]:
        """移除运输容器关联面单，仅转发本次明确提供的参数。"""
        return await self._query('shipping_container_remove_shipping_label', SHIPPING_CONTAINER_REMOVE_SHIPPING_LABEL_QUERY, params)
