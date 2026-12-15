from shiphero_service.processes.process_query import QueryProcess, load_query

ACCOUNT_QUERY = load_query("account")


class AccountProcess(QueryProcess):
    def get_account(self, **params):
        """查询当前账户、客户和仓库信息。"""
        return self._query("account", ACCOUNT_QUERY, params, connections=("customers",))
