from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    check_connection,
    load_query,
)


ORDER_QUERY = load_query("order")
ORDERS_QUERY = load_query("orders")
MERGEABLE_ORDERS_QUERY = load_query("mergeable_orders")
ORDER_HISTORY_QUERY = load_query("order_history")
ORDER_ADD_ATTACHMENT_QUERY = load_query("order_add_attachment")
ORDER_ADD_HISTORY_ENTRY_QUERY = load_query("order_add_history_entry")
ORDER_ADD_LINE_ITEMS_QUERY = load_query("order_add_line_items")
ORDER_ADD_TAGS_QUERY = load_query("order_add_tags")
ORDER_BULK_ADD_TAGS_QUERY = load_query("order_bulk_add_tags")
ORDER_BULK_REMOVE_TAGS_QUERY = load_query("order_bulk_remove_tags")
ORDER_CANCEL_QUERY = load_query("order_cancel")
ORDER_CHANGE_WAREHOUSE_QUERY = load_query("order_change_warehouse")
ORDER_CLEAR_TAGS_QUERY = load_query("order_clear_tags")
ORDER_CREATE_QUERY = load_query("order_create")
ORDER_FULFILLMENT_STATUS_CREATE_QUERY = load_query("order_fulfillment_status_create")
ORDER_MERGE_QUERY = load_query("order_merge")
ORDER_REMOVE_LINE_ITEMS_QUERY = load_query("order_remove_line_items")
ORDER_SET_LINE_ITEM_SKU_QUERY = load_query("order_set_line_item_sku")
ORDER_UNMERGE_QUERY = load_query("order_unmerge")
ORDER_UPDATE_QUERY = load_query("order_update")
ORDER_UPDATE_FULFILLMENT_STATUS_QUERY = load_query("order_update_fulfillment_status")
ORDER_UPDATE_HOLDS_QUERY = load_query("order_update_holds")
ORDER_UPDATE_LINE_ITEMS_QUERY = load_query("order_update_line_items")
ORDER_UPDATE_TAGS_QUERY = load_query("order_update_tags")


def check_order(order):
    """检查每笔订单的明细分页结构，保留原始节点和游标。"""
    if order.get("line_items") is not None:
        check_connection(order["line_items"])


ORDER_FULFILL_QUERY = load_query("order_fulfill")


