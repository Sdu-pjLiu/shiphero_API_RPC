from shiphero_service.processes.process_query import QueryProcess, load_query

AD_HOC_CHARGES_QUERY = load_query("ad_hoc_charges")
BILL_QUERY = load_query("bill")
BILL_CHARGE_QUERY = load_query("bill_charge")
BILL_CHARGES_QUERY = load_query("bill_charges")


class BillingProcess(QueryProcess):
    def list_ad_hoc_charges(self, **params):
        """按编号、客户、账单或日期查询一页临时费用。"""
        return self._query("ad_hoc_charges", AD_HOC_CHARGES_QUERY, params, paged=True)

    def get_bill(self, **params):
        """按账单编号查询账单、分类汇总和导出记录。"""
        return self._query("bill", BILL_QUERY, params, connections=("totals", "bill_exports"))

    def get_bill_charge(self, **params):
        """按费用编号查询单条账单费用。"""
        return self._query("bill_charge", BILL_CHARGE_QUERY, params)

    def list_bill_charges(self, **params):
        """按账单编号查询一页费用。"""
        return self._query("bill_charges", BILL_CHARGES_QUERY, params, paged=True)
