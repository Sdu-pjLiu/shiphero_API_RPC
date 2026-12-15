from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
USER_UPDATE_QUERY = load_query("user_update")

USER_QUERY = load_query("user")
USERS_QUERY = load_query("users")
ACCOUNT_QUERY = load_query("account")
USER_QUOTA_QUERY = load_query("user_quota")
ME_QUERY = load_query("me")


class AccountProcess(QueryProcess):
    async def get_account(self, **params: Any) -> dict[str, Any]:
        """查询当前账户、客户和仓库信息。"""
        return await self._query('account', ACCOUNT_QUERY, params)

    async def get_me(self, **params: Any) -> dict[str, Any]:
        """查询当前认证用户及其账户和权限范围。"""
        return await self._query("me", ME_QUERY, params)

    async def get_user_quota(self) -> dict[str, Any]:
        """读取当前用户额度，根对象直接包含额度字段。"""
        return await self._query('user_quota', USER_QUOTA_QUERY, {})

    async def get_user(self, **params: Any) -> dict[str, Any]:
        """按用户编号或邮箱在指定客户账户上下文查询用户。"""
        return await self._query("user", USER_QUERY, params)

    async def list_users(self, **params: Any) -> dict[str, Any]:
        """按客户、名称、默认仓库及布尔状态查询用户当前页。"""
        return await self._query('users', USERS_QUERY, params)

    async def update_user(self, **params: Any) -> dict[str, Any]:
        """更新用户资料薪资与拣货默认配置。"""
        return await self._query('user_update', USER_UPDATE_QUERY, params)
