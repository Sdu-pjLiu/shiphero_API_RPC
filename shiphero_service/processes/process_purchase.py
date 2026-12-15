from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
PURCHASE_ORDER_QUERY = load_query("purchase_order")
PURCHASE_ORDERS_QUERY = load_query("purchase_orders")
PURCHASE_ORDER_ADD_ATTACHMENT_QUERY = load_query("purchase_order_add_attachment")
PURCHASE_ORDER_CANCEL_QUERY = load_query("purchase_order_cancel")
PURCHASE_ORDER_CLOSE_QUERY = load_query("purchase_order_close")
PURCHASE_ORDER_CREATE_QUERY = load_query("purchase_order_create")
PURCHASE_ORDER_SET_FULFILLMENT_STATUS_QUERY = load_query("purchase_order_set_fulfillment_status")
PURCHASE_ORDER_UPDATE_QUERY = load_query("purchase_order_update")


class PurchaseProcess(QueryProcess):

    async def get_purchase_order(self, **params: Any) -> dict[str, Any]:
        """按公开编号或采购单号查询采购详情。"""
        return await self._query('purchase_order', PURCHASE_ORDER_QUERY, params)

    async def list_purchase_orders(self, **params: Any) -> dict[str, Any]:
        """按采购单号、商品、仓库及时间范围查询采购单首页。"""
        return await self._query('purchase_orders', PURCHASE_ORDERS_QUERY, params)

    async def add_purchase_order_attachment(self, **params: Any) -> dict[str, Any]:
        """上传采购单附件。"""
        return await self._query('purchase_order_add_attachment', PURCHASE_ORDER_ADD_ATTACHMENT_QUERY, params)

    async def cancel_purchase_order(self, **params: Any) -> dict[str, Any]:
        """取消采购单。"""
        return await self._query('purchase_order_cancel', PURCHASE_ORDER_CANCEL_QUERY, params)

    async def close_purchase_order(self, **params: Any) -> dict[str, Any]:
        """关闭采购单。"""
        return await self._query('purchase_order_close', PURCHASE_ORDER_CLOSE_QUERY, params)

    async def create_purchase_order(self, **params: Any) -> dict[str, Any]:
        """创建采购单及采购明细。"""
        return await self._query('purchase_order_create', PURCHASE_ORDER_CREATE_QUERY, params)

    async def set_purchase_order_fulfillment_status(self, **params: Any) -> dict[str, Any]:
        """设置采购单履约状态。"""
        return await self._query('purchase_order_set_fulfillment_status', PURCHASE_ORDER_SET_FULFILLMENT_STATUS_QUERY, params)

    async def update_purchase_order(self, **params: Any) -> dict[str, Any]:
        """更新采购单和明细。"""
        return await self._query('purchase_order_update', PURCHASE_ORDER_UPDATE_QUERY, params)