class OrderProcess(QueryProcess):
    async def get_order(self, id: str, analyze: bool | None=False) -> dict[str, Any]:
        """按 ShipHero Public API ID 查询单笔订单。"""
        variables = {"id": id, "analyze": False if analyze is None else analyze}
        return await self._query('order', ORDER_QUERY, variables)
    async def list_orders(self, **params: Any) -> dict[str, Any]:
        """按筛选条件查询首屏订单。"""
        return await self._query('orders', ORDERS_QUERY, params)

    async def list_mergeable_orders(self, **params: Any) -> dict[str, Any]:
        """查询可合并订单首页及其候选订单。"""
        return await self._query('mergeable_orders', MERGEABLE_ORDERS_QUERY, params)

    async def list_order_history(self, **params: Any) -> dict[str, Any]:
        """按订单、用户和日期查询订单历史首页。"""
        return await self._query('order_history', ORDER_HISTORY_QUERY, params)

    async def add_order_attachment(self, **params: Any) -> dict[str, Any]:
        """为订单增加附件。"""
        return await self._query('order_add_attachment', ORDER_ADD_ATTACHMENT_QUERY, params)

    async def add_order_history_entry(self, **params: Any) -> dict[str, Any]:
        """追加订单历史备注。"""
        return await self._query('order_add_history_entry', ORDER_ADD_HISTORY_ENTRY_QUERY, params)

    async def add_order_line_items(self, **params: Any) -> dict[str, Any]:
        """向订单追加商品明细。"""
        return await self._query('order_add_line_items', ORDER_ADD_LINE_ITEMS_QUERY, params)

    async def add_order_tags(self, **params: Any) -> dict[str, Any]:
        """追加订单标签并保留原标签。"""
        return await self._query('order_add_tags', ORDER_ADD_TAGS_QUERY, params)

    async def bulk_add_order_tags(self, **params: Any) -> dict[str, Any]:
        """批量为最多50个订单追加标签。"""
        return await self._query('order_bulk_add_tags', ORDER_BULK_ADD_TAGS_QUERY, params)

    async def bulk_remove_order_tags(self, **params: Any) -> dict[str, Any]:
        """批量移除最多50个订单的指定标签。"""
        return await self._query('order_bulk_remove_tags', ORDER_BULK_REMOVE_TAGS_QUERY, params)

    async def cancel_order(self, **params: Any) -> dict[str, Any]:
        """按订单编号取消订单。"""
        return await self._query('order_cancel', ORDER_CANCEL_QUERY, params)

    async def change_order_warehouse(self, **params: Any) -> dict[str, Any]:
        """更换订单全部明细的仓库并清除待发货记录。"""
        return await self._query('order_change_warehouse', ORDER_CHANGE_WAREHOUSE_QUERY, params)

    async def clear_order_tags(self, **params: Any) -> dict[str, Any]:
        """清空指定订单的全部标签。"""
        return await self._query('order_clear_tags', ORDER_CLEAR_TAGS_QUERY, params)

    async def create_order(self, **params: Any) -> dict[str, Any]:
        """创建订单及商品明细。"""
        return await self._query('order_create', ORDER_CREATE_QUERY, params)

    async def create_order_fulfillment_status(self, **params: Any) -> dict[str, Any]:
        """创建自定义履约状态。"""
        return await self._query('order_fulfillment_status_create', ORDER_FULFILLMENT_STATUS_CREATE_QUERY, params)

    async def merge_orders(self, **params: Any) -> dict[str, Any]:
        """将一个或多个子订单合并到主订单。"""
        return await self._query('order_merge', ORDER_MERGE_QUERY, params)

    async def remove_order_line_items(self, **params: Any) -> dict[str, Any]:
        """按明细编号移除订单商品。"""
        return await self._query('order_remove_line_items', ORDER_REMOVE_LINE_ITEMS_QUERY, params)

    async def set_order_line_item_sku(self, **params: Any) -> dict[str, Any]:
        """替换订单明细的商品编码。"""
        return await self._query('order_set_line_item_sku', ORDER_SET_LINE_ITEM_SKU_QUERY, params)

    async def unmerge_orders(self, **params: Any) -> dict[str, Any]:
        """解除订单合并关系。"""
        return await self._query('order_unmerge', ORDER_UNMERGE_QUERY, params)

    async def update_order(self, **params: Any) -> dict[str, Any]:
        """更新订单信息及地址。"""
        return await self._query('order_update', ORDER_UPDATE_QUERY, params)

    async def update_order_fulfillment_status(self, **params: Any) -> dict[str, Any]:
        """更新订单履约状态。"""
        return await self._query('order_update_fulfillment_status', ORDER_UPDATE_FULFILLMENT_STATUS_QUERY, params)

    async def update_order_holds(self, **params: Any) -> dict[str, Any]:
        """设置或解除订单暂停标志。"""
        return await self._query('order_update_holds', ORDER_UPDATE_HOLDS_QUERY, params)

    async def update_order_line_items(self, **params: Any) -> dict[str, Any]:
        """按明细编号更新订单中的商品。"""
        return await self._query('order_update_line_items', ORDER_UPDATE_LINE_ITEMS_QUERY, params)

    async def update_order_tags(self, **params: Any) -> dict[str, Any]:
        """替换订单全部标签。"""
        return await self._query('order_update_tags', ORDER_UPDATE_TAGS_QUERY, params)

    async def fulfill_order(self, **params: Any) -> dict[str, Any]:
        """执行订单履约，仅转发本次明确提供的参数。"""
        return await self._query('order_fulfill', ORDER_FULFILL_QUERY, params)
