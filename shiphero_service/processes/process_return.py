from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
RETURN_QUERY = load_query("return")
RETURN_EXCHANGE_QUERY = load_query("return_exchange")
RETURNS_QUERY = load_query("returns")
RETURN_ADD_ATTACHMENT_QUERY = load_query("return_add_attachment")
RETURN_CREATE_QUERY = load_query("return_create")
RETURN_CREATE_EXCHANGE_QUERY = load_query("return_create_exchange")
RETURN_RECEIVE_LINE_ITEM_QUERY = load_query("return_receive_line_item")
RETURN_UPDATE_STATUS_QUERY = load_query("return_update_status")


class ReturnProcess(QueryProcess):

    async def get_return(self, **params: Any) -> dict[str, Any]:
        """按退货编号查询退货详情。"""
        return await self._query("return", RETURN_QUERY, params)

    async def get_return_exchange(self, **params: Any) -> dict[str, Any]:
        """按换货编号查询换货订单及原退货单。"""
        return await self._query("return_exchange", RETURN_EXCHANGE_QUERY, params)

    async def list_returns(self, **params: Any) -> dict[str, Any]:
        """按订单、仓库、客户、运单号和时间范围查询退货首页。"""
        return await self._query('returns', RETURNS_QUERY, params)

    async def add_return_attachment(self, **params: Any) -> dict[str, Any]:
        """为退货单或退货明细添加附件。"""
        return await self._query('return_add_attachment', RETURN_ADD_ATTACHMENT_QUERY, params)

    async def create_return(self, **params: Any) -> dict[str, Any]:
        """创建退货单及明细。"""
        return await self._query('return_create', RETURN_CREATE_QUERY, params)

    async def create_return_exchange(self, **params: Any) -> dict[str, Any]:
        """为退货单创建换货订单。"""
        return await self._query('return_create_exchange', RETURN_CREATE_EXCHANGE_QUERY, params)

    async def receive_return_line_item(self, **params: Any) -> dict[str, Any]:
        """接收指定退货明细并按参数回补库存。"""
        return await self._query('return_receive_line_item', RETURN_RECEIVE_LINE_ITEM_QUERY, params)

    async def update_return_status(self, **params: Any) -> dict[str, Any]:
        """更新退货单状态。"""
        return await self._query('return_update_status', RETURN_UPDATE_STATUS_QUERY, params)
