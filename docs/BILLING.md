# 账户和计费查询

使用 [API.md](API.md) 中的 gRPC 客户端。下表中的路径从 RPC 应答开始，编号均使用 ShipHero Public API ID。

| RPC | 必填条件 | 返回路径 |
| --- | --- | --- |
| [GetAccount](https://developer.shiphero.com/schema/queries/account.html) | 无，使用令牌所属账户 | data.account.data |
| [ListAdHocCharges](https://developer.shiphero.com/schema/queries/ad-hoc-charges.html) | ids、bill_id、customer_account_id 或完整日期范围，至少选一项 | data.ad_hoc_charges.data.edges[].node |
| [GetBill](https://developer.shiphero.com/schema/queries/bill.html) | id 为账单编号 | data.bill.data |
| [GetBillCharge](https://developer.shiphero.com/schema/queries/bill-charge.html) | id 为费用编号 | data.bill_charge.data |
| [ListBillCharges](https://developer.shiphero.com/schema/queries/bill-charges.html) | bill_id 为账单编号 | data.bill_charges.data.edges[].node |

所有请求均支持 analyze=True，仅估算复杂度。成功时 request_id 和 complexity 位于查询根节点。先检查 code，失败时读取 msg 和顶层 request_id。金额及费率使用字符串，legacy_id 使用 int64。

账户返回客户首页、批次设置和仓库地址，不展开仓库商品。账单的 totals 和 bill_exports 分别返回首页。两项费用列表支持 sort、first、after、last、before，作用于 data。first 与 last 互斥，账单费用每页最多 100 条。日期使用 YYYY-MM-DD，包含首尾两天。

## Python 异步调用

将示例中的编号替换为实际编号。这里的 stub 是 ShipHeroRpcControllerStub 实例。

```python
from shiphero_service.grpc import shiphero_service_pb2 as pb


async def query_examples(stub, bill_id, charge_id):
    account = await stub.GetAccount(pb.GetAccountRequest())
    fees = await stub.ListAdHocCharges(pb.ListAdHocChargesRequest(
        date_from="2026-12-01", date_to="2026-12-07", first=20))
    bill = await stub.GetBill(pb.GetBillRequest(id=bill_id))
    charge = await stub.GetBillCharge(pb.GetBillChargeRequest(id=charge_id))
    result = await stub.ListBillCharges(pb.ListBillChargesRequest(bill_id=bill_id, first=20))
    if result.code:
        raise RuntimeError(result.msg)
    page = result.data.bill_charges.data
    if page.pageInfo.hasNextPage and page.pageInfo.endCursor:
        next_result = await stub.ListBillCharges(pb.ListBillChargesRequest(
            bill_id=bill_id, first=20, after=page.pageInfo.endCursor))
```
