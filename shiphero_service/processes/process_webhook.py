from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
WEBHOOKS_QUERY = load_query("webhooks")
WEBHOOKS_CALL_LOGS_QUERY = load_query("webhooks_call_logs")
WEBHOOK_CREATE_QUERY = load_query("webhook_create")
WEBHOOK_DELETE_QUERY = load_query("webhook_delete")
WEBHOOK_DISABLE_QUERY = load_query("webhook_disable")
WEBHOOK_ENABLE_QUERY = load_query("webhook_enable")
WEBHOOK_UPDATE_URL_QUERY = load_query("webhook_update_url")


class WebhookProcess(QueryProcess):

    async def list_webhooks(self, **params: Any) -> dict[str, Any]:
        """按客户查询回调订阅首页。"""
        return await self._query('webhooks', WEBHOOKS_QUERY, params)

    async def list_webhooks_call_logs(self, **params: Any) -> dict[str, Any]:
        """按订阅和UTC时间范围查询回调日志。"""
        return await self._query("webhooks_call_logs", WEBHOOKS_CALL_LOGS_QUERY, params)

    async def create_webhook(self, **params: Any) -> dict[str, Any]:
        """注册回调订阅。"""
        return await self._query('webhook_create', WEBHOOK_CREATE_QUERY, params)

    async def delete_webhook(self, **params: Any) -> dict[str, Any]:
        """按名称删除回调订阅。"""
        return await self._query('webhook_delete', WEBHOOK_DELETE_QUERY, params)

    async def disable_webhook(self, **params: Any) -> dict[str, Any]:
        """按编号停用回调订阅。"""
        return await self._query('webhook_disable', WEBHOOK_DISABLE_QUERY, params)

    async def enable_webhook(self, **params: Any) -> dict[str, Any]:
        """按编号启用回调订阅。"""
        return await self._query('webhook_enable', WEBHOOK_ENABLE_QUERY, params)

    async def update_webhook_url(self, **params: Any) -> dict[str, Any]:
        """更新订阅回调地址。"""
        return await self._query('webhook_update_url', WEBHOOK_UPDATE_URL_QUERY, params)
