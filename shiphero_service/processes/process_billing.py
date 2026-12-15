from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    check_connection,
    load_query,
)


AD_HOC_CHARGES_QUERY = load_query("ad_hoc_charges")
BILL_QUERY = load_query("bill")
BILL_CHARGE_QUERY = load_query("bill_charge")
BILL_CHARGES_QUERY = load_query("bill_charges")
BILLING_PROFILE_QUERY = load_query("billing_profile")
BILLING_PROFILES_QUERY = load_query("billing_profiles")
BILLS_QUERY = load_query("bills")


FULFILLMENT_INVOICE_QUERY = load_query("fulfillment_invoice")


FULFILLMENT_INVOICES_QUERY = load_query("fulfillment_invoices")


BILL_ADD_AD_HOC_CHARGE_QUERY = load_query("bill_add_ad_hoc_charge")


BILL_CREATE_QUERY = load_query("bill_create")


BILL_DELETE_QUERY = load_query("bill_delete")


BILL_EXPORT_CREATE_QUERY = load_query("bill_export_create")


BILL_RECALCULATE_QUERY = load_query("bill_recalculate")


BILL_SUBMIT_QUERY = load_query("bill_submit")


BILL_UPDATE_QUERY = load_query("bill_update")


BILL_UPDATE_AD_HOC_CHARGE_QUERY = load_query("bill_update_ad_hoc_charge")


class BillingProcess(QueryProcess):
    async def list_ad_hoc_charges(self, **params: Any) -> dict[str, Any]:
        """按编号、客户、账单或日期查询一页临时费用。"""
        return await self._query('ad_hoc_charges', AD_HOC_CHARGES_QUERY, params)

    async def get_bill(self, **params: Any) -> dict[str, Any]:
        """按账单编号查询账单、分类汇总和导出记录。"""
        return await self._query('bill', BILL_QUERY, params)

    async def get_bill_charge(self, **params: Any) -> dict[str, Any]:
        """按费用编号查询单条账单费用。"""
        return await self._query("bill_charge", BILL_CHARGE_QUERY, params)

    async def list_bill_charges(self, **params: Any) -> dict[str, Any]:
        """按账单编号查询一页费用。"""
        return await self._query('bill_charges', BILL_CHARGES_QUERY, params)

    async def get_billing_profile(self, **params: Any) -> dict[str, Any]:
        """按公开编号查询费率卡和当前费率首页。"""
        return await self._query('billing_profile', BILLING_PROFILE_QUERY, params)

    async def list_billing_profiles(self, **params: Any) -> dict[str, Any]:
        """按客户、名称和归档状态查询费率卡首页。"""
        return await self._query('billing_profiles', BILLING_PROFILES_QUERY, params)

    async def list_bills(self, **params: Any) -> dict[str, Any]:
        """按日期、客户、状态及过期标志查询账单首页。"""
        return await self._query('bills', BILLS_QUERY, params)

    @staticmethod
    def _check_bill(node):
        """逐笔检查账单的分类汇总和导出分页。"""
        for key in ("totals", "bill_exports"):
            if node.get(key) is not None:
                check_connection(node[key])

    async def get_fulfillment_invoice(self, **params: Any) -> dict[str, Any]:
        """查询指定履约账单，仅转发本次明确提供的参数。"""
        return await self._query('fulfillment_invoice', FULFILLMENT_INVOICE_QUERY, params)

    async def list_fulfillment_invoices(self, **params: Any) -> dict[str, Any]:
        """查询履约账单列表，仅转发本次明确提供的参数。"""
        return await self._query('fulfillment_invoices', FULFILLMENT_INVOICES_QUERY, params)

    async def add_bill_ad_hoc_charge(self, **params: Any) -> dict[str, Any]:
        """为账单添加临时费用，仅转发本次明确提供的参数。"""
        return await self._query('bill_add_ad_hoc_charge', BILL_ADD_AD_HOC_CHARGE_QUERY, params)

    async def create_bill(self, **params: Any) -> dict[str, Any]:
        """创建账单，仅转发本次明确提供的参数。"""
        return await self._query('bill_create', BILL_CREATE_QUERY, params)

    async def delete_bill(self, **params: Any) -> dict[str, Any]:
        """删除账单，仅转发本次明确提供的参数。"""
        return await self._query('bill_delete', BILL_DELETE_QUERY, params)

    async def create_bill_export(self, **params: Any) -> dict[str, Any]:
        """创建账单导出任务，仅转发本次明确提供的参数。"""
        return await self._query('bill_export_create', BILL_EXPORT_CREATE_QUERY, params)

    async def recalculate_bill(self, **params: Any) -> dict[str, Any]:
        """重新计算账单费用，仅转发本次明确提供的参数。"""
        return await self._query('bill_recalculate', BILL_RECALCULATE_QUERY, params)

    async def submit_bill(self, **params: Any) -> dict[str, Any]:
        """提交账单，仅转发本次明确提供的参数。"""
        return await self._query('bill_submit', BILL_SUBMIT_QUERY, params)

    async def update_bill(self, **params: Any) -> dict[str, Any]:
        """更新账单信息，仅转发本次明确提供的参数。"""
        return await self._query('bill_update', BILL_UPDATE_QUERY, params)

    async def update_bill_ad_hoc_charge(self, **params: Any) -> dict[str, Any]:
        """更新账单临时费用，仅转发本次明确提供的参数。"""
        return await self._query('bill_update_ad_hoc_charge', BILL_UPDATE_AD_HOC_CHARGE_QUERY, params)
