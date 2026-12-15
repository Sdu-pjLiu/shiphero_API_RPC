# ShipHero RPC 接口手册

已实现 213 个接口，含 78 个查询与 135 个写入。按业务模块查阅，或用 RPC 方法名、GraphQL 操作名搜索。每项均附 [Excel 索引](ShipHero_API.xlsx) 中的官方文档与示例，以及项目实际发送的独立 GraphQL 文件。

[调用约定](#调用约定) · [写入约定](#写入约定) · [全部接口](#全部接口) · [订单分页与错误处理](#订单补充说明) · [账户与计费组合调用](#账户与计费组合调用) · [Proto 定义](../shiphero_service/grpc/shiphero_service.proto)

[统一响应解析与失败转发](ERROR_HANDLING_DESIGN.md) 已接入全部 213 个 RPC：失败同样回复，异常处置由调用方负责。

## 调用约定

以下异步示例在已有的 Python 异步函数中执行。先创建客户端，再把单个调用放在连接上下文内。编号、日期、地址和商品编码均为示例值。写入操作会修改业务数据，请按需调用。

```python
import grpc
from shiphero_service.grpc import shiphero_service_pb2 as pb
from shiphero_service.grpc.shiphero_service_pb2_grpc import ShipHeroRpcControllerStub

async def get_quota():
    from google.protobuf.empty_pb2 import Empty
    async with grpc.aio.insecure_channel("127.0.0.1:23678", options=[("grpc.max_receive_message_length", 64 * 1024 * 1024)]) as channel:
        stub = ShipHeroRpcControllerStub(channel)
        response = await stub.GetUserQuota(Empty(), timeout=20)
        if response.code:
            raise RuntimeError(response.msg)
        return response.data.user_quota
```

先处理 gRPC 异常，再检查业务状态 `code` 和 `msg`。请求追踪读取 `data.request_id`。成功时按下文的消息路径读取字段，不需要反序列化 JSON。字段表中 `[]` 表示列表。下文展示请求字段与响应入口，完整嵌套字段见各节的静态语句和 Proto 定义。查询只返回所选页，游标和分页条件以各接口为准。支持 `analyze` 的查询可以只估算复杂度，此时业务数据可能缺省。

全部应答仅包含 `code / msg / data / count`，Proto 字段编号分别为 1、2、4、6；旧根编号 3、5 保留不用。请求编号位于 `data.request_id`，详情位于 `data.meta`。`count` 只复制主列表总数，未知或不适用时缺省，不能用当前页条数代替。`data.meta.errors[]` 返回多条错误、原始上游码、details/path/locations；`data.meta.warnings[]` 和 `data.meta.throttling` 保留权限警告及额度；`data.meta.raw_response` 返回实际 HTTP 状态、完整重复响应头和实体 bytes。成功和失败都保留原始响应，HTTP 尚未返回时该字段缺省。

参数校验失败也返回同类型应答，code=400、attempt_count=0；网络、HTTP 和 GraphQL 失败均返回可读取的失败参数，不以业务异常中断 RPC。仅 RPC 通道取消、断开、解码失败或超限等继续使用 gRPC 传输层结果。code=206 表示部分结果；强类型映射失败时原始实体仍在 `data.meta.raw_response.body`，具体处置由调用方负责。服务不自动重试或补偿。

服务端总时限默认 60 秒，HTTP 连接/池等待各 5 秒、读写各 15 秒；采用更短的客户端 deadline 并预留 0.25 秒用于应答。取消会关闭本地 HTTP 流，不能撤销已发送的写入。配置与完整状态表见[四字段应答与时限](RESPONSE_STANDARDIZATION.md)。

客户端应更新生成协议并配置 `grpc.max_receive_message_length`（默认服务端上限 64 MiB）。body 保留 Content-Encoding，body_decoded=false；`body_complete=false` 表示中途失败时仅接收到部分实体。完整字段、内容解码示例及边界见[失败转发说明](ERROR_HANDLING_DESIGN.md)。

GraphQL `BigInt` 使用 Protobuf `int64`，`Float` 使用 `double`。金额、Dimensions 中官方定义为 String 的数值保持字符串。2026-12-15 核对中将退货面单的 length、width、height、weight，以及批发订单输入 `wholesale_shipping_details.cost` 从 float32 调整为 double，调用方需同步更新生成的协议代码。后者同时影响 CreateWholesaleOrder、UpdateWholesaleOrder，共享输入消息的 cost 字段编号仍为 6。

## 写入约定

2026-12-16 早期按 Excel 行号完成剩余 55 个接口，当时按要求未运行测试。当前四字段应答与异步时限的验证结果见[最新记录](RESPONSE_STANDARDIZATION.md)；生产账户行为未联调。Query/Mutation 两个 node 分别为 GetNode/GetMutationNode，clear_tote 与 tote_clear 分别为 ClearTote/ClearToteContents。

只将请求中明确提供且校验通过的变量发送到 ShipHero。每个输入对象可通过 null_fields 指定本层字段为 null，empty_lists 指定本层列表为 []。省略字段表示不发送。空字符串、false 与零值原样保留。控制字段不发送给 ShipHero。不可同时给出值与置空标记。

写入会改变真实业务数据。测试使用本地 gRPC 和模拟 HTTP，不调用生产账户。超时后先核对业务状态，服务不自动重试。

## 全部接口

[账户](#账户) · [计费](#计费) · [批次](#批次) · [入库](#入库) · [库存](#库存) · [库位](#库位) · [订单](#订单) · [商品](#商品) · [采购](#采购) · [退换货](#退换货) · [发货](#发货) · [供应商](#供应商) · [仓库](#仓库) · [Webhook](#webhook) · [批发订单](#批发订单) · [工单](#工单) · [盘点](#盘点)

| Excel 行 | 模块 | 类型 | RPC | GraphQL | 用途 |
|---:|---|---|---|---|---|
| 2 | 账户 | Query | [GetAccount](#getaccount) | `account` | 查询账户信息 |
| 3 | 计费 | Query | [ListAdHocCharges](#listadhoccharges) | `ad_hoc_charges` | 查询临时费用记录 |
| 4 | 计费 | Query | [GetBill](#getbill) | `bill` | 查询指定账单 |
| 5 | 计费 | Query | [GetBillCharge](#getbillcharge) | `bill_charge` | 查询指定账单费用 |
| 6 | 计费 | Query | [ListBillCharges](#listbillcharges) | `bill_charges` | 查询账单费用列表 |
| 7 | 计费 | Query | [GetBillingProfile](#getbillingprofile) | `billing_profile` | 查询单个计费配置及费率 |
| 8 | 计费 | Query | [ListBillingProfiles](#listbillingprofiles) | `billing_profiles` | 查询计费配置列表 |
| 9 | 计费 | Query | [ListBills](#listbills) | `bills` | 查询账单列表 |
| 10 | 包装 | Query | [GetCarrierBox](#getcarrierbox) | `carrier_box` | 查询指定承运商包装箱 |
| 11 | 包装 | Query | [ListCarrierBoxes](#listcarrierboxes) | `carrier_boxes` | 查询承运商包装箱列表 |
| 12 | 包装 | Query | [GetCustomBox](#getcustombox) | `custom_box` | 查询指定自定义包装箱 |
| 13 | 包装 | Query | [ListCustomBoxes](#listcustomboxes) | `custom_boxes` | 查询自定义包装箱列表 |
| 14 | 盘点 | Query | [GetCycleCount](#getcyclecount) | `cycle_count` | 查询指定循环盘点任务 |
| 15 | 盘点 | Query | [ListCycleCounts](#listcyclecounts) | `cycle_counts` | 查询循环盘点任务列表 |
| 16 | 数据导出 | Query | [ListDataExports](#listdataexports) | `data_exports` | 查询数据导出任务及文件 |
| 17 | 批次 | Query | [ListExpirationLots](#listexpirationlots) | `expiration_lots` | 查询商品效期批次 |
| 18 | 计费 | Query | [GetFulfillmentInvoice](#getfulfillmentinvoice) | `fulfillment_invoice` | 查询指定履约账单 |
| 19 | 计费 | Query | [ListFulfillmentInvoices](#listfulfillmentinvoices) | `fulfillment_invoices` | 查询履约账单列表 |
| 20 | 入库 | Query | [GetInboundShipment](#getinboundshipment) | `inbound_shipment` | 查询指定入库货运单 |
| 21 | 入库 | Query | [ListInboundShipmentImages](#listinboundshipmentimages) | `inbound_shipment_images` | 查询入库货运单关联图片 |
| 22 | 入库 | Query | [GetInboundShipmentLocationSummary](#getinboundshipmentlocationsummary) | `inbound_shipment_location_summary` | 查询入库货物库位汇总 |
| 23 | 入库 | Query | [GetInboundShipmentSummary](#getinboundshipmentsummary) | `inbound_shipment_summary` | 查询入库货物及收货情况汇总 |
| 24 | 入库 | Query | [ListInboundShipments](#listinboundshipments) | `inbound_shipments` | 查询入库货运单列表 |
| 25 | 库存 | Query | [ListInventoryChanges](#listinventorychanges) | `inventory_changes` | 查询库存变动记录 |
| 26 | 库存 | Query | [GetInventorySnapshot](#getinventorysnapshot) | `inventory_snapshot` | 查询指定库存快照 |
| 27 | 库存 | Query | [ListInventorySnapshots](#listinventorysnapshots) | `inventory_snapshots` | 查询库存快照列表 |
| 28 | 库存 | Query | [ListInventorySyncItemsStatus](#listinventorysyncitemsstatus) | `inventory_sync_items_status` | 查询库存同步商品明细状态 |
| 29 | 库存 | Query | [GetInventorySyncStatus](#getinventorysyncstatus) | `inventory_sync_status` | 查询指定库存同步任务状态 |
| 30 | 库存 | Query | [ListInventorySyncStatuses](#listinventorysyncstatuses) | `inventory_sync_statuses` | 查询库存同步任务状态列表 |
| 31 | 库位 | Query | [ListItemLocations](#listitemlocations) | `item_locations` | 查询商品与库位关联信息 |
| 32 | 人员绩效 | Query | [ListLaborJobs](#listlaborjobs) | `labor_jobs` | 查询人工作业任务 |
| 33 | 人员绩效 | Query | [ListLaborUnits](#listlaborunits) | `labor_units` | 查询人工服务计量单位 |
| 34 | 人员绩效 | Query | [ListLaborWorkers](#listlaborworkers) | `labor_workers` | 查询仓库作业人员 |
| 35 | 数据导出 | Query | [GetLakeheroDataExport](#getlakeherodataexport) | `lakehero_data_export` | 查询LakeHero 数据导出信息 |
| 36 | LPN | Query | [ListLicensePlateNumbers](#listlicenseplatenumbers) | `license_plate_numbers` | 查询物流容器编号及关联信息 |
| 37 | 库位 | Query | [GetLocation](#getlocation) | `location` | 查询指定仓库库位 |
| 38 | 库位 | Query | [ListLocations](#listlocations) | `locations` | 查询仓库库位列表 |
| 39 | 账户 | Query | [GetMe](#getme) | `me` | 查询当前认证用户信息 |
| 40 | 订单 | Query | [ListMergeableOrders](#listmergeableorders) | `mergeable_orders` | 查询符合合并条件的订单 |
| 41 | 通用 | Query | [GetNode](#getnode) | `node` | 查询按全局 ID 获取节点对象 |
| 42 | 订单 | Query | [GetOrder](#getorder) | `order` | 查询指定订单详情 |
| 43 | 订单 | Query | [ListOrderHistory](#listorderhistory) | `order_history` | 查询订单历史操作记录 |
| 44 | 订单 | Query | [ListOrders](#listorders) | `orders` | 查询订单列表 |
| 45 | 人员绩效 | Query | [GetPackersPerformanceDashboard](#getpackersperformancedashboard) | `packers_performance_dashboard` | 查询打包人员绩效统计 |
| 46 | 人员绩效 | Query | [ListPacksPerDay](#listpacksperday) | `packs_per_day` | 查询每日打包数量 |
| 47 | 人员绩效 | Query | [GetPickersPerformanceDashboard](#getpickersperformancedashboard) | `pickers_performance_dashboard` | 查询拣货人员绩效统计 |
| 48 | 人员绩效 | Query | [ListPicksPerDay](#listpicksperday) | `picks_per_day` | 查询每日拣货数量 |
| 49 | 商品 | Query | [GetProduct](#getproduct) | `product` | 查询指定商品详情 |
| 50 | 商品 | Query | [ListProductProfiles](#listproductprofiles) | `product_profiles` | 查询商品配置档案 |
| 51 | 商品 | Query | [ListProductStores](#listproductstores) | `product_stores` | 查询商品与店铺关联信息 |
| 52 | 商品 | Query | [ListProducts](#listproducts) | `products` | 查询商品列表 |
| 53 | 采购 | Query | [GetPurchaseOrder](#getpurchaseorder) | `purchase_order` | 查询指定采购订单 |
| 54 | 采购 | Query | [ListPurchaseOrders](#listpurchaseorders) | `purchase_orders` | 查询采购订单列表 |
| 55 | 数据导出 | Query | [GetRecurringDataExport](#getrecurringdataexport) | `recurring_data_export` | 查询周期性数据导出信息 |
| 56 | 退换货 | Query | [GetReturn](#getreturn) | `return` | 查询指定退货单 |
| 57 | 退换货 | Query | [GetReturnExchange](#getreturnexchange) | `return_exchange` | 查询退货关联换货信息 |
| 58 | 退换货 | Query | [ListReturns](#listreturns) | `returns` | 查询退货单列表 |
| 59 | 发货 | Query | [GetShipment](#getshipment) | `shipment` | 查询指定发货记录 |
| 60 | 发货 | Query | [ListShipments](#listshipments) | `shipments` | 查询发货记录列表 |
| 61 | 运输容器 | Query | [GetShippingContainer](#getshippingcontainer) | `shipping_container` | 查询指定运输容器 |
| 62 | 运输容器 | Query | [ListShippingContainers](#listshippingcontainers) | `shipping_containers` | 查询运输容器列表 |
| 63 | 发货 | Query | [GetShippingPlan](#getshippingplan) | `shipping_plan` | 查询运输计划信息 |
| 64 | 周转箱 | Query | [GetTote](#gettote) | `tote` | 查询指定周转箱 |
| 65 | 周转箱 | Query | [ListToteHistory](#listtotehistory) | `tote_history` | 查询周转箱历史记录 |
| 66 | 周转箱 | Query | [ListTotes](#listtotes) | `totes` | 查询周转箱列表 |
| 67 | 账户 | Query | [GetUser](#getuser) | `user` | 查询指定用户 |
| 68 | 账户 | Query | [GetUserQuota](#getuserquota) | `user_quota` | 查询API 使用配额 |
| 69 | 账户 | Query | [ListUsers](#listusers) | `users` | 查询用户列表 |
| 70 | 通用 | Query | [GetUuid](#getuuid) | `uuid` | 查询旧版 ID 对应的全局标识 |
| 71 | 供应商 | Query | [ListVendors](#listvendors) | `vendors` | 查询供应商资料 |
| 72 | 仓库 | Query | [ListWarehouseProducts](#listwarehouseproducts) | `warehouse_products` | 查询仓库维度商品及库存信息 |
| 73 | Webhook | Query | [ListWebhooks](#listwebhooks) | `webhooks` | 查询事件回调配置列表 |
| 74 | Webhook | Query | [ListWebhooksCallLogs](#listwebhookscalllogs) | `webhooks_call_logs` | 查询事件回调调用日志 |
| 75 | 批发订单 | Query | [GetWholesaleOrder](#getwholesaleorder) | `wholesale_order` | 查询指定批发订单 |
| 76 | 批发订单 | Query | [ListWholesaleOrders](#listwholesaleorders) | `wholesale_orders` | 查询批发订单列表 |
| 77 | 批发订单 | Query | [ListWholesaleStagingLocationCandidates](#listwholesalestaginglocationcandidates) | `wholesale_staging_location_candidates` | 查询可用暂存库位候选 |
| 78 | 工单 | Query | [GetWorkOrder](#getworkorder) | `work_order` | 查询指定作业工单 |
| 79 | 工单 | Query | [ListWorkOrders](#listworkorders) | `work_orders` | 查询作业工单列表 |
| 80 | 组装商品 | Mutation | [AddAssemblyComponents](#addassemblycomponents) | `assembly_add_components` | 添加组装商品组件 |
| 81 | 组装商品 | Mutation | [ClearAssemblyComponents](#clearassemblycomponents) | `assembly_clear_components` | 清空组装商品组件 |
| 82 | 组装商品 | Mutation | [RemoveAssemblyComponents](#removeassemblycomponents) | `assembly_remove_components` | 移除指定组装组件 |
| 83 | 组装商品 | Mutation | [UpdateAssemblyComponents](#updateassemblycomponents) | `assembly_update_components` | 更新组装组件配置 |
| 84 | 计费 | Mutation | [AddBillAdHocCharge](#addbilladhoccharge) | `bill_add_ad_hoc_charge` | 为账单添加临时费用 |
| 85 | 计费 | Mutation | [CreateBill](#createbill) | `bill_create` | 创建账单 |
| 86 | 计费 | Mutation | [DeleteBill](#deletebill) | `bill_delete` | 删除账单 |
| 87 | 计费 | Mutation | [CreateBillExport](#createbillexport) | `bill_export_create` | 创建账单导出任务 |
| 88 | 计费 | Mutation | [RecalculateBill](#recalculatebill) | `bill_recalculate` | 重新计算账单费用 |
| 89 | 计费 | Mutation | [SubmitBill](#submitbill) | `bill_submit` | 提交账单 |
| 90 | 计费 | Mutation | [UpdateBill](#updatebill) | `bill_update` | 更新账单信息 |
| 91 | 计费 | Mutation | [UpdateBillAdHocCharge](#updatebilladhoccharge) | `bill_update_ad_hoc_charge` | 更新账单临时费用 |
| 92 | 包装 | Mutation | [UpdateCarrierBox](#updatecarrierbox) | `carrier_box_update` | 更新承运商包装箱配置 |
| 93 | 周转箱 | Mutation | [ClearTote](#cleartote) | `clear_tote` | 清空周转箱（与 tote_clear 功能相同） |
| 94 | 包装 | Mutation | [CreateCustomBox](#createcustombox) | `custom_box_create` | 创建自定义包装箱 |
| 95 | 包装 | Mutation | [DeleteCustomBox](#deletecustombox) | `custom_box_delete` | 删除自定义包装箱 |
| 96 | 包装 | Mutation | [UpdateCustomBox](#updatecustombox) | `custom_box_update` | 更新自定义包装箱规格 |
| 97 | 盘点 | Mutation | [CreateItemsCycleCount](#createitemscyclecount) | `cycle_count_items_create` | 按商品创建循环盘点任务 |
| 98 | 盘点 | Mutation | [CreateLocationsCycleCount](#createlocationscyclecount) | `cycle_count_locations_create` | 按库位创建循环盘点任务 |
| 99 | 盘点 | Mutation | [CreateRecountCycleCount](#createrecountcyclecount) | `cycle_count_recount_create` | 创建复盘任务 |
| 100 | 入库 | Mutation | [CreateInboundShipment](#createinboundshipment) | `inbound_shipment_create` | 创建入库货运单 |
| 101 | 入库 | Mutation | [DeleteInboundShipment](#deleteinboundshipment) | `inbound_shipment_delete` | 删除入库货运单 |
| 102 | 入库 | Mutation | [UpdateInboundShipment](#updateinboundshipment) | `inbound_shipment_update` | 更新入库货运单 |
| 103 | 库存 | Mutation | [AbortInventorySnapshot](#abortinventorysnapshot) | `inventory_abort_snapshot` | 中止库存快照任务 |
| 104 | 库存 | Mutation | [AddInventory](#addinventory) | `inventory_add` | 增加商品库存 |
| 105 | 库存 | Mutation | [GenerateInventorySnapshot](#generateinventorysnapshot) | `inventory_generate_snapshot` | 生成库存快照 |
| 106 | 库存 | Mutation | [RemoveInventory](#removeinventory) | `inventory_remove` | 从指定存储位置移除库存 |
| 107 | 库存 | Mutation | [ReplaceInventory](#replaceinventory) | `inventory_replace` | 将库存设置为目标数量 |
| 108 | 库存 | Mutation | [SubtractInventory](#subtractinventory) | `inventory_subtract` | 扣减商品库存 |
| 109 | 库存 | Mutation | [SyncInventory](#syncinventory) | `inventory_sync` | 提交库存同步任务 |
| 110 | 库存 | Mutation | [AbortInventorySync](#abortinventorysync) | `inventory_sync_abort` | 中止库存同步任务 |
| 111 | 库存 | Mutation | [TransferInventory](#transferinventory) | `inventory_transfer` | 在存储位置之间转移库存 |
| 112 | 库位 | Mutation | [DeleteItemLocations](#deleteitemlocations) | `item_location_delete` | 删除商品库位关联 |
| 113 | 组合商品 | Mutation | [BuildKit](#buildkit) | `kit_build` | 构建组合商品组件配置 |
| 114 | 组合商品 | Mutation | [ClearKit](#clearkit) | `kit_clear` | 清空组合商品组件 |
| 115 | 组合商品 | Mutation | [RemoveKitComponents](#removekitcomponents) | `kit_remove_components` | 移除指定组合组件 |
| 116 | LPN | Mutation | [CreateLicensePlateNumbers](#createlicenseplatenumbers) | `license_plate_numbers_create` | 创建物流容器编号 |
| 117 | LPN | Mutation | [MoveLicensePlateNumbers](#movelicenseplatenumbers) | `license_plate_numbers_move` | 移动 LPN 对应物流单元 |
| 118 | 库位 | Mutation | [BulkCreateLocations](#bulkcreatelocations) | `location_bulk_create` | 批量创建库位 |
| 119 | 库位 | Mutation | [CreateLocation](#createlocation) | `location_create` | 创建库位 |
| 120 | 库位 | Mutation | [DeleteLocation](#deletelocation) | `location_delete` | 删除库位 |
| 121 | 库位 | Mutation | [UpdateLocation](#updatelocation) | `location_update` | 更新库位 |
| 122 | 批次 | Mutation | [AssignLotToLocation](#assignlottolocation) | `lot_assign_to_location` | 将批次分配至库位 |
| 123 | 批次 | Mutation | [CreateLot](#createlot) | `lot_create` | 创建商品批次 |
| 124 | 批次 | Mutation | [DeleteLot](#deletelot) | `lot_delete` | 删除商品批次 |
| 125 | 批次 | Mutation | [UpdateLot](#updatelot) | `lot_update` | 更新商品批次 |
| 126 | 批次 | Mutation | [UpdateLots](#updatelots) | `lots_update` | 批量更新商品批次 |
| 127 | 通用 | Mutation | [GetMutationNode](#getmutationnode) | `node` | 按全局 ID 返回节点；不代表通用更新操作 |
| 128 | 订单 | Mutation | [AddOrderAttachment](#addorderattachment) | `order_add_attachment` | 添加订单附件 |
| 129 | 订单 | Mutation | [AddOrderHistoryEntry](#addorderhistoryentry) | `order_add_history_entry` | 添加订单历史记录 |
| 130 | 订单 | Mutation | [AddOrderLineItems](#addorderlineitems) | `order_add_line_items` | 添加订单商品明细 |
| 131 | 订单 | Mutation | [AddOrderTags](#addordertags) | `order_add_tags` | 添加订单标签 |
| 132 | 订单 | Mutation | [BulkAddOrderTags](#bulkaddordertags) | `order_bulk_add_tags` | 批量添加订单标签 |
| 133 | 订单 | Mutation | [BulkRemoveOrderTags](#bulkremoveordertags) | `order_bulk_remove_tags` | 批量移除订单标签 |
| 134 | 订单 | Mutation | [CancelOrder](#cancelorder) | `order_cancel` | 取消订单 |
| 135 | 订单 | Mutation | [ChangeOrderWarehouse](#changeorderwarehouse) | `order_change_warehouse` | 更换订单履约仓库 |
| 136 | 订单 | Mutation | [ClearOrderTags](#clearordertags) | `order_clear_tags` | 清除订单标签 |
| 137 | 订单 | Mutation | [CreateOrder](#createorder) | `order_create` | 创建订单 |
| 138 | 订单 | Mutation | [FulfillOrder](#fulfillorder) | `order_fulfill` | 执行订单履约 |
| 139 | 订单 | Mutation | [CreateOrderFulfillmentStatus](#createorderfulfillmentstatus) | `order_fulfillment_status_create` | 创建订单履约状态 |
| 140 | 订单 | Mutation | [MergeOrders](#mergeorders) | `order_merge` | 合并订单 |
| 141 | 订单 | Mutation | [RemoveOrderLineItems](#removeorderlineitems) | `order_remove_line_items` | 移除订单商品明细 |
| 142 | 订单 | Mutation | [SetOrderLineItemSku](#setorderlineitemsku) | `order_set_line_item_sku` | 设置订单明细 SKU |
| 143 | 订单 | Mutation | [UnmergeOrders](#unmergeorders) | `order_unmerge` | 解除订单合并 |
| 144 | 订单 | Mutation | [UpdateOrder](#updateorder) | `order_update` | 更新订单 |
| 145 | 订单 | Mutation | [UpdateOrderFulfillmentStatus](#updateorderfulfillmentstatus) | `order_update_fulfillment_status` | 更新订单履约状态 |
| 146 | 订单 | Mutation | [UpdateOrderHolds](#updateorderholds) | `order_update_holds` | 更新订单挂起条件 |
| 147 | 订单 | Mutation | [UpdateOrderLineItems](#updateorderlineitems) | `order_update_line_items` | 更新订单商品明细 |
| 148 | 订单 | Mutation | [UpdateOrderTags](#updateordertags) | `order_update_tags` | 更新订单标签 |
| 149 | 商品 | Mutation | [AddProductToWarehouse](#addproducttowarehouse) | `product_add_to_warehouse` | 将商品添加至仓库 |
| 150 | 商品 | Mutation | [CreateProduct](#createproduct) | `product_create` | 创建商品 |
| 151 | 商品 | Mutation | [DeleteProduct](#deleteproduct) | `product_delete` | 删除商品 |
| 152 | 商品 | Mutation | [DeleteProductImage](#deleteproductimage) | `product_delete_image` | 删除商品图片 |
| 153 | 商品 | Mutation | [UpdateProduct](#updateproduct) | `product_update` | 更新商品资料 |
| 154 | 采购 | Mutation | [AddPurchaseOrderAttachment](#addpurchaseorderattachment) | `purchase_order_add_attachment` | 添加采购单附件 |
| 155 | 采购 | Mutation | [CancelPurchaseOrder](#cancelpurchaseorder) | `purchase_order_cancel` | 取消采购单 |
| 156 | 采购 | Mutation | [ClosePurchaseOrder](#closepurchaseorder) | `purchase_order_close` | 关闭采购单 |
| 157 | 采购 | Mutation | [CreatePurchaseOrder](#createpurchaseorder) | `purchase_order_create` | 创建采购单 |
| 158 | 采购 | Mutation | [SetPurchaseOrderFulfillmentStatus](#setpurchaseorderfulfillmentstatus) | `purchase_order_set_fulfillment_status` | 设置采购履约状态 |
| 159 | 采购 | Mutation | [UpdatePurchaseOrder](#updatepurchaseorder) | `purchase_order_update` | 更新采购单 |
| 160 | 退换货 | Mutation | [AddReturnAttachment](#addreturnattachment) | `return_add_attachment` | 添加退货附件 |
| 161 | 退换货 | Mutation | [CreateReturn](#createreturn) | `return_create` | 创建退货单 |
| 162 | 退换货 | Mutation | [CreateReturnExchange](#createreturnexchange) | `return_create_exchange` | 创建换货业务 |
| 163 | 退换货 | Mutation | [ReceiveReturnLineItem](#receivereturnlineitem) | `return_receive_line_item` | 接收退货商品明细 |
| 164 | 退换货 | Mutation | [UpdateReturnStatus](#updatereturnstatus) | `return_update_status` | 更新退货状态 |
| 165 | 发货 | Mutation | [CreateShipment](#createshipment) | `shipment_create` | 创建发货记录 |
| 166 | 发货 | Mutation | [CreateShipmentShippingLabel](#createshipmentshippinglabel) | `shipment_create_shipping_label` | 创建发货物流面单 |
| 167 | 运输容器 | Mutation | [AddShippingLabelToContainer](#addshippinglabeltocontainer) | `shipping_container_add_shipping_label` | 为运输容器添加面单 |
| 168 | 运输容器 | Mutation | [CreateShippingContainers](#createshippingcontainers) | `shipping_container_create` | 创建运输容器 |
| 169 | 运输容器 | Mutation | [DeleteShippingContainers](#deleteshippingcontainers) | `shipping_container_delete` | 删除运输容器 |
| 170 | 运输容器 | Mutation | [PrintShippingContainerBarcodeLabels](#printshippingcontainerbarcodelabels) | `shipping_container_print_barcode_labels` | 打印运输容器条码标签 |
| 171 | 运输容器 | Mutation | [RemoveShippingLabelFromContainer](#removeshippinglabelfromcontainer) | `shipping_container_remove_shipping_label` | 移除运输容器关联面单 |
| 172 | 发货 | Mutation | [CreateShippingPlan](#createshippingplan) | `shipping_plan_create` | 创建运输计划 |
| 173 | 周转箱 | Mutation | [ClearToteContents](#cleartotecontents) | `tote_clear` | 清空周转箱 |
| 174 | 周转箱 | Mutation | [CreateTote](#createtote) | `tote_create` | 创建周转箱 |
| 175 | 周转箱 | Mutation | [DeleteTote](#deletetote) | `tote_delete` | 删除周转箱 |
| 176 | 周转箱 | Mutation | [TransferToteToLocation](#transfertotetolocation) | `tote_transfer_to_location` | 将周转箱库存转移至库位 |
| 177 | 周转箱 | Mutation | [UpdateTote](#updatetote) | `tote_update` | 更新周转箱 |
| 178 | 账户 | Mutation | [UpdateUser](#updateuser) | `user_update` | 更新用户信息 |
| 179 | 供应商 | Mutation | [AddVendorProduct](#addvendorproduct) | `vendor_add_product` | 建立供应商商品关联 |
| 180 | 供应商 | Mutation | [CreateVendor](#createvendor) | `vendor_create` | 创建供应商 |
| 181 | 供应商 | Mutation | [DeleteVendor](#deletevendor) | `vendor_delete` | 删除供应商 |
| 182 | 供应商 | Mutation | [RemoveVendorProduct](#removevendorproduct) | `vendor_remove_product` | 移除供应商商品关联 |
| 183 | 仓库 | Mutation | [CreateWarehouse](#createwarehouse) | `warehouse_create` | 创建仓库 |
| 184 | 仓库 | Mutation | [DeleteWarehouseProduct](#deletewarehouseproduct) | `warehouse_product_delete` | 删除仓库商品关联 |
| 185 | 仓库 | Mutation | [UpdateWarehouseProduct](#updatewarehouseproduct) | `warehouse_product_update` | 更新仓库商品属性 |
| 186 | 仓库 | Mutation | [CreateWarehouseProfile](#createwarehouseprofile) | `warehouse_profile_create` | 创建仓库配置档案 |
| 187 | Webhook | Mutation | [CreateWebhook](#createwebhook) | `webhook_create` | 创建事件订阅回调 |
| 188 | Webhook | Mutation | [DeleteWebhook](#deletewebhook) | `webhook_delete` | 删除事件订阅 |
| 189 | Webhook | Mutation | [DisableWebhook](#disablewebhook) | `webhook_disable` | 禁用事件回调 |
| 190 | Webhook | Mutation | [EnableWebhook](#enablewebhook) | `webhook_enable` | 启用事件回调 |
| 191 | Webhook | Mutation | [UpdateWebhookUrl](#updatewebhookurl) | `webhook_update_url` | 更新事件回调地址 |
| 192 | 批发订单 | Mutation | [AutoAllocateWholesaleOrderForPicking](#autoallocatewholesaleorderforpicking) | `wholesale_order_auto_allocate_for_picking` | 自动分配拣货库存 |
| 193 | 批发订单 | Mutation | [CreateWholesaleOrder](#createwholesaleorder) | `wholesale_order_create` | 创建批发订单 |
| 194 | 批发订单 | Mutation | [EditWholesaleOrderOutboundSchedule](#editwholesaleorderoutboundschedule) | `wholesale_order_edit_outbound_schedule` | 修改出库计划 |
| 195 | 批发订单 | Mutation | [FulfillWholesaleOrder](#fulfillwholesaleorder) | `wholesale_order_fulfill` | 执行批发订单履约 |
| 196 | 批发订单 | Mutation | [GenerateWholesaleOrderBolDocument](#generatewholesaleorderboldocument) | `wholesale_order_generate_bol_document` | 生成运输提单（BOL） |
| 197 | 批发订单 | Mutation | [GenerateWholesaleOrderLabels](#generatewholesaleorderlabels) | `wholesale_order_generate_labels` | 生成批发订单标签 |
| 198 | 批发订单 | Mutation | [ImportWholesaleOrderPackingLayout](#importwholesaleorderpackinglayout) | `wholesale_order_import_packing_layout` | 导入装箱布局 |
| 199 | 批发订单 | Mutation | [MarkWholesaleOrderAsPacked](#markwholesaleorderaspacked) | `wholesale_order_mark_as_packed` | 标记订单已打包 |
| 200 | 批发订单 | Mutation | [PrintWholesaleOrderLabels](#printwholesaleorderlabels) | `wholesale_order_print_labels` | 打印批发订单标签 |
| 201 | 批发订单 | Mutation | [PrintWholesaleOrderManualPickingSheet](#printwholesaleordermanualpickingsheet) | `wholesale_order_print_manual_picking_sheet` | 打印人工拣货单 |
| 202 | 批发订单 | Mutation | [PrintWholesaleOrderPackingList](#printwholesaleorderpackinglist) | `wholesale_order_print_packing_list` | 打印装箱清单 |
| 203 | 批发订单 | Mutation | [PrintWholesaleOrderPackingSlip](#printwholesaleorderpackingslip) | `wholesale_order_print_packing_slip` | 打印随货装箱单 |
| 204 | 批发订单 | Mutation | [TransferWholesaleOrderPicksToStaging](#transferwholesaleorderpickstostaging) | `wholesale_order_transfer_picks_to_staging` | 将已拣货物转入暂存区 |
| 205 | 批发订单 | Mutation | [UpdateWholesaleOrder](#updatewholesaleorder) | `wholesale_order_update` | 更新批发订单 |
| 206 | 批发订单 | Mutation | [UpdateWholesaleOrderPickingFlow](#updatewholesaleorderpickingflow) | `wholesale_order_update_picking_flow` | 更新拣货流程 |
| 207 | 批发订单 | Mutation | [UpdateWholesaleOrderStagingLocation](#updatewholesaleorderstaginglocation) | `wholesale_order_update_staging_location` | 更新暂存库位 |
| 208 | 批发订单 | Mutation | [SetWholesaleOrderReadyToPick](#setwholesaleorderreadytopick) | `wholesale_set_as_ready_to_pick` | 设置为待拣货状态 |
| 209 | 工单 | Mutation | [AddWorkOrderFees](#addworkorderfees) | `work_order_add_fees` | 添加工单费用 |
| 210 | 工单 | Mutation | [AutoAssignWorkOrderPickLocations](#autoassignworkorderpicklocations) | `work_order_auto_assign_pick_locations` | 自动分配工单拣货库位 |
| 211 | 工单 | Mutation | [CompleteWorkOrder](#completeworkorder) | `work_order_complete` | 完成工单 |
| 212 | 工单 | Mutation | [CreateWorkOrder](#createworkorder) | `work_order_create` | 创建作业工单 |
| 213 | 工单 | Mutation | [RemoveWorkOrderFees](#removeworkorderfees) | `work_order_remove_fees` | 移除工单费用 |
| 214 | 工单 | Mutation | [UpdateWorkOrderFees](#updateworkorderfees) | `work_order_update_fees` | 更新工单费用 |










































## 账户

### GetAccount

查询账户信息。Query · `account` · [API 文档](https://developer.shiphero.com/schema/queries/account.html) · [EXAMPLES](https://developer.shiphero.com/examples/#account) · [静态语句](../shiphero_service/queries/account.graphql) · [返回索引](#全部接口)

**请求**　`GetAccountRequest`　`analyze bool`、`warehouse_id string`

**响应**　`GetAccountResponse` → `data.account`　`request_id string`、`complexity int32`、`data AccountResponse`

```python
response = await stub.GetAccount(pb.GetAccountRequest())
if response.code == 0:
    result = response.data.account.data
```

### GetMe

查询当前认证用户信息。Query · `me` · [API 文档](https://developer.shiphero.com/schema/queries/me.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/me.html#query) · [静态语句](../shiphero_service/queries/me.graphql) · [返回索引](#全部接口)

**请求**　`GetMeRequest`　`analyze bool`

**响应**　`GetMeResponse` → `data.me`　`request_id string`、`complexity int32`、`data AuthenticatedUserResponse`

查询当前认证用户及其账户和权限范围。账户客户取前 10 条，仓库商品取前 2 条，保留分页信息。

```python
response = await stub.GetMe(pb.GetMeRequest(**{"analyze": False}))
if response.code == 0:
    result = response.data.me.data
```

### GetUserQuota

查询API 使用配额。Query · `user_quota` · [API 文档](https://developer.shiphero.com/schema/queries/user-quota.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/user-quota.html#query) · [静态语句](../shiphero_service/queries/user_quota.graphql) · [返回索引](#全部接口)

**请求**　`Empty`　无参数

**响应**　`GetUserQuotaResponse` → `data.user_quota`　`is_expired bool`、`expiration_date string`、`time_remaining string`、`credits_remaining int32`、`max_available int32`、`increment_rate int32`

[账户](#账户) · [计费](#计费) · [包装](#包装) · [盘点](#盘点) · [数据导出](#数据导出) · [批次](#批次) · [入库](#入库) · [库存](#库存) · [库位](#库位) · [人员绩效](#人员绩效) · [LPN](#lpn) · [订单](#订单) · [通用](#通用) · [商品](#商品) · [采购](#采购) · [退换货](#退换货) · [发货](#发货) · [运输容器](#运输容器) · [周转箱](#周转箱) · [供应商](#供应商) · [仓库](#仓库) · [Webhook](#webhook) · [批发订单](#批发订单) · [工单](#工单)

```python
from google.protobuf.empty_pb2 import Empty

response = await stub.GetUserQuota(Empty())
if response.code == 0:
    credits = response.data.user_quota.credits_remaining
```

### GetUser

查询指定用户。query · `user` · [API 文档](https://developer.shiphero.com/schema/queries/user.html) · [EXAMPLES](https://developer.shiphero.com/examples/#user) · [静态语句](../shiphero_service/queries/user.graphql)

可按 id 或 email 查询，customer_account_id 用于 3PL 客户上下文。官方保留参数 account_pin，但拒绝任何非 null 值，包括空字符串；请使用 id 或 email。普通用户响应不包含当前凭证的 scopes。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `customer_account_id` | `String` | 可省略，可为 null |
| `email` | `String` | 可省略，可为 null |
| `account_pin` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.user.data`。request_id、complexity 保留在 `data.user` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.GetUser(pb.GetUserRequest(email="user@example.com", analyze=False))
if response.code == 0:
    result = getattr(response.data, "user")
```


### ListUsers

查询用户列表。query · `users` · [API 文档](https://developer.shiphero.com/schema/queries/users.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/users.html#query) · [静态语句](../shiphero_service/queries/users.graphql)

按搜索词、默认仓库、启用状态及开发者状态筛选；false 必须显式保留。普通用户响应不包含当前凭证的 scopes。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `customer_account_id` | `String` | 可省略，可为 null |
| `search` | `String` | 可省略，可为 null |
| `default_warehouse_id` | `String` | 可省略，可为 null |
| `is_active` | `Boolean` | 可省略，可为 null |
| `is_developer` | `Boolean` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.users.data`。request_id、complexity 保留在 `data.users` 下。 当前 RPC 未暴露 first/after，返回上游默认大小的当前页；保留 pageInfo、edges[].cursor，不自动遍历所有页。

```python
response = await stub.ListUsers(pb.ListUsersRequest(is_active=False, is_developer=False, analyze=False))
if response.code == 0:
    result = getattr(response.data, "users")
```


### UpdateUser

更新用户信息。mutation · `user_update` · [API 文档](https://developer.shiphero.com/schema/mutations/user-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/user-update.html#mutation) · [静态语句](../shiphero_service/queries/user_update.graphql)

user_id 必填。hourly_rate 使用精确十进制字符串；default_picking_option 仅支持 mib、sib。可选资料区分省略、显式 null 和空字符串，响应为普通 User，不包含当前凭证 scopes。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateUserInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.user_id` | `String!` | 必填 |
| `data.email` | `String` | 可省略，可为 null |
| `data.first_name` | `String` | 可省略，可为 null |
| `data.last_name` | `String` | 可省略，可为 null |
| `data.payroll_id` | `String` | 可省略，可为 null |
| `data.hourly_rate` | `Decimal` | 可省略，可为 null |
| `data.default_warehouse_id` | `String` | 可省略，可为 null |
| `data.default_picking_option` | `String` | 可省略，可为 null |
| `data.default_order_status` | `String` | 可省略，可为 null |
| `data.default_pick_order_tag` | `String` | 可省略，可为 null |

响应入口：`data.user_update.user`。request_id、complexity 保留在 `data.user_update` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.UpdateUser(pb.UpdateUserRequest(**{'data': {'user_id': 'U', 'first_name': 'Ada', 'default_picking_option': 'mib'}}))
if response.code == 0:
    result = getattr(response.data, "user_update")
```


## 计费

### ListAdHocCharges

查询临时费用记录。Query · `ad_hoc_charges` · [API 文档](https://developer.shiphero.com/schema/queries/ad-hoc-charges.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/ad-hoc-charges.html#query) · [静态语句](../shiphero_service/queries/ad_hoc_charges.graphql) · [返回索引](#全部接口)

**请求**　`ListAdHocChargesRequest`　`ids string[]`、`bill_id string`、`customer_account_id string`、`date_from string`、`date_to string`、`sort string`、`before string`、`after string`、`first int32`、`last int32`、`analyze bool`

**响应**　`ListAdHocChargesResponse` → `data.ad_hoc_charges`　`request_id string`、`complexity int32`、`data AdHocChargePageResponse`

```python
response = await stub.ListAdHocCharges(pb.ListAdHocChargesRequest(date_from="2026-12-01", date_to="2026-12-07", first=20))
if response.code == 0:
    result = response.data.ad_hoc_charges.data
```

### GetBill

查询指定账单。Query · `bill` · [API 文档](https://developer.shiphero.com/schema/queries/bill.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/bill.html#query) · [静态语句](../shiphero_service/queries/bill.graphql) · [返回索引](#全部接口)

**请求**　`GetBillRequest`　`id string`、`analyze bool`

**响应**　`GetBillResponse` → `data.bill`　`request_id string`、`complexity int32`、`data BillResponse`

```python
response = await stub.GetBill(pb.GetBillRequest(id="BILL_ID"))
if response.code == 0:
    result = response.data.bill.data
```

### GetBillCharge

查询指定账单费用。Query · `bill_charge` · [API 文档](https://developer.shiphero.com/schema/queries/bill-charge.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/bill-charge.html#query) · [静态语句](../shiphero_service/queries/bill_charge.graphql) · [返回索引](#全部接口)

**请求**　`GetBillChargeRequest`　`id string`、`analyze bool`

**响应**　`GetBillChargeResponse` → `data.bill_charge`　`request_id string`、`complexity int32`、`data BillChargeResponse`

```python
response = await stub.GetBillCharge(pb.GetBillChargeRequest(id="CHARGE_ID"))
if response.code == 0:
    result = response.data.bill_charge.data
```

### ListBillCharges

查询账单费用列表。Query · `bill_charges` · [API 文档](https://developer.shiphero.com/schema/queries/bill-charges.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/bill-charges.html#query) · [静态语句](../shiphero_service/queries/bill_charges.graphql) · [返回索引](#全部接口)

**请求**　`ListBillChargesRequest`　`bill_id string`、`sort string`、`before string`、`after string`、`first int32`、`last int32`、`analyze bool`

**响应**　`ListBillChargesResponse` → `data.bill_charges`　`request_id string`、`complexity int32`、`data BillChargePageResponse`

```python
response = await stub.ListBillCharges(pb.ListBillChargesRequest(bill_id="BILL_ID", first=20))
if response.code == 0:
    result = response.data.bill_charges.data
```

### GetBillingProfile

查询单个计费配置及费率。Query · `billing_profile` · [API 文档](https://developer.shiphero.com/schema/queries/billing-profile.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/billing-profile.html#query) · [静态语句](../shiphero_service/queries/billing_profile.graphql) · [返回索引](#全部接口)

**请求**　`GetBillingProfileRequest`　`id string`、`analyze bool`

**响应**　`GetBillingProfileResponse` → `data.billing_profile`　`request_id string`、`complexity int32`、`data BillingProfileWithRatesResponse`

按公开编号查询费率卡和当前费率首页。rates 使用官方默认页大小，保留游标及 pageInfo，按官方示例返回各费率类型共有字段。

```python
response = await stub.GetBillingProfile(pb.GetBillingProfileRequest(**{"id": "QmlsbGluZ1Byb2ZpbGU6MTIzNA==", "analyze": False}))
if response.code == 0:
    result = response.data.billing_profile.data
```

### ListBillingProfiles

查询计费配置列表。Query · `billing_profiles` · [API 文档](https://developer.shiphero.com/schema/queries/billing-profiles.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/billing-profiles.html#query) · [静态语句](../shiphero_service/queries/billing_profiles.graphql) · [返回索引](#全部接口)

**请求**　`ListBillingProfilesRequest`　`customer_account_id string`、`name string`、`include_archived bool`、`analyze bool`

**响应**　`ListBillingProfilesResponse` → `data.billing_profiles`　`request_id string`、`complexity int32`、`data BillingProfileConnectionResponse`

按客户、名称和归档状态查询费率卡首页。使用官方默认页大小，返回游标与 pageInfo。费率明细仅单查提供。

```python
response = await stub.ListBillingProfiles(pb.ListBillingProfilesRequest(**{"name": "Standard", "include_archived": False}))
if response.code == 0:
    result = response.data.billing_profiles.data
```

### ListBills

查询账单列表。Query · `bills` · [API 文档](https://developer.shiphero.com/schema/queries/bills.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/bills.html#query) · [静态语句](../shiphero_service/queries/bills.graphql) · [返回索引](#全部接口)

**请求**　`ListBillsRequest`　`from_date string`、`to_date string`、`status string`、`customer_account_id string`、`out_of_date bool`、`analyze bool`

**响应**　`ListBillsResponse` → `data.bills`　`request_id string`、`complexity int32`、`data BillConnectionResponse`

按日期、客户、状态及过期标志查询账单首页。主列表、分类汇总和导出记录使用官方默认页大小，分别保留游标。

```python
response = await stub.ListBills(pb.ListBillsRequest(**{"from_date": "2026-01-01T00:00:00Z", "out_of_date": False}))
if response.code == 0:
    result = response.data.bills.data
```

### GetFulfillmentInvoice

查询指定履约账单。query · `fulfillment_invoice` · [API 文档](https://developer.shiphero.com/schema/queries/fulfillment-invoice.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/fulfillment-invoice.html#query) · [静态语句](../shiphero_service/queries/fulfillment_invoice.graphql)

使用履约发票公开编号查询，id 在官方 Schema 中为可选参数。保留 Stripe 发票状态、链接、下次扣款时间及金额，并完整返回发货、入库运输、退货运输、退货履约、仓储五组明细 Connection。各组分别保留 pageInfo、edges[].node 和 cursor，使用上游默认页大小，当前 RPC 不暴露这些嵌套页游标；不自动拉取全部费用明细。String 金额和 Decimal 金额均保持字符串，legacy_id 保持 int64。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.fulfillment_invoice.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetFulfillmentInvoice(ParseDict({'id': 'INVOICE', 'analyze': False}, pb.GetFulfillmentInvoiceRequest()))
if response.code == 0:
    result = response.data.fulfillment_invoice
```


### ListFulfillmentInvoices

查询履约账单列表。query · `fulfillment_invoices` · [API 文档](https://developer.shiphero.com/schema/queries/fulfillment-invoices.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/fulfillment-invoices.html#query) · [静态语句](../shiphero_service/queries/fulfillment_invoices.graphql)

按包含起止边界的 ISODateTime 时间范围查询履约发票，结束时间不能早于开始时间。主列表和每张发票的五组费用明细分别保留原有 Connection 层级及分页信息；本次 RPC 与官方操作页相同，不新增根级分页参数，返回各组默认大小的当前页。金额不转为浮点数，Stripe 字段保持原名。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.fulfillment_invoices.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListFulfillmentInvoices(ParseDict({'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListFulfillmentInvoicesRequest()))
if response.code == 0:
    result = response.data.fulfillment_invoices
```


### AddBillAdHocCharge

为账单添加临时费用。mutation · `bill_add_ad_hoc_charge` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-add-ad-hoc-charge.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-add-ad-hoc-charge.html#mutation) · [静态语句](../shiphero_service/queries/bill_add_ad_hoc_charge.graphql)

customer_account_id、name、description、occurred_at、labor_unit_id、unit_amount、rate 必填。warehouse_id 可用于消除多个仓库业务关系的歧义，bill_id 可将费用附加到现有账单。时间按 ISODateTime 校验，单位数与费率使用精确 Decimal 字符串，支持零值，拒绝非有限数；返回 charge，不在本服务内自行计算 amount。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AddBillAdHocChargeInput!` | 必填 |
| `data.customer_account_id` | `String!` | 必填 |
| `data.warehouse_id` | `String` | 可省略，可为 null |
| `data.name` | `String!` | 必填 |
| `data.description` | `String!` | 必填 |
| `data.occurred_at` | `ISODateTime!` | 必填 |
| `data.labor_unit_id` | `String!` | 必填 |
| `data.unit_amount` | `Decimal!` | 必填 |
| `data.rate` | `Decimal!` | 必填 |
| `data.bill_id` | `String` | 可省略，可为 null |

响应入口：`data.bill_add_ad_hoc_charge.charge`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.AddBillAdHocCharge(ParseDict({'data': {'customer_account_id': 'CUSTOMER', 'warehouse_id': 'W', 'name': 'Handling', 'description': 'Manual handling', 'occurred_at': '2026-12-15T00:00:00Z', 'labor_unit_id': 'UNIT', 'unit_amount': '0', 'rate': '1.234567890123456789'}}, pb.AddBillAdHocChargeRequest()))
if response.code == 0:
    result = response.data.bill_add_ad_hoc_charge
```


### CreateBill

创建账单。mutation · `bill_create` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-create.html#mutation) · [静态语句](../shiphero_service/queries/bill_create.graphql)

customer_account_id、start_date、end_date 必填，warehouse_id 可选，结束时间不能早于开始时间。返回账单、费用分类合计 Connection、导出记录 Connection 和计费周期；金额保持 Money/Decimal 字符串，out_of_date=false 原样保留。两个嵌套 Connection 分别保留当前默认页及 pageInfo、edges、cursor，不自动翻页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateBillInput!` | 必填 |
| `data.customer_account_id` | `String!` | 必填 |
| `data.start_date` | `ISODateTime!` | 必填 |
| `data.end_date` | `ISODateTime!` | 必填 |
| `data.warehouse_id` | `String` | 可省略，可为 null |

响应入口：`data.bill_create.bill`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateBill(ParseDict({'data': {'customer_account_id': 'CUSTOMER', 'start_date': '2026-12-01T00:00:00Z', 'end_date': '2026-12-15T23:59:59Z', 'warehouse_id': 'W'}}, pb.CreateBillRequest()))
if response.code == 0:
    result = response.data.bill_create
```


### DeleteBill

删除账单。mutation · `bill_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-delete.html#mutation) · [静态语句](../shiphero_service/queries/bill_delete.graphql)

id 必填，可通过 customer_account_id 指定客户上下文。仅执行官方账单删除操作；成功节点只有 request_id、complexity，不虚构 ok、bill 或 deleted_ids。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteBillInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.id` | `String!` | 必填 |

响应入口：`data.bill_delete.request_id`、`data.bill_delete.complexity`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.DeleteBill(ParseDict({'data': {'id': 'BILL'}}, pb.DeleteBillRequest()))
if response.code == 0:
    result = response.data.bill_delete
```


### CreateBillExport

创建账单导出任务。mutation · `bill_export_create` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-export-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-export-create.html#mutation) · [静态语句](../shiphero_service/queries/bill_export_create.graphql)

bill_id、file_types 必填；file_types 必须非空且逐项为 BillExportFileType，最多支持官方三种导出类型，重复类型由上游只请求一次。返回 bill_exports[]，保留每个导出任务的状态、文件类型、创建时间和 file_url；这是导出任务结果，不表示文件已生成，服务不下载文件。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateBillExportInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.bill_id` | `String!` | 必填 |
| `data.file_types` | `[BillExportFileType!]!` | 必填；CATEGORY_SUMMARY, COST_SUMMARY, CHARGES_LIST |

响应入口：`data.bill_export_create.bill_exports[]`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateBillExport(ParseDict({'data': {'bill_id': 'BILL', 'file_types': ['CATEGORY_SUMMARY', 'CHARGES_LIST']}}, pb.CreateBillExportRequest()))
if response.code == 0:
    result = response.data.bill_export_create
```


### RecalculateBill

重新计算账单费用。mutation · `bill_recalculate` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-recalculate.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-recalculate.html#mutation) · [静态语句](../shiphero_service/queries/bill_recalculate.graphql)

id 必填，可选 customer_account_id 用于客户上下文。由 ShipHero 重新计算账单，服务不实现费用计算；返回完整账单、分类合计、导出连接和计费周期，各嵌套分页保持原层级。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `RecalculateBillInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.id` | `String!` | 必填 |

响应入口：`data.bill_recalculate.bill`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.RecalculateBill(ParseDict({'data': {'id': 'BILL'}}, pb.RecalculateBillRequest()))
if response.code == 0:
    result = response.data.bill_recalculate
```


### SubmitBill

提交账单。mutation · `bill_submit` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-submit.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-submit.html#mutation) · [静态语句](../shiphero_service/queries/bill_submit.graphql)

id 必填。提交账单由上游执行状态和业务约束校验，成功根节点仅包含 request_id、complexity。超时不在此 RPC 内自动重试。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `SubmitBillInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.id` | `String!` | 必填 |

响应入口：`data.bill_submit.request_id`、`data.bill_submit.complexity`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.SubmitBill(ParseDict({'data': {'id': 'BILL'}}, pb.SubmitBillRequest()))
if response.code == 0:
    result = response.data.bill_submit
```


### UpdateBill

更新账单信息。mutation · `bill_update` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-update.html#mutation) · [静态语句](../shiphero_service/queries/bill_update.graphql)

id、status 必填。虽然 status 的 GraphQL 类型是 String!，官方输入说明限定 draft、paid、finalize，因此服务按这三种状态校验，不照抄网页 Variables 中与说明冲突的 pending。返回节点只有 request_id、complexity，没有 bill 或 ok。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateBillInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.id` | `String!` | 必填 |
| `data.status` | `String!` | 必填 |

响应入口：`data.bill_update.request_id`、`data.bill_update.complexity`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateBill(ParseDict({'data': {'id': 'BILL', 'status': 'draft'}}, pb.UpdateBillRequest()))
if response.code == 0:
    result = response.data.bill_update
```


### UpdateBillAdHocCharge

更新账单临时费用。mutation · `bill_update_ad_hoc_charge` · [API 文档](https://developer.shiphero.com/schema/mutations/bill-update-ad-hoc-charge.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/bill-update-ad-hoc-charge.html#mutation) · [静态语句](../shiphero_service/queries/bill_update_ad_hoc_charge.graphql)

adhoc_charge_id 必填，其余资料、发生时间、单位数和费率均可选。区分省略、显式 null 和空字符串；occurred_at 按 ISODateTime 校验，unit_amount、rate 使用精确 Decimal 字符串并保留零。返回更新后的 charge，不把客户账户上下文改名为 charge 本身的字段。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateBillAdHocChargeInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.adhoc_charge_id` | `String!` | 必填 |
| `data.name` | `String` | 可省略，可为 null |
| `data.description` | `String` | 可省略，可为 null |
| `data.occurred_at` | `ISODateTime` | 可省略，可为 null |
| `data.labor_unit_id` | `String` | 可省略，可为 null |
| `data.unit_amount` | `Decimal` | 可省略，可为 null |
| `data.rate` | `Decimal` | 可省略，可为 null |

响应入口：`data.bill_update_ad_hoc_charge.charge`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateBillAdHocCharge(ParseDict({'data': {'adhoc_charge_id': 'CHARGE', 'unit_amount': '0', 'rate': '1.234567890123456789', 'description': ''}}, pb.UpdateBillAdHocChargeRequest()))
if response.code == 0:
    result = response.data.bill_update_ad_hoc_charge
```


## 批次

### ListExpirationLots

查询商品效期批次。Query · `expiration_lots` · [API 文档](https://developer.shiphero.com/schema/queries/expiration-lots.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/expiration-lots.html#query) · [静态语句](../shiphero_service/queries/expiration_lots.graphql) · [返回索引](#全部接口)

**请求**　`ListExpirationLotsRequest`　`sku string`、`po_id string`、`analyze bool`

**响应**　`ListExpirationLotsResponse` → `data.expiration_lots`　`request_id string`、`complexity int32`、`data ExpirationLotConnectionResponse`

按SKU或采购单公开编号查询有效期批次首页。主查询使用默认页大小。嵌套连接各取前 2 条，保留分页信息。反向引用批次和采购单时限制展开深度。

```python
response = await stub.ListExpirationLots(pb.ListExpirationLotsRequest(**{"sku": "BLUE-TEE-M", "analyze": False}))
if response.code == 0:
    result = response.data.expiration_lots.data
```

### CreateLot

创建商品批次。Mutation · `lot_create` · [API 文档](https://developer.shiphero.com/schema/mutations/lot-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#lot-create) · [静态语句](../shiphero_service/queries/lot_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateLotRequest` → `CreateLotInputRequest`　`customer_account_id string`、`name string`、`sku string`、`expires_at string`、`is_active bool`

**固定必填字段**　`name`、`sku`。条件必填项见操作说明。

**响应**　`CreateLotResponse` → `data.lot_create`　`request_id string`、`complexity int32`、`lot LotWithPurchasesResponse`

按商品编码创建批次。[Lot Create 示例](https://developer.shiphero.com/examples/#lot-create)。到期时间使用 ISODateTime，关联分页各取前 2 条。

```python
response = await stub.CreateLot(pb.CreateLotRequest(**{"data": {"name": "Lot Nr.4", "sku": "1122334455", "is_active": False}}))
if response.code == 0:
    result = getattr(response.data, "lot_create")
```

### DeleteLot

删除商品批次。Mutation · `lot_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/lot-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/lot-delete.html#mutation) · [静态语句](../shiphero_service/queries/lot_delete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteLotRequest` → `DeleteLotInputRequest`　`lot_id string`

**固定必填字段**　`lot_id`。条件必填项见操作说明。

**响应**　`DeleteLotResponse` → `data.lot_delete`　`request_id string`、`complexity int32`、`lot LotWithPurchasesResponse`

按公开编号删除批次。

```python
response = await stub.DeleteLot(pb.DeleteLotRequest(**{"data": {"lot_id": "TG90OjEyMzQ="}}))
if response.code == 0:
    result = getattr(response.data, "lot_delete")
```

### UpdateLot

更新商品批次。Mutation · `lot_update` · [API 文档](https://developer.shiphero.com/schema/mutations/lot-update.html) · [EXAMPLES](https://developer.shiphero.com/examples/#lot-update) · [静态语句](../shiphero_service/queries/lot_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateLotRequest` → `UpdateLotInputRequest`　`lot_id string`、`name string`、`sku string`、`expires_at string`、`is_active bool`

**固定必填字段**　`lot_id`。条件必填项见操作说明。

**响应**　`UpdateLotResponse` → `data.lot_update`　`request_id string`、`complexity int32`、`lot LotWithPurchasesResponse`

按公开编号更新批次。[Lot Update 示例](https://developer.shiphero.com/examples/#lot-update)。上游接受 sku 参数但忽略其值，无法通过更新批次修改商品编码。

```python
response = await stub.UpdateLot(pb.UpdateLotRequest(**{"data": {"lot_id": "TG90OjEyMzQ=", "is_active": False}}))
if response.code == 0:
    result = getattr(response.data, "lot_update")
```

### UpdateLots

批量更新商品批次。Mutation · `lots_update` · [API 文档](https://developer.shiphero.com/schema/mutations/lots-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/lots-update.html#mutation) · [静态语句](../shiphero_service/queries/lots_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateLotsRequest` → `UpdateLotsInputRequest`　`lots_ids string[]`、`is_active bool`

**固定必填字段**　`lots_ids`。条件必填项见操作说明。

**响应**　`UpdateLotsResponse` → `data.lots_update`　`request_id string`、`complexity int32`、`ok bool`

批量更新批次启用状态。

```python
response = await stub.UpdateLots(pb.UpdateLotsRequest(**{"data": {"lots_ids": ["TG90OjEyMzQ="], "is_active": False}}))
if response.code == 0:
    result = getattr(response.data, "lots_update")
```

### AssignLotToLocation

将批次分配至库位。mutation · `lot_assign_to_location` · [API 文档](https://developer.shiphero.com/schema/mutations/lot-assign-to-location.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/lot-assign-to-location.html#mutation) · [静态语句](../shiphero_service/queries/lot_assign_to_location.graphql)

lot_id、location_id 必填，使用批次与库位的公开编号。返回 warehouse_product，保留商品库位、批次、LPN 等有限关联。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AssignLotToLocationInput!` | 必填 |
| `data.lot_id` | `String!` | 必填 |
| `data.location_id` | `String!` | 必填 |

响应入口：`data.lot_assign_to_location.warehouse_product`。request_id、complexity 保留在 `data.lot_assign_to_location` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.AssignLotToLocation(pb.AssignLotToLocationRequest(**{'data': {'lot_id': 'LOT', 'location_id': 'L'}}))
if response.code == 0:
    result = getattr(response.data, "lot_assign_to_location")
```


## 入库

### GetInboundShipment

查询指定入库货运单。Query · `inbound_shipment` · [API 文档](https://developer.shiphero.com/schema/queries/inbound-shipment.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inbound-shipment.html#query) · [静态语句](../shiphero_service/queries/inbound_shipment.graphql) · [返回索引](#全部接口)

**请求**　`GetInboundShipmentRequest`　`id string`、`analyze bool`

**响应**　`GetInboundShipmentResponse` → `data.inbound_shipment`　`request_id string`、`complexity int32`、`data InboundShipmentDetailResponse`

按公开编号查询入库货件及关联采购单。关联采购单及商品连接各取前 2 条并保留分页信息。

```python
response = await stub.GetInboundShipment(pb.GetInboundShipmentRequest(**{"id": "UmVjb3JkOjEyMzQ=", "analyze": False}))
if response.code == 0:
    result = response.data.inbound_shipment.data
```

### ListInboundShipmentImages

查询入库货运单关联图片。Query · `inbound_shipment_images` · [API 文档](https://developer.shiphero.com/schema/queries/inbound-shipment-images.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inbound-shipment-images.html#query) · [静态语句](../shiphero_service/queries/inbound_shipment_images.graphql) · [返回索引](#全部接口)

**请求**　`ListInboundShipmentImagesRequest`　`inbound_shipment_id string`、`analyze bool`

**响应**　`ListInboundShipmentImagesResponse` → `data.inbound_shipment_images`　`request_id string`、`complexity int32`、`data InboundShipmentImageResponse[]`

按入库货件编号查询图片列表。按 Schema 返回一维图片数组，无分页。官方响应占位符中的双层数组和 id 不属于该类型。

```python
response = await stub.ListInboundShipmentImages(pb.ListInboundShipmentImagesRequest(**{"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ="}))
if response.code == 0:
    result = response.data.inbound_shipment_images.data
```

### GetInboundShipmentLocationSummary

查询入库货物库位汇总。Query · `inbound_shipment_location_summary` · [API 文档](https://developer.shiphero.com/schema/queries/inbound-shipment-location-summary.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inbound-shipment-location-summary.html#query) · [静态语句](../shiphero_service/queries/inbound_shipment_location_summary.graphql) · [返回索引](#全部接口)

**请求**　`GetInboundShipmentLocationSummaryRequest`　`inbound_shipment_id string`、`analyze bool`、`owned_by_user bool`

**响应**　`GetInboundShipmentLocationSummaryResponse` → `data.inbound_shipment_location_summary`　`request_id string`、`complexity int32`、`data InboundShipmentLocationSummaryDataResponse`

按货件和归属筛选查询库位汇总。

```python
response = await stub.GetInboundShipmentLocationSummary(pb.GetInboundShipmentLocationSummaryRequest(**{"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ=", "owned_by_user": False}))
if response.code == 0:
    result = response.data.inbound_shipment_location_summary.data
```

### GetInboundShipmentSummary

查询入库货物及收货情况汇总。Query · `inbound_shipment_summary` · [API 文档](https://developer.shiphero.com/schema/queries/inbound-shipment-summary.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inbound-shipment-summary.html#query) · [静态语句](../shiphero_service/queries/inbound_shipment_summary.graphql) · [返回索引](#全部接口)

**请求**　`GetInboundShipmentSummaryRequest`　`inbound_shipment_id string`、`analyze bool`、`only_owned_by_user bool`、`only_boxes_non_palletized bool`、`filter_by_location_id string`、`lpn_id string`、`sort_by string[]`、`include_rejected bool`

**响应**　`GetInboundShipmentSummaryResponse` → `data.inbound_shipment_summary`　`request_id string`、`complexity int32`、`data InboundShipmentSummaryDataResponse`

按货件、容器及收货条件查询入库汇总。

```python
response = await stub.GetInboundShipmentSummary(pb.GetInboundShipmentSummaryRequest(**{"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ=", "sort_by": ["EXPECTED_DOCK_ASC"], "include_rejected": False}))
if response.code == 0:
    result = response.data.inbound_shipment_summary.data
```

### ListInboundShipments

查询入库货运单列表。Query · `inbound_shipments` · [API 文档](https://developer.shiphero.com/schema/queries/inbound-shipments.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inbound-shipments.html#query) · [静态语句](../shiphero_service/queries/inbound_shipments.graphql) · [返回索引](#全部接口)

**请求**　`ListInboundShipmentsRequest`　`customer_ids string[]`、`statuses string[]`、`warehouse_ids string[]`、`search_term string`、`dates_from string`、`dates_to string`、`estimated_truck_arrival_from string`、`estimated_truck_arrival_to string`、`status_updated_at_from string`、`status_updated_at_to string`、`require_fai bool`、`analyze bool`

**响应**　`ListInboundShipmentsResponse` → `data.inbound_shipments`　`request_id string`、`complexity int32`、`data InboundShipmentConnectionResponse`

按客户、仓库、状态和时间区间查询入库货件首页。主列表使用官方默认页大小，关联采购单和商品各取前 2 条，保留各自游标。

```python
response = await stub.ListInboundShipments(pb.ListInboundShipmentsRequest(**{"statuses": ["pending"], "warehouse_ids": ["W"], "require_fai": False}))
if response.code == 0:
    result = response.data.inbound_shipments.data
```

### CreateInboundShipment

创建入库货运单。Mutation · `inbound_shipment_create` · [API 文档](https://developer.shiphero.com/schema/mutations/inbound-shipment-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inbound-shipment-create.html#mutation) · [静态语句](../shiphero_service/queries/inbound_shipment_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateInboundShipmentRequest` → `CreateInboundShipmentInputRequest`　`customer_account_id string`、`warehouse_id string`、`purchase_order_ids string[]`、`vendor_id string`、`carrier string`、`pro_number string`、`bol_reference string`、`bol_url string`、`expected_dock string`、`dock_used string`、`container_number string`、`notes string`、`estimated_truck_arrival string`、`scheduled_at string`、`truck_arrived_at string`、`truck_unload_started_at string`、`truck_unload_finished_at string`、`truck_departure_at string`、`booking_contact_email string`、`booking_contact_name string`、`booking_contact_number string`、`container_size string`、`load_type string`、`shipment_type string`、`number_carton int32`、`pallets_quantity int32`、`people_for_unload int32`、`people_for_receiving int32`

**固定必填字段**　`warehouse_id`。条件必填项见操作说明。

**响应**　`CreateInboundShipmentResponse` → `data.inbound_shipment_create`　`request_id string`、`complexity int32`、`inbound_shipment InboundShipmentDetailResponse`

创建入库货件并返回关联采购单。

```python
response = await stub.CreateInboundShipment(pb.CreateInboundShipmentRequest(**{"data": {"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "notes": "", "number_carton": 0}}))
if response.code == 0:
    result = getattr(response.data, "inbound_shipment_create")
```

### DeleteInboundShipment

删除入库货运单。Mutation · `inbound_shipment_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/inbound-shipment-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inbound-shipment-delete.html#mutation) · [静态语句](../shiphero_service/queries/inbound_shipment_delete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteInboundShipmentRequest` → `DeleteInboundShipmentInputRequest`　`inbound_shipment_id string`

**固定必填字段**　`inbound_shipment_id`。条件必填项见操作说明。

**响应**　`DeleteInboundShipmentResponse` → `data.inbound_shipment_delete`　`request_id string`、`complexity int32`、`inbound_shipment InboundShipmentDetailResponse`

删除待到达或已到达的入库货件。

```python
response = await stub.DeleteInboundShipment(pb.DeleteInboundShipmentRequest(**{"data": {"inbound_shipment_id": "SW5ib3VuZFNoaXBtZW50OjEyMzQ="}}))
if response.code == 0:
    result = getattr(response.data, "inbound_shipment_delete")
```

### UpdateInboundShipment

更新入库货运单。Mutation · `inbound_shipment_update` · [API 文档](https://developer.shiphero.com/schema/mutations/inbound-shipment-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inbound-shipment-update.html#mutation) · [静态语句](../shiphero_service/queries/inbound_shipment_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateInboundShipmentRequest` → `UpdateInboundShipmentInputRequest`　`customer_account_id string`、`inbound_shipment_id string`、`warehouse_id string`、`purchase_orders_ids string[]`、`carrier string`、`estimated_truck_arrival string`、`booking_contact_email string`、`booking_contact_name string`、`booking_contact_number string`、`container_size string`、`load_type string`、`number_carton int32`、`pallets_quantity int32`、`pro_number string`、`shipment_type string`、`truck_arrived_at string`

**固定必填字段**　`inbound_shipment_id`、`warehouse_id`、`purchase_orders_ids`。条件必填项见操作说明。

**响应**　`UpdateInboundShipmentResponse` → `data.inbound_shipment_update`　`request_id string`、`complexity int32`、`inbound_shipment InboundShipmentDetailResponse`

更新入库货件的仓库、采购单和运输信息。

```python
response = await stub.UpdateInboundShipment(pb.UpdateInboundShipmentRequest(**{"data": {"inbound_shipment_id": "S", "warehouse_id": "W", "purchase_orders_ids": ["P"], "carrier": ""}}))
if response.code == 0:
    result = getattr(response.data, "inbound_shipment_update")
```

## 库存

### ListInventoryChanges

查询库存变动记录。Query · `inventory_changes` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-changes.html) · [EXAMPLES](https://developer.shiphero.com/examples/#inventory-changes) · [静态语句](../shiphero_service/queries/inventory_changes.graphql) · [返回索引](#全部接口)

**请求**　`ListInventoryChangesRequest`　`sku string`、`warehouse_id string`、`location_id string`、`location_name string`、`date_from string`、`date_to string`、`customer_account_id string`、`reason string`、`analyze bool`

**响应**　`ListInventoryChangesResponse` → `data.inventory_changes`　`request_id string`、`complexity int32`、`data InventoryChangeConnectionResponse`

按商品、仓库、库位和时间范围查询库存变更首页。按 [Inventory Changes 示例](https://developer.shiphero.com/examples/#inventory-changes) 取前 10 条，嵌套连接各取前 2 条。

```python
response = await stub.ListInventoryChanges(pb.ListInventoryChangesRequest(**{"sku": "1122334888"}))
if response.code == 0:
    result = response.data.inventory_changes.data
```

### GetInventorySnapshot

查询指定库存快照。Query · `inventory_snapshot` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-snapshot.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inventory-snapshot.html#query) · [静态语句](../shiphero_service/queries/inventory_snapshot.graphql) · [返回索引](#全部接口)

**请求**　`GetInventorySnapshotRequest`　`snapshot_id string`、`analyze bool`

**响应**　`GetInventorySnapshotResponse` → `data.inventory_snapshot`　`request_id string`、`complexity int32`、`data InventorySnapshotResponse`、`snapshot InventorySnapshotResponse`

按快照编号查询库存快照。保留 data 和 snapshot 两个平级对象。

```python
response = await stub.GetInventorySnapshot(pb.GetInventorySnapshotRequest(**{"snapshot_id": "SW52ZW50b3J5U25hcHNob3Q6MTIzNA=="}))
if response.code == 0:
    result = response.data.inventory_snapshot.data
```

### ListInventorySnapshots

查询库存快照列表。Query · `inventory_snapshots` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-snapshots.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inventory-snapshots.html#query) · [静态语句](../shiphero_service/queries/inventory_snapshots.graphql) · [返回索引](#全部接口)

**请求**　`ListInventorySnapshotsRequest`　`warehouse_id string`、`customer_account_id string`、`status string`、`analyze bool`

**响应**　`ListInventorySnapshotsResponse` → `data.inventory_snapshots`　`request_id string`、`complexity int32`、`data InventorySnapshotConnectionResponse`、`snapshots InventorySnapshotConnectionResponse`

按仓库、客户和状态查询库存快照首页。保留 data 和 snapshots 两个独立分页对象，使用默认页大小。

```python
response = await stub.ListInventorySnapshots(pb.ListInventorySnapshotsRequest(**{"status": "pending,processing"}))
if response.code == 0:
    result = response.data.inventory_snapshots.data
```

### AbortInventorySnapshot

中止库存快照任务。Mutation · `inventory_abort_snapshot` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-abort-snapshot.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-abort-snapshot.html#mutation) · [静态语句](../shiphero_service/queries/inventory_abort_snapshot.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AbortInventorySnapshotRequest` → `InventoryAbortSnapshotInputRequest`　`snapshot_id string`、`reason string`

**固定必填字段**　`snapshot_id`。条件必填项见操作说明。

**响应**　`AbortInventorySnapshotResponse` → `data.inventory_abort_snapshot`　`request_id string`、`complexity int32`、`snapshot InventorySnapshotResponse`

取消生成中的库存快照。

```python
response = await stub.AbortInventorySnapshot(pb.AbortInventorySnapshotRequest(**{"data": {"snapshot_id": "SW52ZW50b3J5U25hcHNob3Q6MTIzNA==", "reason": "cancel"}}))
if response.code == 0:
    result = getattr(response.data, "inventory_abort_snapshot")
```

### GenerateInventorySnapshot

生成库存快照。Mutation · `inventory_generate_snapshot` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-generate-snapshot.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-generate-snapshot.html#mutation) · [静态语句](../shiphero_service/queries/inventory_generate_snapshot.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`GenerateInventorySnapshotRequest` → `InventoryGenerateSnapshotInputRequest`　`customer_account_id string`、`warehouse_id string`、`notification_email string`、`post_url string`、`post_url_pre_check bool`、`new_format bool`、`updated_from string`、`has_inventory bool`

**响应**　`GenerateInventorySnapshotResponse` → `data.inventory_generate_snapshot`　`request_id string`、`complexity int32`、`snapshot InventorySnapshotResponse`

提交库存快照生成任务。

```python
response = await stub.GenerateInventorySnapshot(pb.GenerateInventorySnapshotRequest(**{"data": {"notification_email": "customer@example.com", "has_inventory": False}}))
if response.code == 0:
    result = getattr(response.data, "inventory_generate_snapshot")
```

### ListInventorySyncItemsStatus

查询库存同步商品明细状态。query · `inventory_sync_items_status` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-sync-items-status.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inventory-sync-items-status.html#query) · [静态语句](../shiphero_service/queries/inventory_sync_items_status.graphql)

id 必填，使用同步任务的公开编号，status 为可选明细状态过滤。返回 data.edges[].node 的行号、商品、数量、动作、状态和错误。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String!` | 必填 |
| `status` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.inventory_sync_items_status.data`。request_id、complexity 保留在 `data.inventory_sync_items_status` 下。 当前 RPC 未暴露 first/after，返回上游默认大小的当前页；保留 pageInfo、edges[].cursor，不自动遍历所有页。

```python
response = await stub.ListInventorySyncItemsStatus(pb.ListInventorySyncItemsStatusRequest(id="SYNC_ID", status="pending", analyze=False))
if response.code == 0:
    result = response.data.inventory_sync_items_status.data
```


### GetInventorySyncStatus

查询指定库存同步任务状态。query · `inventory_sync_status` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-sync-status.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inventory-sync-status.html#query) · [静态语句](../shiphero_service/queries/inventory_sync_status.graphql)

id 在官方 Schema 中为可选参数，可用任务公开编号定位，返回单个同步任务及成功、失败、已完成计数。analyze=true 时允许业务 data 缺省。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.inventory_sync_status.data`。request_id、complexity 保留在 `data.inventory_sync_status` 下。

```python
response = await stub.GetInventorySyncStatus(pb.GetInventorySyncStatusRequest(id="SYNC_ID", analyze=False))
if response.code == 0:
    result = response.data.inventory_sync_status.data
```


### ListInventorySyncStatuses

查询库存同步任务状态列表。query · `inventory_sync_statuses` · [API 文档](https://developer.shiphero.com/schema/queries/inventory-sync-statuses.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/inventory-sync-statuses.html#query) · [静态语句](../shiphero_service/queries/inventory_sync_statuses.graphql)

按仓库、客户和状态筛选任务，三个筛选条件均可省略；返回当前页任务及分页信息。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `customer_account_id` | `String` | 可省略，可为 null |
| `status` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.inventory_sync_statuses.data`。request_id、complexity 保留在 `data.inventory_sync_statuses` 下。 当前 RPC 未暴露 first/after，返回上游默认大小的当前页；保留 pageInfo、edges[].cursor，不自动遍历所有页。

```python
response = await stub.ListInventorySyncStatuses(pb.ListInventorySyncStatusesRequest(warehouse_id="WAREHOUSE_ID", status="pending", analyze=False))
if response.code == 0:
    result = response.data.inventory_sync_statuses.data
```


### AddInventory

增加商品库存。mutation · `inventory_add` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-add.html) · [EXAMPLES](https://developer.shiphero.com/examples/#inventory) · [静态语句](../shiphero_service/queries/inventory_add.graphql)

sku、warehouse_id、quantity 必填，另须提供 location_id 或 lpn_id。quantity=0 原样发送；本服务不计算库存结果，返回变更后的仓库商品及有限关联。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateInventoryInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.reason` | `String` | 可省略，可为 null |
| `data.location_id` | `String` | 可省略，可为 null |
| `data.lpn_id` | `String` | 可省略，可为 null |

响应入口：`data.inventory_add.warehouse_product`。request_id、complexity 保留在 `data.inventory_add` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.AddInventory(pb.AddInventoryRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}))
if response.code == 0:
    result = getattr(response.data, "inventory_add")
```


### RemoveInventory

从指定存储位置移除库存。mutation · `inventory_remove` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-remove.html) · [EXAMPLES](https://developer.shiphero.com/examples/#inventory) · [静态语句](../shiphero_service/queries/inventory_remove.graphql)

sku、warehouse_id、quantity 必填，另须提供 location_id 或 lpn_id；原样执行官方库存移除动作，返回更新后的仓库商品。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateInventoryInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.reason` | `String` | 可省略，可为 null |
| `data.location_id` | `String` | 可省略，可为 null |
| `data.lpn_id` | `String` | 可省略，可为 null |

响应入口：`data.inventory_remove.warehouse_product`。request_id、complexity 保留在 `data.inventory_remove` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.RemoveInventory(pb.RemoveInventoryRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}))
if response.code == 0:
    result = getattr(response.data, "inventory_remove")
```


### ReplaceInventory

将库存设置为目标数量。mutation · `inventory_replace` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-replace.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-replace.html#mutation) · [静态语句](../shiphero_service/queries/inventory_replace.graphql)

使用 quantity 替换目标库存，sku、warehouse_id 必填，另须 location_id 或 lpn_id。includes_non_sellable 是可选布尔参数，false 与省略不同。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `ReplaceInventoryInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.reason` | `String` | 可省略，可为 null |
| `data.location_id` | `String` | 可省略，可为 null |
| `data.lpn_id` | `String` | 可省略，可为 null |
| `data.includes_non_sellable` | `Boolean` | 可省略，可为 null |

响应入口：`data.inventory_replace.warehouse_product`。request_id、complexity 保留在 `data.inventory_replace` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.ReplaceInventory(pb.ReplaceInventoryRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': '', 'includes_non_sellable': False}}))
if response.code == 0:
    result = getattr(response.data, "inventory_replace")
```


### SubtractInventory

扣减商品库存。mutation · `inventory_subtract` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-subtract.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-subtract.html#mutation) · [静态语句](../shiphero_service/queries/inventory_subtract.graphql)

按官方扣减动作执行，sku、warehouse_id、quantity 必填，另须 location_id 或 lpn_id；零值不会在组装变量时丢失。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateInventoryInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.reason` | `String` | 可省略，可为 null |
| `data.location_id` | `String` | 可省略，可为 null |
| `data.lpn_id` | `String` | 可省略，可为 null |

响应入口：`data.inventory_subtract.warehouse_product`。request_id、complexity 保留在 `data.inventory_subtract` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.SubtractInventory(pb.SubtractInventoryRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_id': 'L', 'reason': ''}}))
if response.code == 0:
    result = getattr(response.data, "inventory_subtract")
```


### SyncInventory

提交库存同步任务。mutation · `inventory_sync` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-sync.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-sync.html#mutation) · [静态语句](../shiphero_service/queries/inventory_sync.graphql)

url、warehouse_id 必填。url 指向符合 ShipHero 格式的库存文件；此调用提交异步同步任务，返回 sync_id 后使用库存同步状态接口检查结果。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `InventorySyncInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.url` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |

响应入口：`data.inventory_sync.sync_id`。request_id、complexity 保留在 `data.inventory_sync` 下。

```python
response = await stub.SyncInventory(pb.SyncInventoryRequest(**{'data': {'url': 'https://example.com/inventory.csv', 'warehouse_id': 'W'}}))
if response.code == 0:
    result = getattr(response.data, "inventory_sync")
```


### AbortInventorySync

中止库存同步任务。mutation · `inventory_sync_abort` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-sync-abort.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-sync-abort.html#mutation) · [静态语句](../shiphero_service/queries/inventory_sync_abort.graphql)

sync_id 必填，reason 可省略、显式 null 或空字符串；中止结果与业务阶段由上游决定。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AbortInventorySyncInput!` | 必填 |
| `data.sync_id` | `String!` | 必填 |
| `data.reason` | `String` | 可省略，可为 null |

响应入口：`data.inventory_sync_abort.sync`。request_id、complexity 保留在 `data.inventory_sync_abort` 下。

```python
response = await stub.AbortInventorySync(pb.AbortInventorySyncRequest(**{'data': {'sync_id': 'SYNC', 'reason': ''}}))
if response.code == 0:
    result = getattr(response.data, "inventory_sync_abort")
```


### TransferInventory

在存储位置之间转移库存。mutation · `inventory_transfer` · [API 文档](https://developer.shiphero.com/schema/mutations/inventory-transfer.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/inventory-transfer.html#mutation) · [静态语句](../shiphero_service/queries/inventory_transfer.graphql)

sku、warehouse_id、quantity 必填。来源须提供 location_from_id 或 lpn_from_id；目标须提供 location_to_id 或 lpn_to_id。转移限同一仓库，返回官方 ok；false 必须与成功消息一起原样读取。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `TransferInventoryInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.location_from_id` | `String` | 可省略，可为 null |
| `data.location_to_id` | `String` | 可省略，可为 null |
| `data.reason` | `String` | 可省略，可为 null |
| `data.lpn_from_id` | `String` | 可省略，可为 null |
| `data.lpn_to_id` | `String` | 可省略，可为 null |

响应入口：`data.inventory_transfer.ok`。request_id、complexity 保留在 `data.inventory_transfer` 下。

```python
response = await stub.TransferInventory(pb.TransferInventoryRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W', 'quantity': 0, 'location_from_id': 'A', 'lpn_to_id': 'LPN'}}))
if response.code == 0:
    result = getattr(response.data, "inventory_transfer")
```


### DeleteItemLocations

删除商品库位关联。mutation · `item_location_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/item-location-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/item-location-delete.html#mutation) · [静态语句](../shiphero_service/queries/item_location_delete.graphql)

ids 为必填商品库位关联编号数组。官方要求待删除关联的库存数量为 0，服务不预先查询库存；返回 ok、deleted_ids，并保留 false 与空数组。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteItemLocationInput!` | 必填 |
| `data.ids` | `[String]!` | 必填 |

响应入口：`data.item_location_delete.ok`、`data.item_location_delete.deleted_ids[]`。request_id、complexity 保留在 `data.item_location_delete` 下。

```python
response = await stub.DeleteItemLocations(pb.DeleteItemLocationsRequest(**{'data': {'ids': ['IL1', 'IL2']}}))
if response.code == 0:
    result = getattr(response.data, "item_location_delete")
```


## 库位

### ListItemLocations

查询商品与库位关联信息。Query · `item_locations` · [API 文档](https://developer.shiphero.com/schema/queries/item-locations.html) · [EXAMPLES](https://developer.shiphero.com/examples/#item-locations) · [静态语句](../shiphero_service/queries/item_locations.graphql) · [返回索引](#全部接口)

**请求**　`ListItemLocationsRequest`　`warehouse_id string`、`sku string[]`、`customer_account_id string`、`location_name string[]`、`location_name_prefix string`、`has_inventory bool`、`location_type_id string[]`、`pickable bool`、`sellable bool`、`created_from string`、`created_to string`、`updated_from string`、`updated_to string`、`analyze bool`

**响应**　`ListItemLocationsResponse` → `data.item_locations`　`request_id string`、`complexity int32`、`data InventoryItemLocationConnectionResponse`

根据商品和库位筛选库存关联记录首页。按 [Item Locations 示例](https://developer.shiphero.com/examples/#item-locations) 取前 50 条，关联分页各取前 2 条，反向引用保留有限层级。

```python
response = await stub.ListItemLocations(pb.ListItemLocationsRequest(**{"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "sku": ["MY-SKU-001"], "pickable": False}))
if response.code == 0:
    result = response.data.item_locations.data
```

### GetLocation

查询指定仓库库位。Query · `location` · [API 文档](https://developer.shiphero.com/schema/queries/location.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/location.html#query) · [静态语句](../shiphero_service/queries/location.graphql) · [返回索引](#全部接口)

**请求**　`GetLocationRequest`　`id string`、`name string`、`analyze bool`

**响应**　`GetLocationResponse` → `data.location`　`request_id string`、`complexity int32`、`data DetailedLocationResponse`

按公开编号或名称查询库位。关联商品、批次和采购单各取前 2 条，保留游标，循环引用限制深度。

```python
response = await stub.GetLocation(pb.GetLocationRequest(**{"name": "A01-01-01"}))
if response.code == 0:
    result = response.data.location.data
```

### ListLocations

查询仓库库位列表。Query · `locations` · [API 文档](https://developer.shiphero.com/schema/queries/locations.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/locations.html#query) · [静态语句](../shiphero_service/queries/locations.graphql) · [返回索引](#全部接口)

**请求**　`ListLocationsRequest`　`ids string[]`、`warehouse_id string`、`sku string`、`name string`、`pickable bool`、`sellable bool`、`location_type_id string`、`analyze bool`

**响应**　`ListLocationsResponse` → `data.locations`　`request_id string`、`complexity int32`、`data DetailedLocationConnectionResponse`

按库位编号、仓库、商品、名称、类型及可用状态查询库位首页。主列表默认页大小，关联分页各取前 2 条。

```python
response = await stub.ListLocations(pb.ListLocationsRequest(**{"ids": ["TG9jYXRpb246MTIzNA=="], "sellable": False}))
if response.code == 0:
    result = response.data.locations.data
```

### CreateLocation

创建库位。mutation · `location_create` · [API 文档](https://developer.shiphero.com/schema/mutations/location-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/location-create.html#mutation) · [静态语句](../shiphero_service/queries/location_create.graphql)

warehouse_id、name、zone 必填。pickable、sellable、staging、is_cart 等字段省略时由上游采用默认值；显式 false 不会被默认值覆盖。dimensions 保持官方字符串类型。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateLocationInput!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.name` | `String!` | 必填 |
| `data.zone` | `String!` | 必填 |
| `data.location_type_id` | `String` | 可省略，可为 null |
| `data.pickable` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.sellable` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.staging` | `Boolean` | 可省略，可为 null；上游默认 false |
| `data.is_cart` | `Boolean` | 可省略，可为 null；上游默认 false |
| `data.pick_priority` | `Int` | 可省略，可为 null |
| `data.dimensions` | `DimensionsInput` | 可省略，可为 null |
| `data.dimensions.weight` | `String` | 可省略，可为 null |
| `data.dimensions.height` | `String` | 可省略，可为 null |
| `data.dimensions.width` | `String` | 可省略，可为 null |
| `data.dimensions.length` | `String` | 可省略，可为 null |
| `data.temperature` | `String` | 可省略，可为 null |

响应入口：`data.location_create.location`。request_id、complexity 保留在 `data.location_create` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.CreateLocation(pb.CreateLocationRequest(**{'data': {'warehouse_id': 'W', 'name': 'A-1', 'zone': 'A', 'pickable': False, 'sellable': False, 'staging': False, 'is_cart': False, 'pick_priority': 0, 'dimensions': {'weight': '1.2345678901234567'}}}))
if response.code == 0:
    result = getattr(response.data, "location_create")
```


### DeleteLocation

删除库位。mutation · `location_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/location-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/location-delete.html#mutation) · [静态语句](../shiphero_service/queries/location_delete.graphql)

location_id 必填。官方要求库位不再存放商品；此服务提交删除，不自行迁移库存或查询并清空库位。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteLocationInput!` | 必填 |
| `data.location_id` | `String!` | 必填 |

响应入口：`data.location_delete.request_id`、`data.location_delete.complexity`（官方无业务返回字段）。request_id、complexity 保留在 `data.location_delete` 下。

```python
response = await stub.DeleteLocation(pb.DeleteLocationRequest(**{'data': {'location_id': 'L'}}))
if response.code == 0:
    result = getattr(response.data, "location_delete")
```


### UpdateLocation

更新库位。mutation · `location_update` · [API 文档](https://developer.shiphero.com/schema/mutations/location-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/location-update.html#mutation) · [静态语句](../shiphero_service/queries/location_update.graphql)

location_id 必填，仅接受官方更新类型中的 zone、location_type_id、pickable、sellable、is_cart、pick_priority、dimensions、temperature；不能借此更新名称、仓库或 staging 标志。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateLocationInput!` | 必填 |
| `data.location_id` | `String!` | 必填 |
| `data.zone` | `String` | 可省略，可为 null |
| `data.location_type_id` | `String` | 可省略，可为 null |
| `data.pickable` | `Boolean` | 可省略，可为 null |
| `data.sellable` | `Boolean` | 可省略，可为 null |
| `data.is_cart` | `Boolean` | 可省略，可为 null |
| `data.pick_priority` | `Int` | 可省略，可为 null |
| `data.dimensions` | `DimensionsInput` | 可省略，可为 null |
| `data.dimensions.weight` | `String` | 可省略，可为 null |
| `data.dimensions.height` | `String` | 可省略，可为 null |
| `data.dimensions.width` | `String` | 可省略，可为 null |
| `data.dimensions.length` | `String` | 可省略，可为 null |
| `data.temperature` | `String` | 可省略，可为 null |

响应入口：`data.location_update.location`。request_id、complexity 保留在 `data.location_update` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.UpdateLocation(pb.UpdateLocationRequest(**{'data': {'location_id': 'L', 'zone': '', 'pickable': False, 'sellable': False, 'is_cart': False, 'pick_priority': 0, 'dimensions': {'weight': '1.2345678901234567'}}}))
if response.code == 0:
    result = getattr(response.data, "location_update")
```


### BulkCreateLocations

批量创建库位。mutation · `location_bulk_create` · [API 文档](https://developer.shiphero.com/schema/mutations/location-bulk-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/location-bulk-create.html#mutation) · [静态语句](../shiphero_service/queries/location_bulk_create.graphql)

warehouse_id 必填。names 与 segments 必须二选一；location_type_id 与 location_type 最多提供一项。names 为 1–1300 个唯一非空名称；每个 segment 的 literal、values、from/to 三种方式互斥，区间须成对且步长非零，组合数量限制 1–1300。from 为官方字段原名，Python Serializer 用 locals()["from"] 保留，客户端可直接 ParseDict。命名展开、实际创建及已有名称跳过由上游执行，返回 created_count、skipped_count、skipped_names。官方 Variables 同时填写互斥参数且夹杂示例说明文本，不可直接执行；手册采用 Schema 合法请求。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateLocationsBulkInput!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.zone` | `String` | 可省略，可为 null |
| `data.location_type_id` | `String` | 可省略，可为 null |
| `data.location_type` | `String` | 可省略，可为 null |
| `data.segments` | `[LocationNameSegmentInput]` | 可省略，可为 null |
| `data.segments[].literal` | `String` | 可省略，可为 null |
| `data.segments[].values` | `[String]` | 可省略，可为 null |
| `data.segments[].from` | `Int` | 可省略，可为 null |
| `data.segments[].to` | `Int` | 可省略，可为 null |
| `data.segments[].step` | `Int` | 可省略，可为 null；上游默认 1 |
| `data.segments[].padding` | `Int` | 可省略，可为 null；上游默认 1 |
| `data.names` | `[String]` | 可省略，可为 null |
| `data.separator` | `String` | 可省略，可为 null；上游默认 "-" |
| `data.pickable` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.sellable` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.staging` | `Boolean` | 可省略，可为 null；上游默认 false |
| `data.is_cart` | `Boolean` | 可省略，可为 null；上游默认 false |
| `data.pick_priority` | `Int` | 可省略，可为 null |
| `data.dimensions` | `DimensionsInput` | 可省略，可为 null |
| `data.dimensions.weight` | `String` | 可省略，可为 null |
| `data.dimensions.height` | `String` | 可省略，可为 null |
| `data.dimensions.width` | `String` | 可省略，可为 null |
| `data.dimensions.length` | `String` | 可省略，可为 null |
| `data.temperature` | `String` | 可省略，可为 null |

响应入口：`data.location_bulk_create.created_count`、`data.location_bulk_create.skipped_count`、`data.location_bulk_create.skipped_names[]`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.BulkCreateLocations(ParseDict({'data': {'warehouse_id': 'W', 'segments': [{'literal': 'A'}, {'from': 1, 'to': 2, 'padding': 2}], 'separator': '-', 'pickable': False, 'sellable': False}}, pb.BulkCreateLocationsRequest()))
if response.code == 0:
    result = response.data.location_bulk_create
```


## 订单

### ListMergeableOrders

查询符合合并条件的订单。Query · `mergeable_orders` · [API 文档](https://developer.shiphero.com/schema/queries/mergeable-orders.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/mergeable-orders.html#query) · [静态语句](../shiphero_service/queries/mergeable_orders.graphql) · [返回索引](#全部接口)

**请求**　`ListMergeableOrdersRequest`　`analyze bool`

**响应**　`ListMergeableOrdersResponse` → `data.mergeable_orders`　`request_id string`、`complexity int32`、`data MergeCandidateConnectionResponse`

查询可合并订单首页及其候选订单。主列表默认页大小，候选订单按订单列表字段展开，订单明细前 10 条，深层商品前 2 条。

```python
response = await stub.ListMergeableOrders(pb.ListMergeableOrdersRequest(**{"analyze": False}))
if response.code == 0:
    result = response.data.mergeable_orders.data
```

### GetOrder

查询指定订单详情。Query · `order` · [API 文档](https://developer.shiphero.com/schema/queries/order.html) · [EXAMPLES](https://developer.shiphero.com/examples/#order) · [静态语句](../shiphero_service/queries/order.graphql) · [返回索引](#全部接口)

**请求**　`GetOrderRequest`　`id string`、`analyze bool`

**响应**　`GetOrderResponse` → `data.order`　`request_id string`、`complexity int32`、`data OrderResponse`

```python
response = await stub.GetOrder(pb.GetOrderRequest(id="ORDER_ID", analyze=False))
if response.code == 0:
    result = response.data.order.data
```

### ListOrderHistory

查询订单历史操作记录。Query · `order_history` · [API 文档](https://developer.shiphero.com/schema/queries/order-history.html) · [EXAMPLES](https://developer.shiphero.com/examples/#browse-order-history) · [静态语句](../shiphero_service/queries/order_history.graphql) · [返回索引](#全部接口)

**请求**　`ListOrderHistoryRequest`　`order_id string`、`user_id string`、`order_number string`、`username string`、`date_from string`、`date_to string`、`analyze bool`

**响应**　`ListOrderHistoryResponse` → `data.order_history`　`request_id string`、`complexity int32`、`data DetailedOrderHistoryConnectionResponse`

按订单、用户和日期查询订单历史首页。按 [Browse order history](https://developer.shiphero.com/examples/#browse-order-history) 取前 2 条。关联订单明细前 10 条，反向历史只展开订单摘要。

```python
response = await stub.ListOrderHistory(pb.ListOrderHistoryRequest(**{"order_id": "T3JkZXI6OTkxMzAxMjE="}))
if response.code == 0:
    result = response.data.order_history.data
```

### ListOrders

查询订单列表。Query · `orders` · [API 文档](https://developer.shiphero.com/schema/queries/orders.html) · [EXAMPLES](https://developer.shiphero.com/examples/#orders) · [静态语句](../shiphero_service/queries/orders.graphql) · [返回索引](#全部接口)

**请求**　`ListOrdersRequest`　`ids string[]`、`shop_name string`、`partner_order_id string`、`order_number string`、`warehouse_id string`、`allocated_warehouse_id string`、`fulfillment_status string`、`sku string`、`email string`、`customer_account_id string`、`profile string`、`tag string`、`fulfillment_status_not_in string[]`、`updated_from string`、`updated_to string`、`order_date_from string`、`order_date_to string`、`created_from string`、`created_to string`、`required_ship_date_from string`、`required_ship_date_to string`、`allocated_from string`、`allocated_to string`、`has_hold bool`、`operator_hold bool`、`address_hold bool`、`payment_hold bool`、`fraud_hold bool`、`ready_to_ship bool`、`has_backorder bool`、`is_wholesale_order bool`、`pause_shipping bool`、`analyze bool`

**响应**　`ListOrdersResponse` → `data.orders`　`request_id string`、`complexity int32`、`data OrderPageResponse`

```python
response = await stub.ListOrders(pb.ListOrdersRequest(warehouse_id="WAREHOUSE_ID", analyze=False))
if response.code == 0:
    result = response.data.orders.data
```

### AddOrderAttachment

添加订单附件。Mutation · `order_add_attachment` · [API 文档](https://developer.shiphero.com/schema/mutations/order-add-attachment.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-add-attachment.html#mutation) · [静态语句](../shiphero_service/queries/order_add_attachment.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddOrderAttachmentRequest` → `OrderAddAttachmentInputRequest`　`order_id string`、`url string`、`customer_account_id string`、`filename string`、`file_type string`、`description string`

**固定必填字段**　`order_id`、`url`。条件必填项见操作说明。

**响应**　`AddOrderAttachmentResponse` → `data.order_add_attachment`　`request_id string`、`complexity int32`、`attachment OrderAttachmentResponse`

为订单增加附件。

```python
response = await stub.AddOrderAttachment(pb.AddOrderAttachmentRequest(**{"data": {"order_id": "O", "url": "https://example.com/resource"}}))
if response.code == 0:
    result = getattr(response.data, "order_add_attachment")
```

### AddOrderHistoryEntry

添加订单历史记录。Mutation · `order_add_history_entry` · [API 文档](https://developer.shiphero.com/schema/mutations/order-add-history-entry.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-add-history-entry.html#mutation) · [静态语句](../shiphero_service/queries/order_add_history_entry.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddOrderHistoryEntryRequest` → `AddHistoryInputRequest`　`customer_account_id string`、`order_id string`、`history_entry UserNoteInputRequest`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`AddOrderHistoryEntryResponse` → `data.order_add_history_entry`　`request_id string`、`complexity int32`、`order OrderResponse`

追加订单历史备注。

```python
response = await stub.AddOrderHistoryEntry(pb.AddOrderHistoryEntryRequest(**{"data": {"order_id": "O", "history_entry": {"message": "Example"}}}))
if response.code == 0:
    result = getattr(response.data, "order_add_history_entry")
```

### AddOrderLineItems

添加订单商品明细。Mutation · `order_add_line_items` · [API 文档](https://developer.shiphero.com/schema/mutations/order-add-line-items.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-add-line-items.html#mutation) · [静态语句](../shiphero_service/queries/order_add_line_items.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddOrderLineItemsRequest` → `AddLineItemsInputRequest`　`customer_account_id string`、`order_id string`、`line_items CreateLineItemInputRequest[]`

**固定必填字段**　`order_id`、`line_items`。条件必填项见操作说明。

**响应**　`AddOrderLineItemsResponse` → `data.order_add_line_items`　`request_id string`、`complexity int32`、`order OrderResponse`

向订单追加商品明细。

```python
response = await stub.AddOrderLineItems(pb.AddOrderLineItemsRequest(**{"data": {"order_id": "O", "line_items": [{"sku": "S", "partner_line_item_id": "L", "quantity": 2, "price": "1.00", "eligible_for_return": False}]}}))
if response.code == 0:
    result = getattr(response.data, "order_add_line_items")
```

### AddOrderTags

添加订单标签。Mutation · `order_add_tags` · [API 文档](https://developer.shiphero.com/schema/mutations/order-add-tags.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-add-tags.html#mutation) · [静态语句](../shiphero_service/queries/order_add_tags.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddOrderTagsRequest` → `UpdateTagsInputRequest`　`customer_account_id string`、`order_id string`、`tags string[]`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`AddOrderTagsResponse` → `data.order_add_tags`　`request_id string`、`complexity int32`、`order OrderResponse`

追加订单标签并保留原标签。

```python
response = await stub.AddOrderTags(pb.AddOrderTagsRequest(**{"data": {"order_id": "O", "tags": ["priority", "vip"]}}))
if response.code == 0:
    result = getattr(response.data, "order_add_tags")
```

### BulkAddOrderTags

批量添加订单标签。Mutation · `order_bulk_add_tags` · [API 文档](https://developer.shiphero.com/schema/mutations/order-bulk-add-tags.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-bulk-add-tags.html#mutation) · [静态语句](../shiphero_service/queries/order_bulk_add_tags.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`BulkAddOrderTagsRequest` → `BulkUpdateTagsInputRequest`　`orders_ids string[]`、`tags string[]`

**响应**　`BulkAddOrderTagsResponse` → `data.order_bulk_add_tags`　`request_id string`、`complexity int32`、`errors OperationErrorResponse[]`

批量为最多50个订单追加标签。

```python
response = await stub.BulkAddOrderTags(pb.BulkAddOrderTagsRequest(**{"data": {"orders_ids": ["A", "B"], "tags": ["priority"]}}))
if response.code == 0:
    result = getattr(response.data, "order_bulk_add_tags")
```

### BulkRemoveOrderTags

批量移除订单标签。Mutation · `order_bulk_remove_tags` · [API 文档](https://developer.shiphero.com/schema/mutations/order-bulk-remove-tags.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-bulk-remove-tags.html#mutation) · [静态语句](../shiphero_service/queries/order_bulk_remove_tags.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`BulkRemoveOrderTagsRequest` → `BulkUpdateTagsInputRequest`　`orders_ids string[]`、`tags string[]`

**响应**　`BulkRemoveOrderTagsResponse` → `data.order_bulk_remove_tags`　`request_id string`、`complexity int32`、`errors OperationErrorResponse[]`

批量移除最多50个订单的指定标签。

```python
response = await stub.BulkRemoveOrderTags(pb.BulkRemoveOrderTagsRequest(**{"data": {"orders_ids": ["A", "B"], "tags": ["priority"]}}))
if response.code == 0:
    result = getattr(response.data, "order_bulk_remove_tags")
```

### CancelOrder

取消订单。Mutation · `order_cancel` · [API 文档](https://developer.shiphero.com/schema/mutations/order-cancel.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-cancel.html#mutation) · [静态语句](../shiphero_service/queries/order_cancel.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CancelOrderRequest` → `CancelOrderInputRequest`　`customer_account_id string`、`order_id string`、`reason string`、`cancel_on_platform bool`、`void_on_platform bool`、`force bool`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`CancelOrderResponse` → `data.order_cancel`　`request_id string`、`complexity int32`、`order OrderResponse`

按订单编号取消订单。上游默认同步取消销售平台订单，已有有效面单时注意 force 的影响。示例关闭平台取消及强制操作。

```python
response = await stub.CancelOrder(pb.CancelOrderRequest(**{"data": {"order_id": "O", "cancel_on_platform": False, "force": False}}))
if response.code == 0:
    result = getattr(response.data, "order_cancel")
```

### ChangeOrderWarehouse

更换订单履约仓库。Mutation · `order_change_warehouse` · [API 文档](https://developer.shiphero.com/schema/mutations/order-change-warehouse.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-change-warehouse.html#mutation) · [静态语句](../shiphero_service/queries/order_change_warehouse.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`ChangeOrderWarehouseRequest` → `ChangeOrderWarehouseInputRequest`　`customer_account_id string`、`order_id string`、`warehouse_id string`

**固定必填字段**　`order_id`、`warehouse_id`。条件必填项见操作说明。

**响应**　`ChangeOrderWarehouseResponse` → `data.order_change_warehouse`　`request_id string`、`complexity int32`、`order OrderResponse`

更换订单全部明细的仓库并清除待发货记录。

```python
response = await stub.ChangeOrderWarehouse(pb.ChangeOrderWarehouseRequest(**{"data": {"order_id": "O", "warehouse_id": "W"}}))
if response.code == 0:
    result = getattr(response.data, "order_change_warehouse")
```

### ClearOrderTags

清除订单标签。Mutation · `order_clear_tags` · [API 文档](https://developer.shiphero.com/schema/mutations/order-clear-tags.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-clear-tags.html#mutation) · [静态语句](../shiphero_service/queries/order_clear_tags.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`ClearOrderTagsRequest` → `UpdateOrderInputBaseRequest`　`customer_account_id string`、`order_id string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`ClearOrderTagsResponse` → `data.order_clear_tags`　`request_id string`、`complexity int32`、`order OrderResponse`

清空指定订单的全部标签。

```python
response = await stub.ClearOrderTags(pb.ClearOrderTagsRequest(**{"data": {"order_id": "O"}}))
if response.code == 0:
    result = getattr(response.data, "order_clear_tags")
```

### CreateOrder

创建订单。Mutation · `order_create` · [API 文档](https://developer.shiphero.com/schema/mutations/order-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#order-create) · [静态语句](../shiphero_service/queries/order_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateOrderRequest` → `CreateOrderInputRequest`　`customer_account_id string`、`order_number string`、`partner_order_id string`、`shop_name string`、`fulfillment_status string`、`order_date string`、`total_tax string`、`subtotal string`、`total_discounts string`、`total_price string`、`box_name string`、`currency string`、`ready_to_ship bool`、`insurance_amount string`、`shipping_lines CreateShippingLinesInputRequest`、`shipping_address CreateOrderAddressInputRequest`、`billing_address CreateOrderAddressInputRequest`、`third_party_shipper ThirdPartyShipperInputRequest`、`from_name string`、`note_attributes OrderNoteAttributeInputRequest[]`、`tags string[]`、`line_items CreateLineItemInputRequest[]`、`gift_note string`、`gift_invoice bool`、`require_signature bool`、`adult_signature_required bool`、`alcohol bool`、`insurance bool`、`allow_partial bool`、`allow_split bool`、`custom_invoice_url string`、`email string`、`profile string`、`packing_note string`、`required_ship_date string`、`auto_print_return_label bool`、`hold_until_date string`、`incoterms string`、`tax_id string`、`tax_type string`、`flagged bool`、`saturday_delivery bool`、`ignore_address_validation_errors bool`、`skip_address_validation bool`、`priority_flag bool`、`allocation_priority int32`、`holds HoldsInputRequest`、`dry_ice_weight_in_lbs string`、`ftr_exemption string`、`address_is_business bool`、`tote_qa bool`、`do_not_print_invoice bool`、`ignore_payment_capture_errors bool`、`service_point_id string`、`partner_source_name string`

**固定必填字段**　`shipping_address`、`line_items`。条件必填项见操作说明。

**响应**　`CreateOrderResponse` → `data.order_create`　`request_id string`、`complexity int32`、`order OrderResponse`

创建订单及商品明细。[Order Create 示例](https://developer.shiphero.com/examples/#order-create)。至少传入一行明细。

```python
response = await stub.CreateOrder(pb.CreateOrderRequest(**{"data": {"order_number": "11223344", "shipping_address": {"country": "US", "zip": "73008"}, "line_items": [{"sku": "testSKU12345", "partner_line_item_id": "L1", "quantity": 2, "price": "75.00"}], "tote_qa": False}}))
if response.code == 0:
    result = getattr(response.data, "order_create")
```

### CreateOrderFulfillmentStatus

创建订单履约状态。Mutation · `order_fulfillment_status_create` · [API 文档](https://developer.shiphero.com/schema/mutations/order-fulfillment-status-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#order-fulfillment-status-create) · [静态语句](../shiphero_service/queries/order_fulfillment_status_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateOrderFulfillmentStatusRequest` → `CreateOrderFulfillmentStatusInputRequest`　`customer_account_id string`、`name string`

**固定必填字段**　`name`。条件必填项见操作说明。

**响应**　`CreateOrderFulfillmentStatusResponse` → `data.order_fulfillment_status_create`　`request_id string`、`complexity int32`、`name string`

创建自定义履约状态。[官方示例](https://developer.shiphero.com/examples/#order-fulfillment-status-create)。保留名、同名由上游判定。

```python
response = await stub.CreateOrderFulfillmentStatus(pb.CreateOrderFulfillmentStatusRequest(**{"data": {"name": "Priority"}}))
if response.code == 0:
    result = getattr(response.data, "order_fulfillment_status_create")
```

### MergeOrders

合并订单。Mutation · `order_merge` · [API 文档](https://developer.shiphero.com/schema/mutations/order-merge.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-merge.html#mutation) · [静态语句](../shiphero_service/queries/order_merge.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`MergeOrdersRequest` → `MergeOrdersInputRequest`　`master_order_id string`、`sub_order_ids string[]`

**固定必填字段**　`master_order_id`、`sub_order_ids`。条件必填项见操作说明。

**响应**　`MergeOrdersResponse` → `data.order_merge`　`request_id string`、`complexity int32`、`order OrderResponse`

将一个或多个子订单合并到主订单。

```python
response = await stub.MergeOrders(pb.MergeOrdersRequest(**{"data": {"master_order_id": "M", "sub_order_ids": ["S"]}}))
if response.code == 0:
    result = getattr(response.data, "order_merge")
```

### RemoveOrderLineItems

移除订单商品明细。Mutation · `order_remove_line_items` · [API 文档](https://developer.shiphero.com/schema/mutations/order-remove-line-items.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-remove-line-items.html#mutation) · [静态语句](../shiphero_service/queries/order_remove_line_items.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`RemoveOrderLineItemsRequest` → `RemoveLineItemsInputRequest`　`customer_account_id string`、`order_id string`、`line_item_ids string[]`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`RemoveOrderLineItemsResponse` → `data.order_remove_line_items`　`request_id string`、`complexity int32`、`order OrderResponse`

按明细编号移除订单商品。

```python
response = await stub.RemoveOrderLineItems(pb.RemoveOrderLineItemsRequest(**{"data": {"order_id": "O", "line_item_ids": ["L"]}}))
if response.code == 0:
    result = getattr(response.data, "order_remove_line_items")
```

### SetOrderLineItemSku

设置订单明细 SKU。Mutation · `order_set_line_item_sku` · [API 文档](https://developer.shiphero.com/schema/mutations/order-set-line-item-sku.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-set-line-item-sku.html#mutation) · [静态语句](../shiphero_service/queries/order_set_line_item_sku.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`SetOrderLineItemSkuRequest` → `SetLineItemSkuInputRequest`　`customer_account_id string`、`order_id string`、`old_sku string`、`new_sku string`

**固定必填字段**　`order_id`、`old_sku`、`new_sku`。条件必填项见操作说明。

**响应**　`SetOrderLineItemSkuResponse` → `data.order_set_line_item_sku`　`request_id string`、`complexity int32`、`order OrderResponse`

替换订单明细的商品编码。

```python
response = await stub.SetOrderLineItemSku(pb.SetOrderLineItemSkuRequest(**{"data": {"order_id": "O", "old_sku": "BLUE-TEE-M", "new_sku": "BLUE-TEE-L"}}))
if response.code == 0:
    result = getattr(response.data, "order_set_line_item_sku")
```

### UnmergeOrders

解除订单合并。Mutation · `order_unmerge` · [API 文档](https://developer.shiphero.com/schema/mutations/order-unmerge.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-unmerge.html#mutation) · [静态语句](../shiphero_service/queries/order_unmerge.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UnmergeOrdersRequest` → `UnmergeOrdersInputRequest`　`order_ids string[]`

**固定必填字段**　`order_ids`。条件必填项见操作说明。

**响应**　`UnmergeOrdersResponse` → `data.order_unmerge`　`request_id string`、`complexity int32`、`order OrderResponse`

解除订单合并关系。传入主订单编号将解除整组订单的合并关系。

```python
response = await stub.UnmergeOrders(pb.UnmergeOrdersRequest(**{"data": {"order_ids": ["S"]}}))
if response.code == 0:
    result = getattr(response.data, "order_unmerge")
```

### UpdateOrder

更新订单。Mutation · `order_update` · [API 文档](https://developer.shiphero.com/schema/mutations/order-update.html) · [EXAMPLES](https://developer.shiphero.com/examples/#order-update) · [静态语句](../shiphero_service/queries/order_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateOrderRequest` → `UpdateOrderInputRequest`　`customer_account_id string`、`order_id string`、`order_number string`、`partner_order_id string`、`fulfillment_status string`、`order_date string`、`total_tax string`、`subtotal string`、`total_discounts string`、`total_price string`、`box_name string`、`ready_to_ship bool`、`insurance_amount string`、`required_ship_date string`、`allocation_priority int32`、`shipping_lines CreateShippingLinesInputRequest`、`shipping_address CreateOrderAddressInputRequest`、`billing_address CreateOrderAddressInputRequest`、`profile string`、`packing_note string`、`note_attributes OrderNoteAttributeInputRequest[]`、`tags string[]`、`gift_note string`、`gift_invoice bool`、`require_signature bool`、`adult_signature_required bool`、`alcohol bool`、`insurance bool`、`allow_partial bool`、`allow_split bool`、`priority_flag bool`、`hold_until_date string`、`incoterms string`、`tax_id string`、`tax_type string`、`history_entry UserNoteInputRequest`、`ignore_address_validation_errors bool`、`skip_address_validation bool`、`custom_invoice_url string`、`auto_print_return_label bool`、`dry_ice_weight_in_lbs string`、`ftr_exemption string`、`address_is_business bool`、`tote_qa bool`、`do_not_print_invoice bool`、`ignore_payment_capture_errors bool`、`service_point_id string`、`partner_source_name string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`UpdateOrderResponse` → `data.order_update`　`request_id string`、`complexity int32`、`order OrderResponse`

更新订单信息及地址。[Order Update 示例](https://developer.shiphero.com/examples/#order-update)。仅传入需要更新的字段。

```python
response = await stub.UpdateOrder(pb.UpdateOrderRequest(**{"data": {"order_id": "O", "shipping_address": {"city": "LA"}, "packing_note": "", "allocation_priority": 0}}))
if response.code == 0:
    result = getattr(response.data, "order_update")
```

### UpdateOrderFulfillmentStatus

更新订单履约状态。Mutation · `order_update_fulfillment_status` · [API 文档](https://developer.shiphero.com/schema/mutations/order-update-fulfillment-status.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-update-fulfillment-status.html#mutation) · [静态语句](../shiphero_service/queries/order_update_fulfillment_status.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateOrderFulfillmentStatusRequest` → `UpdateOrderFulfillmentStatusInputRequest`　`customer_account_id string`、`order_id string`、`fulfillment_status string`、`remove_inventory bool`、`reason string`、`cancel_on_platform bool`、`void_on_platform bool`

**固定必填字段**　`order_id`、`fulfillment_status`。条件必填项见操作说明。

**响应**　`UpdateOrderFulfillmentStatusResponse` → `data.order_update_fulfillment_status`　`request_id string`、`complexity int32`、`order OrderResponse`

更新订单履约状态。

```python
response = await stub.UpdateOrderFulfillmentStatus(pb.UpdateOrderFulfillmentStatusRequest(**{"data": {"order_id": "O", "fulfillment_status": "pending", "remove_inventory": False}}))
if response.code == 0:
    result = getattr(response.data, "order_update_fulfillment_status")
```

### UpdateOrderHolds

更新订单挂起条件。Mutation · `order_update_holds` · [API 文档](https://developer.shiphero.com/schema/mutations/order-update-holds.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-update-holds.html#mutation) · [静态语句](../shiphero_service/queries/order_update_holds.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateOrderHoldsRequest` → `UpdateOrderHoldsInputRequest`　`customer_account_id string`、`order_id string`、`payment_hold bool`、`operator_hold bool`、`fraud_hold bool`、`address_hold bool`、`client_hold bool`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`UpdateOrderHoldsResponse` → `data.order_update_holds`　`request_id string`、`complexity int32`、`order OrderResponse`

设置或解除订单暂停标志。

```python
response = await stub.UpdateOrderHolds(pb.UpdateOrderHoldsRequest(**{"data": {"order_id": "O", "operator_hold": False}}))
if response.code == 0:
    result = getattr(response.data, "order_update_holds")
```

### UpdateOrderLineItems

更新订单商品明细。Mutation · `order_update_line_items` · [API 文档](https://developer.shiphero.com/schema/mutations/order-update-line-items.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-update-line-items.html#mutation) · [静态语句](../shiphero_service/queries/order_update_line_items.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateOrderLineItemsRequest` → `UpdateLineItemsInputRequest`　`customer_account_id string`、`order_id string`、`line_items UpdateLineItemInputRequest[]`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`UpdateOrderLineItemsResponse` → `data.order_update_line_items`　`request_id string`、`complexity int32`、`order OrderResponse`

按明细编号更新订单中的商品。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateOrderLineItems(ParseDict({"data": {"order_id": "O", "line_items": [{"id": "L", "quantity": 2, "custom_options": {"gift": False}}]}}, pb.UpdateOrderLineItemsRequest()))
if response.code == 0:
    result = getattr(response.data, "order_update_line_items")
```

### UpdateOrderTags

更新订单标签。Mutation · `order_update_tags` · [API 文档](https://developer.shiphero.com/schema/mutations/order-update-tags.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-update-tags.html#mutation) · [静态语句](../shiphero_service/queries/order_update_tags.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateOrderTagsRequest` → `UpdateTagsInputRequest`　`customer_account_id string`、`order_id string`、`tags string[]`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`UpdateOrderTagsResponse` → `data.order_update_tags`　`request_id string`、`complexity int32`、`order OrderResponse`

替换订单全部标签。

```python
response = await stub.UpdateOrderTags(pb.UpdateOrderTagsRequest(**{"data": {"order_id": "O", "tags": ["vip"]}}))
if response.code == 0:
    result = getattr(response.data, "order_update_tags")
```

### FulfillOrder

执行订单履约。mutation · `order_fulfill` · [API 文档](https://developer.shiphero.com/schema/mutations/order-fulfill.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/order-fulfill.html#mutation) · [静态语句](../shiphero_service/queries/order_fulfill.graphql)

order_id、tote_id、packages 必填。packages 按 Schema 为一层 ShippedPackagesInput 对象数组，不能照抄网页 Variables 的双层数组。每包 address、carrier、method 必填；line_items 中每项 sku、quantity 必填，dimensions 使用 String 子字段，cost 保持官方 String。通知和 shipped_off_shiphero 标志的 false 不丢失。返回完整 shipment 及官方已展开关联；库存扣减、通知、外部平台履约等业务动作由 ShipHero 执行，服务不自动重试。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `FulfillOrderInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.order_id` | `String!` | 必填 |
| `data.tote_id` | `String!` | 必填 |
| `data.packages` | `[ShippedPackagesInput]!` | 必填 |
| `data.packages[].address` | `CreateOrderAddressInput!` | 必填 |
| `data.packages[].address.first_name` | `String` | 可省略，可为 null |
| `data.packages[].address.last_name` | `String` | 可省略，可为 null |
| `data.packages[].address.company` | `String` | 可省略，可为 null |
| `data.packages[].address.address1` | `String` | 可省略，可为 null |
| `data.packages[].address.address2` | `String` | 可省略，可为 null |
| `data.packages[].address.city` | `String` | 可省略，可为 null |
| `data.packages[].address.state` | `String` | 可省略，可为 null |
| `data.packages[].address.state_code` | `String` | 可省略，可为 null |
| `data.packages[].address.zip` | `String` | 可省略，可为 null |
| `data.packages[].address.country` | `String` | 可省略，可为 null |
| `data.packages[].address.country_code` | `String` | 可省略，可为 null |
| `data.packages[].address.email` | `String` | 可省略，可为 null |
| `data.packages[].address.phone` | `String` | 可省略，可为 null |
| `data.packages[].carrier` | `String!` | 必填 |
| `data.packages[].method` | `String!` | 必填 |
| `data.packages[].tracking_number` | `String` | 可省略，可为 null |
| `data.packages[].tracking_url` | `String` | 可省略，可为 null |
| `data.packages[].label_url` | `String` | 可省略，可为 null |
| `data.packages[].cost` | `String` | 可省略，可为 null |
| `data.packages[].line_items` | `[ShippedLineItemInput]` | 可省略，可为 null |
| `data.packages[].line_items[].quantity` | `Int!` | 必填 |
| `data.packages[].line_items[].sku` | `String!` | 必填 |
| `data.packages[].dimensions` | `DimensionsInput` | 可省略，可为 null |
| `data.packages[].dimensions.weight` | `String` | 可省略，可为 null |
| `data.packages[].dimensions.height` | `String` | 可省略，可为 null |
| `data.packages[].dimensions.width` | `String` | 可省略，可为 null |
| `data.packages[].dimensions.length` | `String` | 可省略，可为 null |
| `data.notify_customer_via_shiphero` | `Boolean` | 可省略，可为 null |
| `data.notify_customer_via_store` | `Boolean` | 可省略，可为 null |
| `data.shipped_off_shiphero` | `Boolean` | 可省略，可为 null |
| `data.note` | `String` | 可省略，可为 null |

响应入口：`data.order_fulfill.shipment`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.FulfillOrder(ParseDict({'data': {'order_id': 'ORDER', 'tote_id': 'TOTE', 'packages': [{'address': {'first_name': 'Test', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'carrier': 'ups', 'method': 'ups_ground', 'line_items': [{'sku': 'SKU', 'quantity': 1}], 'cost': '0.00'}], 'notify_customer_via_shiphero': False, 'notify_customer_via_store': False, 'shipped_off_shiphero': False}}, pb.FulfillOrderRequest()))
if response.code == 0:
    result = response.data.order_fulfill
```


## 商品

### GetProduct

查询指定商品详情。Query · `product` · [API 文档](https://developer.shiphero.com/schema/queries/product.html) · [EXAMPLES](https://developer.shiphero.com/examples/#product) · [静态语句](../shiphero_service/queries/product.graphql) · [返回索引](#全部接口)

**请求**　`GetProductRequest`　`id string`、`sku string`、`barcode string`、`customer_account_id string`、`analyze bool`

**响应**　`GetProductResponse` → `data.product`　`request_id string`、`complexity int32`、`data ProductResponse`

按商品编号、商品编码或条码查询商品。[Product 示例](https://developer.shiphero.com/examples/#product)。关联分页各取前 2 条，反向商品使用摘要。

```python
response = await stub.GetProduct(pb.GetProductRequest(**{"id": "UHJvZHVjdEluZm86MjY5NTg0MTAw"}))
if response.code == 0:
    result = response.data.product.data
```

### ListProductProfiles

查询商品配置档案。Query · `product_profiles` · [API 文档](https://developer.shiphero.com/schema/queries/product-profiles.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/product-profiles.html#query) · [静态语句](../shiphero_service/queries/product_profiles.graphql) · [返回索引](#全部接口)

**请求**　`ListProductProfilesRequest`　`analyze bool`

**响应**　`ListProductProfilesResponse` → `data.product_profiles`　`request_id string`、`complexity int32`、`data ProductProfileConnectionResponse`

查询商品计费分类首页。默认页大小，返回分页游标。

```python
response = await stub.ListProductProfiles(pb.ListProductProfilesRequest(**{"analyze": False}))
if response.code == 0:
    result = response.data.product_profiles.data
```

### ListProductStores

查询商品与店铺关联信息。Query · `product_stores` · [API 文档](https://developer.shiphero.com/schema/queries/product-stores.html) · [EXAMPLES](https://developer.shiphero.com/examples/#product-stores) · [静态语句](../shiphero_service/queries/product_stores.graphql) · [返回索引](#全部接口)

**请求**　`ListProductStoresRequest`　`sku string`、`customer_account_id string`、`analyze bool`

**响应**　`ListProductStoresResponse` → `data.product_stores`　`request_id string`、`complexity int32`、`data ProductStoreConnectionResponse`

按商品编码查询已关联店铺首页。按 [Product Stores 示例](https://developer.shiphero.com/examples/#product-stores) 取前 10 条，需要 view:products 权限。

```python
response = await stub.ListProductStores(pb.ListProductStoresRequest(**{"sku": "BLUE-TEE-M"}))
if response.code == 0:
    result = response.data.product_stores.data
```

### ListProducts

查询商品列表。Query · `products` · [API 文档](https://developer.shiphero.com/schema/queries/products.html) · [EXAMPLES](https://developer.shiphero.com/examples/#products) · [静态语句](../shiphero_service/queries/products.graphql) · [返回索引](#全部接口)

**请求**　`ListProductsRequest`　`ids string[]`、`sku string`、`created_from string`、`created_to string`、`updated_from string`、`updated_to string`、`customer_account_id string`、`has_kits bool`、`tag string[]`、`tag_not_in string[]`、`analyze bool`

**响应**　`ListProductsResponse` → `data.products`　`request_id string`、`complexity int32`、`data WarehouseCatalogResponse`

按商品、时间、客户和标签查询商品首页。按 [Products 示例](https://developer.shiphero.com/examples/#products) 取前 100 条，关联分页各取前 2 条。

```python
response = await stub.ListProducts(pb.ListProductsRequest(**{"tag": ["fragile", "oversized"], "tag_not_in": ["discontinued"], "has_kits": False}))
if response.code == 0:
    result = response.data.products.data
```

### AddProductToWarehouse

将商品添加至仓库。Mutation · `product_add_to_warehouse` · [API 文档](https://developer.shiphero.com/schema/mutations/product-add-to-warehouse.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/product-add-to-warehouse.html#mutation) · [静态语句](../shiphero_service/queries/product_add_to_warehouse.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddProductToWarehouseRequest` → `AddProductToWarehouseInputRequest`　`customer_account_id string`、`sku string`、`warehouse_id string`、`on_hand int32`、`inventory_bin string`、`inventory_overstock_bin string`、`reserve_inventory int32`、`replenishment_level int32`、`replenishment_max_level int32`、`replenishment_increment int32`、`reorder_level int32`、`reorder_amount int32`、`price string`、`value string`、`value_currency string`、`active bool`

**固定必填字段**　`sku`、`warehouse_id`。条件必填项见操作说明。

**响应**　`AddProductToWarehouseResponse` → `data.product_add_to_warehouse`　`request_id string`、`complexity int32`、`warehouse_product ProductWithLocationsResponse`

为已有商品关联仓库。

```python
response = await stub.AddProductToWarehouse(pb.AddProductToWarehouseRequest(**{"data": {"sku": "S", "warehouse_id": "W", "on_hand": 0}}))
if response.code == 0:
    result = getattr(response.data, "product_add_to_warehouse")
```

### CreateProduct

创建商品。Mutation · `product_create` · [API 文档](https://developer.shiphero.com/schema/mutations/product-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#product-1) · [静态语句](../shiphero_service/queries/product_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateProductRequest` → `CreateProductInputRequest`　`customer_account_id string`、`name string`、`sku string`、`price string`、`value string`、`warehouse_products CreateWarehouseProductInputRequest[]`、`barcode string`、`country_of_manufacture string`、`dimensions DimensionsInputRequest`、`tariff_code string`、`product_note string`、`kit bool`、`kit_build bool`、`no_air bool`、`final_sale bool`、`customs_value string`、`customs_description string`、`not_owned bool`、`ignore_on_customs bool`、`ignore_on_invoice bool`、`dropship bool`、`needs_serial_number bool`、`virtual bool`、`needs_lot_tracking bool`、`packer_note string`、`is_assembly bool`、`size string`、`style string`、`merchant_product_id string`、`non_standard_manufacturer_product_id string`、`standard_manufacturer_product_id string`、`vendor_part_number string`、`consumer_package_code string`、`buyer_part_number string`、`buyer_style_number string`、`auto_pack bool`、`images CreateProductImageInputRequest[]`、`tags string[]`、`vendors CreateProductVendorInputRequest[]`、`cases CreateProductCaseInputRequest[]`

**固定必填字段**　`name`、`sku`、`warehouse_products`。条件必填项见操作说明。

**响应**　`CreateProductResponse` → `data.product_create`　`request_id string`、`complexity int32`、`product ProductResponse`

创建商品并关联仓库。[商品创建示例](https://developer.shiphero.com/examples/#product-1)。warehouse_products 按 Schema 使用数组。

```python
response = await stub.CreateProduct(pb.CreateProductRequest(**{"data": {"name": "wood chair", "sku": "123woodchair", "warehouse_products": [{"warehouse_id": "W", "on_hand": 0}]}}))
if response.code == 0:
    result = getattr(response.data, "product_create")
```

### DeleteProduct

删除商品。Mutation · `product_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/product-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/product-delete.html#mutation) · [静态语句](../shiphero_service/queries/product_delete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteProductRequest` → `DeleteProductInputRequest`　`customer_account_id string`、`sku string`

**固定必填字段**　`sku`。条件必填项见操作说明。

**响应**　`DeleteProductResponse` → `data.product_delete`　`request_id string`、`complexity int32`

删除商品并从所有仓库移除。

```python
response = await stub.DeleteProduct(pb.DeleteProductRequest(**{"data": {"sku": "BLUE-TEE-M"}}))
if response.code == 0:
    result = getattr(response.data, "product_delete")
```

### DeleteProductImage

删除商品图片。Mutation · `product_delete_image` · [API 文档](https://developer.shiphero.com/schema/mutations/product-delete-image.html) · [EXAMPLES](https://developer.shiphero.com/examples/#product-delete-image) · [静态语句](../shiphero_service/queries/product_delete_image.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteProductImageRequest` → `DeleteProductImageInputRequest`　`customer_account_id string`、`sku string`、`src string`

**固定必填字段**　`sku`、`src`。条件必填项见操作说明。

**响应**　`DeleteProductImageResponse` → `data.product_delete_image`　`request_id string`、`complexity int32`、`removed bool`

按商品编码和图片路径删除单张图片。[官方示例](https://developer.shiphero.com/examples/#product-delete-image)。未匹配时请求成功且 removed 为 false。

```python
response = await stub.DeleteProductImage(pb.DeleteProductImageRequest(**{"data": {"sku": "123woodchair", "src": "https://example.com/images/wood-chair-side.jpg"}}))
if response.code == 0:
    result = getattr(response.data, "product_delete_image")
```

### UpdateProduct

更新商品资料。Mutation · `product_update` · [API 文档](https://developer.shiphero.com/schema/mutations/product-update.html) · [EXAMPLES](https://developer.shiphero.com/examples/#product-update) · [静态语句](../shiphero_service/queries/product_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateProductRequest` → `UpdateProductInputRequest`　`customer_account_id string`、`sku string`、`manage_inventory bool`、`manage_inventory_stores string[]`、`name string`、`dimensions DimensionsInputRequest`、`tariff_code string`、`product_note string`、`country_of_manufacture string`、`needs_serial_number bool`、`dropship bool`、`barcode string`、`customs_description string`、`ignore_on_customs bool`、`ignore_on_invoice bool`、`tags string[]`、`vendors UpdateProductVendorInputRequest[]`、`final_sale bool`、`virtual bool`、`needs_lot_tracking bool`、`images UpdateProductImageInputRequest[]`、`cases UpdateProductCaseInputRequest[]`、`packer_note string`、`is_assembly bool`、`size string`、`style string`、`merchant_product_id string`、`non_standard_manufacturer_product_id string`、`standard_manufacturer_product_id string`、`vendor_part_number string`、`consumer_package_code string`、`buyer_part_number string`、`buyer_style_number string`、`auto_pack bool`、`must_ship_alone bool`

**固定必填字段**　`sku`。条件必填项见操作说明。

**响应**　`UpdateProductResponse` → `data.product_update`　`request_id string`、`complexity int32`、`product ProductResponse`

按商品编码更新商品资料。[商品更新示例](https://developer.shiphero.com/examples/#product-update)。库存推送省略店铺列表影响全部符合条件的店铺，使用 empty_lists 指定空列表时不影响任何店铺。

```python
response = await stub.UpdateProduct(pb.UpdateProductRequest(**{"data": {"sku": "1122334457", "dimensions": {"weight": "1.00"}}}))
if response.code == 0:
    result = getattr(response.data, "product_update")
```

### AddAssemblyComponents

添加组装商品组件。mutation · `assembly_add_components` · [API 文档](https://developer.shiphero.com/schema/mutations/assembly-add-components.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/assembly-add-components.html#mutation) · [静态语句](../shiphero_service/queries/assembly_add_components.graphql)

assembly_sku 与 components 必填；components[].sku、quantity 必填。只新增组件，保留调用方提供的组件顺序及数量。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AddAssemblyComponentsInput!` | 必填 |
| `data.assembly_sku` | `String!` | 必填 |
| `data.components` | `[AddAssemblyComponentsComponentInput]!` | 必填 |
| `data.components[].sku` | `String!` | 必填 |
| `data.components[].quantity` | `Int!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |

响应入口：`data.assembly_add_components.product`。request_id、complexity 保留在 `data.assembly_add_components` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.AddAssemblyComponents(pb.AddAssemblyComponentsRequest(**{"data": {"assembly_sku": "ASSEMBLY", "components": [{"sku": "PART", "quantity": 1}]}}))
if response.code == 0:
    result = getattr(response.data, "assembly_add_components")
```


### ClearAssemblyComponents

清空组装商品组件。mutation · `assembly_clear_components` · [API 文档](https://developer.shiphero.com/schema/mutations/assembly-clear-components.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/assembly-clear-components.html#mutation) · [静态语句](../shiphero_service/queries/assembly_clear_components.graphql)

assembly_sku 必填，清空该组装商品的全部组件；返回商品及当前组件列表。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `ClearAssemblyComponentsInput!` | 必填 |
| `data.assembly_sku` | `String!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |

响应入口：`data.assembly_clear_components.product`。request_id、complexity 保留在 `data.assembly_clear_components` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.ClearAssemblyComponents(pb.ClearAssemblyComponentsRequest(**{'data': {'assembly_sku': 'ASSEMBLY', 'customer_account_id': 'C'}}))
if response.code == 0:
    result = getattr(response.data, "assembly_clear_components")
```


### RemoveAssemblyComponents

移除指定组装组件。mutation · `assembly_remove_components` · [API 文档](https://developer.shiphero.com/schema/mutations/assembly-remove-components.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/assembly-remove-components.html#mutation) · [静态语句](../shiphero_service/queries/assembly_remove_components.graphql)

assembly_sku 与 components 必填，components 为一层对象数组，每项 sku 必填；按组件 SKU 移除后返回当前商品结构。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `RemoveAssemblyComponentsInput!` | 必填 |
| `data.assembly_sku` | `String!` | 必填 |
| `data.components` | `[RemoveAssemblyComponentsComponentInput]!` | 必填 |
| `data.components[].sku` | `String!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |

响应入口：`data.assembly_remove_components.product`。request_id、complexity 保留在 `data.assembly_remove_components` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.RemoveAssemblyComponents(pb.RemoveAssemblyComponentsRequest(**{'data': {'assembly_sku': 'ASSEMBLY', 'components': [{'sku': 'PART'}]}}))
if response.code == 0:
    result = getattr(response.data, "assembly_remove_components")
```


### UpdateAssemblyComponents

更新组装组件配置。mutation · `assembly_update_components` · [API 文档](https://developer.shiphero.com/schema/mutations/assembly-update-components.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/assembly-update-components.html#mutation) · [静态语句](../shiphero_service/queries/assembly_update_components.graphql)

assembly_sku 与 components 必填，组件含 sku、quantity。响应保留商品、assembly_components 及官方展开的关联字段。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateAssemblyComponentsInput!` | 必填 |
| `data.assembly_sku` | `String!` | 必填 |
| `data.components` | `[UpdateAssemblyComponentsComponentInput]!` | 必填 |
| `data.components[].sku` | `String!` | 必填 |
| `data.components[].quantity` | `Int!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |

响应入口：`data.assembly_update_components.product`。request_id、complexity 保留在 `data.assembly_update_components` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.UpdateAssemblyComponents(pb.UpdateAssemblyComponentsRequest(**{'data': {'assembly_sku': 'ASSEMBLY', 'components': [{'sku': 'PART', 'quantity': 0}]}}))
if response.code == 0:
    result = getattr(response.data, "assembly_update_components")
```


### BuildKit

构建组合商品组件配置。mutation · `kit_build` · [API 文档](https://developer.shiphero.com/schema/mutations/kit-build.html) · [EXAMPLES](https://developer.shiphero.com/examples/#kit) · [静态语句](../shiphero_service/queries/kit_build.graphql)

sku、components 必填，每个组件的 sku、quantity 必填。kit_build 为可选布尔标志，显式 false 保留；warehouse_id 为官方已弃用的可选保留参数。组件、套件配置及库存业务规则由 ShipHero 执行。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `BuildKitInput!` | 必填 |
| `data.sku` | `String!` | 必填 |
| `data.components` | `[BuildKitComponentInput]!` | 必填 |
| `data.components[].sku` | `String!` | 必填 |
| `data.components[].quantity` | `Int!` | 必填 |
| `data.kit_build` | `Boolean` | 可省略，可为 null |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.warehouse_id` | `String` | 可省略，可为 null |

响应入口：`data.kit_build.product`。request_id、complexity 保留在 `data.kit_build` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.BuildKit(pb.BuildKitRequest(**{'data': {'sku': 'KIT', 'components': [{'sku': 'PART', 'quantity': 0}], 'kit_build': False}}))
if response.code == 0:
    result = getattr(response.data, "kit_build")
```


### ClearKit

清空组合商品组件。mutation · `kit_clear` · [API 文档](https://developer.shiphero.com/schema/mutations/kit-clear.html) · [EXAMPLES](https://developer.shiphero.com/examples/#kit) · [静态语句](../shiphero_service/queries/kit_clear.graphql)

sku 必填。清空指定套件的组件，官方操作会影响该商品在所有仓库的套件配置，请按业务范围调用。成功根节点仅返回 request_id、complexity，官方没有 ok 字段。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `ClearKitInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |

响应入口：`data.kit_clear.request_id`、`data.kit_clear.complexity`（官方无业务返回字段）。request_id、complexity 保留在 `data.kit_clear` 下。

```python
response = await stub.ClearKit(pb.ClearKitRequest(**{'data': {'sku': 'KIT'}}))
if response.code == 0:
    result = getattr(response.data, "kit_clear")
```


### RemoveKitComponents

移除指定组合组件。mutation · `kit_remove_components` · [API 文档](https://developer.shiphero.com/schema/mutations/kit-remove-components.html) · [EXAMPLES](https://developer.shiphero.com/examples/#kit) · [静态语句](../shiphero_service/queries/kit_remove_components.graphql)

按 components 对象数组移除套件组件，每项 sku 必填，可带 customer_account_id；输入保留空数组与未传的差别。返回商品及当前组件结构。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `RemoveKitComponentsInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.components` | `[RemoveKitComponentInput]!` | 必填 |
| `data.components[].customer_account_id` | `String` | 可省略，可为 null |
| `data.components[].sku` | `String!` | 必填 |

响应入口：`data.kit_remove_components.product`。request_id、complexity 保留在 `data.kit_remove_components` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.RemoveKitComponents(pb.RemoveKitComponentsRequest(**{'data': {'sku': 'KIT', 'components': [{'sku': 'PART', 'customer_account_id': 'C'}]}}))
if response.code == 0:
    result = getattr(response.data, "kit_remove_components")
```


## 采购

### GetPurchaseOrder

查询指定采购订单。Query · `purchase_order` · [API 文档](https://developer.shiphero.com/schema/queries/purchase-order.html) · [EXAMPLES](https://developer.shiphero.com/examples/#purchase-order) · [静态语句](../shiphero_service/queries/purchase_order.graphql) · [返回索引](#全部接口)

**请求**　`GetPurchaseOrderRequest`　`id string`、`po_number string`、`analyze bool`

**响应**　`GetPurchaseOrderResponse` → `data.purchase_order`　`request_id string`、`complexity int32`、`data PurchaseWithItemsResponse`

按公开编号或采购单号查询采购详情。[Purchase Order 示例](https://developer.shiphero.com/examples/#purchase-order)。明细、附件、运单与关联分页各取前 2 条，保留各自游标。

```python
response = await stub.GetPurchaseOrder(pb.GetPurchaseOrderRequest(**{"po_number": "PO-100045"}))
if response.code == 0:
    result = response.data.purchase_order.data
```

### ListPurchaseOrders

查询采购订单列表。Query · `purchase_orders` · [API 文档](https://developer.shiphero.com/schema/queries/purchase-orders.html) · [EXAMPLES](https://developer.shiphero.com/examples/#purchase-orders) · [静态语句](../shiphero_service/queries/purchase_orders.graphql) · [返回索引](#全部接口)

**请求**　`ListPurchaseOrdersRequest`　`sku string`、`warehouse_id string`、`created_from string`、`created_to string`、`updated_from string`、`updated_to string`、`po_date_from string`、`po_date_to string`、`customer_account_id string`、`date_closed_from string`、`date_closed_to string`、`fulfillment_status string`、`po_number string`、`analyze bool`

**响应**　`ListPurchaseOrdersResponse` → `data.purchase_orders`　`request_id string`、`complexity int32`、`data PurchaseWithItemsConnectionResponse`

按采购单号、商品、仓库及时间范围查询采购单首页。按 [Purchase Orders 示例](https://developer.shiphero.com/examples/#purchase-orders) 主列表和嵌套分页各取前 2 条，updated_from 和 updated_to 过滤明细变更。

```python
response = await stub.ListPurchaseOrders(pb.ListPurchaseOrdersRequest(**{"warehouse_id": "V2FyZWhvdXNlOjExNzkw"}))
if response.code == 0:
    result = response.data.purchase_orders.data
```

### AddPurchaseOrderAttachment

添加采购单附件。Mutation · `purchase_order_add_attachment` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-add-attachment.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/purchase-order-add-attachment.html#mutation) · [静态语句](../shiphero_service/queries/purchase_order_add_attachment.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddPurchaseOrderAttachmentRequest` → `AddPurchaseOrderAttachmentInputRequest`　`po_id string`、`url string`、`description string`、`filename string`、`file_type string`

**固定必填字段**　`po_id`、`url`。条件必填项见操作说明。

**响应**　`AddPurchaseOrderAttachmentResponse` → `data.purchase_order_add_attachment`　`request_id string`、`complexity int32`、`attachment PurchaseOrderAttachmentResponse`

上传采购单附件。

```python
response = await stub.AddPurchaseOrderAttachment(pb.AddPurchaseOrderAttachmentRequest(**{"data": {"po_id": "P", "url": "https://example.com/resource"}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_add_attachment")
```

### CancelPurchaseOrder

取消采购单。Mutation · `purchase_order_cancel` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-cancel.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/purchase-order-cancel.html#mutation) · [静态语句](../shiphero_service/queries/purchase_order_cancel.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CancelPurchaseOrderRequest` → `CancelPurchaseOrderInputRequest`　`customer_account_id string`、`po_id string`

**固定必填字段**　`po_id`。条件必填项见操作说明。

**响应**　`CancelPurchaseOrderResponse` → `data.purchase_order_cancel`　`request_id string`、`complexity int32`、`purchase_order PurchaseWithItemsResponse`

取消采购单。

```python
response = await stub.CancelPurchaseOrder(pb.CancelPurchaseOrderRequest(**{"data": {"po_id": "P"}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_cancel")
```

### ClosePurchaseOrder

关闭采购单。Mutation · `purchase_order_close` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-close.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/purchase-order-close.html#mutation) · [静态语句](../shiphero_service/queries/purchase_order_close.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`ClosePurchaseOrderRequest` → `ClosePurchaseOrderInputRequest`　`customer_account_id string`、`po_id string`

**固定必填字段**　`po_id`。条件必填项见操作说明。

**响应**　`ClosePurchaseOrderResponse` → `data.purchase_order_close`　`request_id string`、`complexity int32`、`purchase_order PurchaseWithItemsResponse`

关闭采购单。

```python
response = await stub.ClosePurchaseOrder(pb.ClosePurchaseOrderRequest(**{"data": {"po_id": "P"}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_close")
```

### CreatePurchaseOrder

创建采购单。Mutation · `purchase_order_create` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#purchase-order-1) · [静态语句](../shiphero_service/queries/purchase_order_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreatePurchaseOrderRequest` → `CreatePurchaseOrderInputRequest`　`customer_account_id string`、`po_number string`、`subtotal string`、`shipping_price string`、`total_price string`、`warehouse_id string`、`line_items CreatePurchaseOrderLineItemInputRequest[]`、`po_date string`、`ship_date string`、`po_note string`、`fulfillment_status string`、`discount string`、`vendor_id string`、`warehouse string`、`packing_note string`、`description string`、`partner_order_number string`、`tax string`、`tracking_number string`、`attachments CreatePurchaseOrderAttachmentInputRequest[]`、`origin_of_shipment string`

**固定必填字段**　`po_number`、`subtotal`、`shipping_price`、`total_price`、`warehouse_id`、`line_items`。条件必填项见操作说明。

**响应**　`CreatePurchaseOrderResponse` → `data.purchase_order_create`　`request_id string`、`complexity int32`、`purchase_order PurchaseWithItemsResponse`

创建采购单及采购明细。[采购单创建示例](https://developer.shiphero.com/examples/#purchase-order-1)。

```python
response = await stub.CreatePurchaseOrder(pb.CreatePurchaseOrderRequest(**{"data": {"po_number": "PO", "subtotal": "5", "shipping_price": "0", "total_price": "5", "warehouse_id": "W", "line_items": [{"sku": "S", "quantity": 5, "expected_weight_in_lbs": "1", "price": "1"}]}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_create")
```

### SetPurchaseOrderFulfillmentStatus

设置采购履约状态。Mutation · `purchase_order_set_fulfillment_status` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-set-fulfillment-status.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/purchase-order-set-fulfillment-status.html#mutation) · [静态语句](../shiphero_service/queries/purchase_order_set_fulfillment_status.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`SetPurchaseOrderFulfillmentStatusRequest` → `SetPurchaseOrderFulfillmentStatusInputRequest`　`customer_account_id string`、`po_id string`、`status string`

**固定必填字段**　`po_id`、`status`。条件必填项见操作说明。

**响应**　`SetPurchaseOrderFulfillmentStatusResponse` → `data.purchase_order_set_fulfillment_status`　`request_id string`、`complexity int32`、`purchase_order PurchaseWithItemsResponse`

设置采购单履约状态。设置 closed 或 canceled 将关闭或取消采购单。

```python
response = await stub.SetPurchaseOrderFulfillmentStatus(pb.SetPurchaseOrderFulfillmentStatusRequest(**{"data": {"po_id": "P", "status": "pending"}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_set_fulfillment_status")
```

### UpdatePurchaseOrder

更新采购单。Mutation · `purchase_order_update` · [API 文档](https://developer.shiphero.com/schema/mutations/purchase-order-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/purchase-order-update.html#mutation) · [静态语句](../shiphero_service/queries/purchase_order_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdatePurchaseOrderRequest` → `UpdatePurchaseOrderInputRequest`　`customer_account_id string`、`po_id string`、`packing_note string`、`po_note string`、`description string`、`partner_order_number string`、`discount string`、`tax string`、`line_items UpdatePurchaseOrderLineItemInputRequest[]`、`shipping_method string`、`shipping_carrier string`、`shipping_name string`、`shipping_price string`、`tracking_number string`、`pdf string`、`payment_method string`、`payment_due_by string`、`payment_note string`、`po_date string`、`clear_po_date bool`、`ship_date string`、`clear_ship_date bool`

**固定必填字段**　`po_id`。条件必填项见操作说明。

**响应**　`UpdatePurchaseOrderResponse` → `data.purchase_order_update`　`request_id string`、`complexity int32`、`purchase_order PurchaseWithItemsResponse`

更新采购单和明细。clear_ship_date 为 true 时上游优先清除发货日期。

```python
response = await stub.UpdatePurchaseOrder(pb.UpdatePurchaseOrderRequest(**{"data": {"po_id": "P", "clear_ship_date": False, "line_items": [{"sku": "S", "quantity_received": 0}]}}))
if response.code == 0:
    result = getattr(response.data, "purchase_order_update")
```

## 退换货

### GetReturn

查询指定退货单。Query · `return` · [API 文档](https://developer.shiphero.com/schema/queries/return.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/return.html#query) · [静态语句](../shiphero_service/queries/return.graphql) · [返回索引](#全部接口)

**请求**　`GetReturnRequest`　`id string`、`analyze bool`

**响应**　`GetReturnResponse` → `data.return`　`request_id string`、`complexity int32`、`data ReturnWithItemsResponse`

按退货编号查询退货详情。Python 用 getattr 保留 return 字段。订单明细前 10 条，深层商品前 2 条，换货关联订单返回详情，后续循环引用保留摘要。

```python
response = await stub.GetReturn(pb.GetReturnRequest(**{"id": "UmVjb3JkOjEyMzQ=", "analyze": False}))
if response.code == 0:
    result = getattr(response.data, "return").data
```

### GetReturnExchange

查询退货关联换货信息。Query · `return_exchange` · [API 文档](https://developer.shiphero.com/schema/queries/return-exchange.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/return-exchange.html#query) · [静态语句](../shiphero_service/queries/return_exchange.graphql) · [返回索引](#全部接口)

**请求**　`GetReturnExchangeRequest`　`id string`、`analyze bool`

**响应**　`GetReturnExchangeResponse` → `data.return_exchange`　`request_id string`、`complexity int32`、`data ReturnExchangeDetailResponse`

按换货编号查询换货订单及原退货单。关联订单明细前 10 条，深层商品前 2 条，反向循环按摘要展开。

```python
response = await stub.GetReturnExchange(pb.GetReturnExchangeRequest(**{"id": "UmVjb3JkOjEyMzQ=", "analyze": False}))
if response.code == 0:
    result = getattr(response.data, "return_exchange").data
```

### ListReturns

查询退货单列表。Query · `returns` · [API 文档](https://developer.shiphero.com/schema/queries/returns.html) · [EXAMPLES](https://developer.shiphero.com/examples/#returns) · [静态语句](../shiphero_service/queries/returns.graphql) · [返回索引](#全部接口)

**请求**　`ListReturnsRequest`　`order_id string`、`warehouse_id string`、`date_from string`、`date_to string`、`updated_from string`、`updated_to string`、`customer_account_id string`、`tracking_number string`、`analyze bool`

**响应**　`ListReturnsResponse` → `data.returns`　`request_id string`、`complexity int32`、`data ReturnWithExchangesConnectionResponse`

按订单、仓库、客户、运单号和时间范围查询退货首页。[Returns 示例](https://developer.shiphero.com/examples/#returns)。主列表使用默认页大小，关联订单明细前 10 条，商品前 2 条。

```python
response = await stub.ListReturns(pb.ListReturnsRequest(**{"order_id": "T3JkZXI6MTIzNA=="}))
if response.code == 0:
    result = getattr(response.data, "returns").data
```

### AddReturnAttachment

添加退货附件。Mutation · `return_add_attachment` · [API 文档](https://developer.shiphero.com/schema/mutations/return-add-attachment.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/return-add-attachment.html#mutation) · [静态语句](../shiphero_service/queries/return_add_attachment.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddReturnAttachmentRequest` → `AddReturnAttachmentInputRequest`　`return_id string`、`url string`、`filename string`、`file_type string`、`description string`、`return_item_id string`

**固定必填字段**　`return_id`、`url`。条件必填项见操作说明。

**响应**　`AddReturnAttachmentResponse` → `data.return_add_attachment`　`request_id string`、`complexity int32`、`return ReturnWithItemsResponse`

为退货单或退货明细添加附件。

```python
response = await stub.AddReturnAttachment(pb.AddReturnAttachmentRequest(**{"data": {"return_id": "R", "url": "https://example.com/resource"}}))
if response.code == 0:
    result = getattr(response.data, "return_add_attachment")
```

### CreateReturn

创建退货单。Mutation · `return_create` · [API 文档](https://developer.shiphero.com/schema/mutations/return-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#returns-1) · [静态语句](../shiphero_service/queries/return_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateReturnRequest` → `CreateReturnInputRequest`　`customer_account_id string`、`order_id string`、`warehouse_id string`、`return_reason string`、`label_type string`、`label_cost string`、`address AddressInputRequest`、`dimensions DimensionsInputRequest`、`shipping_carrier string`、`shipping_method string`、`line_items CreateReturnLineItemInputRequest[]`、`email_customer_return_label bool`、`tracking_number string`、`create_label bool`、`partner_id string`、`display_issue_refund bool`、`return_pickup_datetime string`、`dont_allocate_exchange_until_return_release bool`

**固定必填字段**　`order_id`、`warehouse_id`、`return_reason`、`label_type`、`label_cost`、`address`、`dimensions`、`shipping_carrier`、`shipping_method`、`line_items`。条件必填项见操作说明。

**响应**　`CreateReturnResponse` → `data.return_create`　`request_id string`、`complexity int32`、`return ReturnWithItemsResponse`

创建退货单及明细。[退货创建示例](https://developer.shiphero.com/examples/#returns-1)。

```python
response = await stub.CreateReturn(pb.CreateReturnRequest(**{"data": {"order_id": "O", "warehouse_id": "W", "return_reason": "size", "label_type": "FREE", "label_cost": "0", "address": {"country": "US"}, "dimensions": {"weight": "1"}, "shipping_carrier": "ups", "shipping_method": "Ground", "line_items": [{"sku": "A", "quantity": 1, "return_reason": "size"}], "create_label": False, "email_customer_return_label": False}}))
if response.code == 0:
    result = getattr(response.data, "return_create")
```

### CreateReturnExchange

创建换货业务。Mutation · `return_create_exchange` · [API 文档](https://developer.shiphero.com/schema/mutations/return-create-exchange.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/return-create-exchange.html#mutation) · [静态语句](../shiphero_service/queries/return_create_exchange.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateReturnExchangeRequest` → `CreateReturnExchangeInputRequest`　`customer_account_id string`、`return_id string`、`exchange_items CreateExchangeItemRequest[]`、`dont_allocate_exchange_until_return_release bool`

**固定必填字段**　`return_id`、`exchange_items`。条件必填项见操作说明。

**响应**　`CreateReturnExchangeResponse` → `data.return_create_exchange`　`request_id string`、`complexity int32`、`return_exchange ReturnExchangeDetailResponse`

为退货单创建换货订单。

```python
response = await stub.CreateReturnExchange(pb.CreateReturnExchangeRequest(**{"data": {"return_id": "R", "exchange_items": [{"return_item_id": "L", "exchange_product_sku": "X", "quantity": 1}]}}))
if response.code == 0:
    result = getattr(response.data, "return_create_exchange")
```

### ReceiveReturnLineItem

接收退货商品明细。Mutation · `return_receive_line_item` · [API 文档](https://developer.shiphero.com/schema/mutations/return-receive-line-item.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/return-receive-line-item.html#mutation) · [静态语句](../shiphero_service/queries/return_receive_line_item.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`ReceiveReturnLineItemRequest` → `ReceiveReturnLineItemInputRequest`　`return_id string`、`return_line_item_id string`、`quantity_received int32`、`restock_quantity int32`、`warehouse_id string`、`bin_id string`、`lot_id string`

**固定必填字段**　`return_id`、`return_line_item_id`、`quantity_received`、`warehouse_id`。条件必填项见操作说明。

**响应**　`ReceiveReturnLineItemResponse` → `data.return_receive_line_item`　`request_id string`、`complexity int32`、`return ReturnWithItemsResponse`

接收指定退货明细并按参数回补库存。

```python
response = await stub.ReceiveReturnLineItem(pb.ReceiveReturnLineItemRequest(**{"data": {"return_id": "R", "return_line_item_id": "L", "quantity_received": 2, "warehouse_id": "W", "restock_quantity": 0}}))
if response.code == 0:
    result = getattr(response.data, "return_receive_line_item")
```

### UpdateReturnStatus

更新退货状态。Mutation · `return_update_status` · [API 文档](https://developer.shiphero.com/schema/mutations/return-update-status.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/return-update-status.html#mutation) · [静态语句](../shiphero_service/queries/return_update_status.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateReturnStatusRequest` → `UpdateReturnStatusInputRequest`　`return_id string`、`status string`

**固定必填字段**　`return_id`、`status`。条件必填项见操作说明。

**响应**　`UpdateReturnStatusResponse` → `data.return_update_status`　`request_id string`、`complexity int32`、`return ReturnWithItemsResponse`

更新退货单状态。

```python
response = await stub.UpdateReturnStatus(pb.UpdateReturnStatusRequest(**{"data": {"return_id": "R", "status": "pending"}}))
if response.code == 0:
    result = getattr(response.data, "return_update_status")
```

## 发货

### GetShipment

查询指定发货记录。Query · `shipment` · [API 文档](https://developer.shiphero.com/schema/queries/shipment.html) · [EXAMPLES](https://developer.shiphero.com/examples/#shipment) · [静态语句](../shiphero_service/queries/shipment.graphql) · [返回索引](#全部接口)

**请求**　`GetShipmentRequest`　`id string`、`analyze bool`

**响应**　`GetShipmentResponse` → `data.shipment`　`request_id string`、`complexity int32`、`data ShipmentWithItemsResponse`

按货件公开编号查询发货详情。[Shipment 示例](https://developer.shiphero.com/examples/#shipment)。明细前 10 条，商品前 2 条，运单关联订单展开到订单详情，后续循环引用保留摘要。

```python
response = await stub.GetShipment(pb.GetShipmentRequest(**{"id": "U2hpcG1lbnQ6ODAxOTAwMTc="}))
if response.code == 0:
    result = getattr(response.data, "shipment").data
```

### ListShipments

查询发货记录列表。Query · `shipments` · [API 文档](https://developer.shiphero.com/schema/queries/shipments.html) · [EXAMPLES](https://developer.shiphero.com/examples/#shipments) · [静态语句](../shiphero_service/queries/shipments.graphql) · [返回索引](#全部接口)

**请求**　`ListShipmentsRequest`　`ids string[]`、`customer_account_id string`、`order_id string`、`date_from string`、`date_to string`、`order_date_from string`、`order_date_to string`、`tracking_number string`、`alternate_tracking_id string`、`voided bool`、`analyze bool`

**响应**　`ListShipmentsResponse` → `data.shipments`　`request_id string`、`complexity int32`、`data ShipmentWithLabelsConnectionResponse`

根据订单、时间、运单和作废状态查询发货首页。按 [Shipments 示例](https://developer.shiphero.com/examples/#shipments) 使用默认页大小，保留总数。明细前 10 条，商品前 2 条。

```python
response = await stub.ListShipments(pb.ListShipmentsRequest(**{"order_id": "141683690", "voided": False}))
if response.code == 0:
    result = getattr(response.data, "shipments").data
```

### GetShippingPlan

查询运输计划信息。Query · `shipping_plan` · [API 文档](https://developer.shiphero.com/schema/queries/shipping-plan.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/shipping-plan.html#query) · [静态语句](../shiphero_service/queries/shipping_plan.graphql) · [返回索引](#全部接口)

**请求**　`GetShippingPlanRequest`　`id string`、`analyze bool`

**响应**　`GetShippingPlanResponse` → `data.shipping_plan`　`request_id string`、`complexity int32`、`data PlanWithProductsResponse`

按编号查询运输计划及明细、包裹、托盘和运单。明细、包裹、托盘与运单使用默认页大小，商品关联分页前 2 条。

```python
response = await stub.GetShippingPlan(pb.GetShippingPlanRequest(**{"id": "UmVjb3JkOjEyMzQ=", "analyze": False}))
if response.code == 0:
    result = getattr(response.data, "shipping_plan").data
```

### CreateShipment

创建发货记录。Mutation · `shipment_create` · [API 文档](https://developer.shiphero.com/schema/mutations/shipment-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#shipment-1) · [静态语句](../shiphero_service/queries/shipment_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateShipmentRequest` → `CreateShipmentInputRequest`　`customer_account_id string`、`order_id string`、`warehouse_id string`、`address AddressInputRequest`、`line_items CreateShipmentLineItemInputRequest[]`、`labels CreateShipmentShippingLabelInputRequest[]`、`notify_customer_via_shiphero bool`、`notify_customer_via_store bool`、`shipped_off_shiphero bool`、`profile string`

**固定必填字段**　`order_id`、`warehouse_id`、`address`、`line_items`。条件必填项见操作说明。

**响应**　`CreateShipmentResponse` → `data.shipment_create`　`request_id string`、`complexity int32`、`shipment ShipmentWithItemsResponse`

创建货件及可选配送面单。[发货示例](https://developer.shiphero.com/examples/#shipment-1)。

```python
response = await stub.CreateShipment(pb.CreateShipmentRequest(**{"data": {"order_id": "O", "warehouse_id": "W", "address": {"country": "US"}, "line_items": [{"line_item_id": "L", "quantity": 1}], "notify_customer_via_store": False, "notify_customer_via_shiphero": False}}))
if response.code == 0:
    result = getattr(response.data, "shipment_create")
```

### CreateShipmentShippingLabel

创建发货物流面单。Mutation · `shipment_create_shipping_label` · [API 文档](https://developer.shiphero.com/schema/mutations/shipment-create-shipping-label.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipment-create-shipping-label.html#mutation) · [静态语句](../shiphero_service/queries/shipment_create_shipping_label.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateShipmentShippingLabelRequest` → `CreateShippingLabelInputRequest`　`customer_account_id string`、`carrier string`、`shipping_name string`、`shipping_method string`、`cost string`、`address AddressInputRequest`、`dimensions DimensionsInputRequest`、`label CreateLabelResourceInputRequest`、`line_item_ids string[]`、`tracking_number string`、`shipment_id string`

**固定必填字段**　`carrier`、`shipping_name`、`shipping_method`、`cost`、`address`、`dimensions`、`label`、`line_item_ids`、`shipment_id`。条件必填项见操作说明。

**响应**　`CreateShipmentShippingLabelResponse` → `data.shipment_create_shipping_label`　`request_id string`、`complexity int32`、`shipping_label LabelWithItemsResponse`

为指定货件创建配送面单。[面单链接要求](https://developer.shiphero.com/examples/#shipment-1)。同一明细只能关联一张未作废面单。

```python
response = await stub.CreateShipmentShippingLabel(pb.CreateShipmentShippingLabelRequest(**{"data": {"carrier": "ups", "shipping_name": "UPS Ground", "shipping_method": "Ground", "cost": "0.00", "address": {"country": "US"}, "dimensions": {"weight": "1"}, "label": {"pdf_location": "https://example.com/a.pdf"}, "line_item_ids": ["L"], "shipment_id": "S"}}))
if response.code == 0:
    result = getattr(response.data, "shipment_create_shipping_label")
```

### CreateShippingPlan

创建运输计划。mutation · `shipping_plan_create` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-plan-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-plan-create.html#mutation) · [静态语句](../shiphero_service/queries/shipping_plan_create.graphql)

warehouse_id、line_items 必填，line_items 中 product_name、sku、quantity 必填；packages 的每项 line_items 必填，包内 SKU/数量均必填。两个数组依 Schema 为一层，不能照抄网页双层伪 JSON。可选 pallet 使用 PalletData，不存在示例中的 id 字段；quantity 必填，普通托盘 1–1000，floor_loaded=true 时允许 0–1000，kind 为 ftl/ltl/container，page_size 为 4x6/letter。金额按官方 String 保留，默认值交由上游处理。返回完整 shipping_plan、明细/包裹/托盘/跟踪号连接与官方关联，循环关系有限展开。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateShippingPlanInput!` | 必填 |
| `data.subtotal` | `String` | 可省略，可为 null；上游默认 "0.00" |
| `data.shipping_price` | `String` | 可省略，可为 null；上游默认 "0.00" |
| `data.total_price` | `String` | 可省略，可为 null；上游默认 "0.00" |
| `data.warehouse_id` | `String!` | 必填 |
| `data.warehouse_note` | `String` | 可省略，可为 null |
| `data.vendor_po_number` | `String` | 可省略，可为 null |
| `data.line_items` | `[LineItemInput]!` | 必填 |
| `data.line_items[].product_name` | `String!` | 必填 |
| `data.line_items[].sku` | `String!` | 必填 |
| `data.line_items[].quantity` | `Int!` | 必填 |
| `data.packages` | `[PackageInput]` | 可省略，可为 null |
| `data.packages[].line_items` | `[PackageLineItemInput]!` | 必填 |
| `data.packages[].line_items[].sku` | `String!` | 必填 |
| `data.packages[].line_items[].quantity` | `Int!` | 必填 |
| `data.pallet` | `PalletData` | 可省略，可为 null |
| `data.pallet.quantity` | `Int!` | 必填 |
| `data.pallet.kind` | `String` | 可省略，可为 null；上游默认 "ftl" |
| `data.pallet.page_size` | `String` | 可省略，可为 null；上游默认 "letter" |
| `data.pallet.floor_loaded` | `Boolean` | 可省略，可为 null；上游默认 false |

响应入口：`data.shipping_plan_create.shipping_plan`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateShippingPlan(ParseDict({'data': {'warehouse_id': 'W', 'line_items': [{'product_name': 'Test product', 'sku': 'SKU', 'quantity': 1}], 'packages': [{'line_items': [{'sku': 'SKU', 'quantity': 1}]}], 'pallet': {'quantity': 0, 'floor_loaded': True, 'kind': 'ltl', 'page_size': '4x6'}, 'subtotal': '0.00', 'shipping_price': '0.00', 'total_price': '0.00'}}, pb.CreateShippingPlanRequest()))
if response.code == 0:
    result = response.data.shipping_plan_create
```


## 供应商

### ListVendors

查询供应商资料。Query · `vendors` · [API 文档](https://developer.shiphero.com/schema/queries/vendors.html) · [EXAMPLES](https://developer.shiphero.com/examples/#vendors) · [静态语句](../shiphero_service/queries/vendors.graphql) · [返回索引](#全部接口)

**请求**　`ListVendorsRequest`　`analyze bool`

**响应**　`ListVendorsResponse` → `data.vendors`　`request_id string`、`complexity int32`、`data VendorConnectionResponse`

查询供应商首页及地址。按 [Vendors 示例](https://developer.shiphero.com/examples/#vendors) 取前 10 条。

```python
response = await stub.ListVendors(pb.ListVendorsRequest(**{"analyze": False}))
if response.code == 0:
    result = getattr(response.data, "vendors").data
```

### AddVendorProduct

建立供应商商品关联。Mutation · `vendor_add_product` · [API 文档](https://developer.shiphero.com/schema/mutations/vendor-add-product.html) · [EXAMPLES](https://developer.shiphero.com/examples/#vendor-add-remove-product) · [静态语句](../shiphero_service/queries/vendor_add_product.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AddVendorProductRequest` → `AddProductToVendorInputRequest`　`customer_account_id string`、`vendor_id string`、`sku string`、`manufacturer_sku string`、`price string`

**固定必填字段**　`vendor_id`、`sku`。条件必填项见操作说明。

**响应**　`AddVendorProductResponse` → `data.vendor_add_product`　`request_id string`、`complexity int32`

为供应商关联商品。[供应商商品示例](https://developer.shiphero.com/examples/#vendor-add-remove-product)。

```python
response = await stub.AddVendorProduct(pb.AddVendorProductRequest(**{"data": {"vendor_id": "VmVuZG9yOjMxOTcxOA==", "sku": "45933041"}}))
if response.code == 0:
    result = getattr(response.data, "vendor_add_product")
```

### CreateVendor

创建供应商。Mutation · `vendor_create` · [API 文档](https://developer.shiphero.com/schema/mutations/vendor-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#vendor) · [静态语句](../shiphero_service/queries/vendor_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateVendorRequest` → `CreateVendorInputRequest`　`customer_account_id string`、`name string`、`email string`、`account_number string`、`address AddressInputRequest`、`currency string`、`internal_note string`、`default_po_note string`、`logo string`、`partner_vendor_id int32`

**固定必填字段**　`name`、`email`。条件必填项见操作说明。

**响应**　`CreateVendorResponse` → `data.vendor_create`　`request_id string`、`complexity int32`、`vendor VendorResponse`

创建供应商。[供应商创建示例](https://developer.shiphero.com/examples/#vendor)。

```python
response = await stub.CreateVendor(pb.CreateVendorRequest(**{"data": {"name": "Acme", "email": "customer@example.com", "partner_vendor_id": 0}}))
if response.code == 0:
    result = getattr(response.data, "vendor_create")
```

### DeleteVendor

删除供应商。Mutation · `vendor_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/vendor-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/vendor-delete.html#mutation) · [静态语句](../shiphero_service/queries/vendor_delete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteVendorRequest` → `DeleteVendorInputRequest`　`customer_account_id string`、`vendor_id string`

**固定必填字段**　`vendor_id`。条件必填项见操作说明。

**响应**　`DeleteVendorResponse` → `data.vendor_delete`　`request_id string`、`complexity int32`

按编号删除供应商。

```python
response = await stub.DeleteVendor(pb.DeleteVendorRequest(**{"data": {"vendor_id": "V"}}))
if response.code == 0:
    result = getattr(response.data, "vendor_delete")
```

### RemoveVendorProduct

移除供应商商品关联。Mutation · `vendor_remove_product` · [API 文档](https://developer.shiphero.com/schema/mutations/vendor-remove-product.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/vendor-remove-product.html#mutation) · [静态语句](../shiphero_service/queries/vendor_remove_product.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`RemoveVendorProductRequest` → `RemoveProductFromVendorInputRequest`　`customer_account_id string`、`vendor_id string`、`sku string`

**固定必填字段**　`vendor_id`、`sku`。条件必填项见操作说明。

**响应**　`RemoveVendorProductResponse` → `data.vendor_remove_product`　`request_id string`、`complexity int32`

解除供应商和商品关联。

```python
response = await stub.RemoveVendorProduct(pb.RemoveVendorProductRequest(**{"data": {"vendor_id": "V", "sku": "S"}}))
if response.code == 0:
    result = getattr(response.data, "vendor_remove_product")
```

## 仓库

### ListWarehouseProducts

查询仓库维度商品及库存信息。Query · `warehouse_products` · [API 文档](https://developer.shiphero.com/schema/queries/warehouse-products.html) · [EXAMPLES](https://developer.shiphero.com/examples/#warehouse-products) · [静态语句](../shiphero_service/queries/warehouse_products.graphql) · [返回索引](#全部接口)

**请求**　`ListWarehouseProductsRequest`　`ids string[]`、`warehouse_id string`、`active bool`、`sku string`、`customer_account_id string`、`created_from string`、`created_to string`、`updated_from string`、`updated_to string`、`analyze bool`

**响应**　`ListWarehouseProductsResponse` → `data.warehouse_products`　`request_id string`、`complexity int32`、`data StockedProductConnectionResponse`

按仓库、商品、客户及变更时间查询仓库商品首页。按 [Warehouse products 示例](https://developer.shiphero.com/examples/#warehouse-products) 主列表与关联分页各取前 2 条。

```python
response = await stub.ListWarehouseProducts(pb.ListWarehouseProductsRequest(**{"warehouse_id": "V2FyZWhvdXNlOjgwNzU=", "active": False}))
if response.code == 0:
    result = getattr(response.data, "warehouse_products").data
```

### UpdateWarehouseProduct

更新仓库商品属性。Mutation · `warehouse_product_update` · [API 文档](https://developer.shiphero.com/schema/mutations/warehouse-product-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/warehouse-product-update.html#mutation) · [静态语句](../shiphero_service/queries/warehouse_product_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateWarehouseProductRequest` → `UpdateWarehouseProductInputRequest`　`customer_account_id string`、`sku string`、`warehouse_id string`、`on_hand int32`、`inventory_bin string`、`inventory_overstock_bin string`、`reserve_inventory int32`、`replenishment_level int32`、`replenishment_max_level int32`、`replenishment_increment int32`、`reorder_level int32`、`reorder_amount int32`、`price string`、`value string`、`value_currency string`、`active bool`、`customs_value string`

**固定必填字段**　`sku`、`warehouse_id`。条件必填项见操作说明。

**响应**　`UpdateWarehouseProductResponse` → `data.warehouse_product_update`　`request_id string`、`complexity int32`、`warehouse_product ProductWithLocationsResponse`

更新单个仓库中的商品配置。

```python
response = await stub.UpdateWarehouseProduct(pb.UpdateWarehouseProductRequest(**{"data": {"sku": "S", "warehouse_id": "W", "price": "19.9900", "on_hand": 0, "active": False}}))
if response.code == 0:
    result = getattr(response.data, "warehouse_product_update")
```

### CreateWarehouse

创建仓库。mutation · `warehouse_create` · [API 文档](https://developer.shiphero.com/schema/mutations/warehouse-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/warehouse-create.html#mutation) · [静态语句](../shiphero_service/queries/warehouse_create.graphql)

invoice_address、label_address 必填，地址内 name、address1、city、state、zip、country 必填。identifier 的 GraphQL 类型虽为 String!，但官方默认值为 Primary，因此允许省略，拒绝显式 null；language 默认 EN，timezone 使用 IANA 名称。其余默认值由上游处理。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateWarehouseInput!` | 必填 |
| `data.identifier` | `String!` | 可省略；上游默认 "Primary" |
| `data.invoice_address` | `CreateWarehouseAddressInput!` | 必填 |
| `data.invoice_address.name` | `String!` | 必填 |
| `data.invoice_address.address1` | `String!` | 必填 |
| `data.invoice_address.address2` | `String` | 可省略，可为 null |
| `data.invoice_address.city` | `String!` | 必填 |
| `data.invoice_address.state` | `String!` | 必填 |
| `data.invoice_address.zip` | `String!` | 必填 |
| `data.invoice_address.country` | `String!` | 必填 |
| `data.label_address` | `CreateWarehouseAddressInput!` | 必填 |
| `data.label_address.name` | `String!` | 必填 |
| `data.label_address.address1` | `String!` | 必填 |
| `data.label_address.address2` | `String` | 可省略，可为 null |
| `data.label_address.city` | `String!` | 必填 |
| `data.label_address.state` | `String!` | 必填 |
| `data.label_address.zip` | `String!` | 必填 |
| `data.label_address.country` | `String!` | 必填 |
| `data.phone_number` | `String` | 可省略，可为 null |
| `data.invoice_email` | `String` | 可省略，可为 null |
| `data.invoice_note` | `String` | 可省略，可为 null |
| `data.language` | `WarehouseInvoiceLanguage` | 可省略，可为 null；EN, DA, DE, NL, FR, NO, ES |
| `data.timezone` | `String` | 可省略，可为 null |
| `data.manual_order_prefix` | `String` | 可省略，可为 null |
| `data.show_phone_on_invoice` | `Boolean` | 可省略，可为 null |
| `data.only_pick_orders_with_required_ship_date_today_or_earlier` | `Boolean` | 可省略，可为 null |
| `data.exclude_stock_from_available_to_sell` | `Boolean` | 可省略，可为 null |

响应入口：`data.warehouse_create.warehouse`。request_id、complexity 保留在 `data.warehouse_create` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.CreateWarehouse(pb.CreateWarehouseRequest(**{'data': {'invoice_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'label_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'language': 'EN', 'timezone': 'America/New_York', 'show_phone_on_invoice': False, 'exclude_stock_from_available_to_sell': False}}))
if response.code == 0:
    result = getattr(response.data, "warehouse_create")
```


### DeleteWarehouseProduct

删除仓库商品关联。mutation · `warehouse_product_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/warehouse-product-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/warehouse-product-delete.html#mutation) · [静态语句](../shiphero_service/queries/warehouse_product_delete.graphql)

sku、warehouse_id 必填，移除指定仓库的商品关联，customer_account_id 可指定客户上下文；成功根节点只包含 request_id 和 complexity，官方没有 ok 或商品返回对象。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteWarehouseProductInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.sku` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |

响应入口：`data.warehouse_product_delete.request_id`、`data.warehouse_product_delete.complexity`（官方无业务返回字段）。request_id、complexity 保留在 `data.warehouse_product_delete` 下。

```python
response = await stub.DeleteWarehouseProduct(pb.DeleteWarehouseProductRequest(**{'data': {'sku': 'SKU', 'warehouse_id': 'W'}}))
if response.code == 0:
    result = getattr(response.data, "warehouse_product_delete")
```


### CreateWarehouseProfile

创建仓库配置档案。mutation · `warehouse_profile_create` · [API 文档](https://developer.shiphero.com/schema/mutations/warehouse-profile-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#warehouse-profile-create) · [静态语句](../shiphero_service/queries/warehouse_profile_create.graphql)

warehouse_id、profile、invoice_address、label_address 必填。来源须是当前账户的 active 实体仓库且 profile 为 default；该接口不接受 customer_account_id。新 profile 去除首尾空白后最长 40 字符，不能为 default。manual_order_prefix 最长 10 字符。logo 必须为公开 HTTPS 图片，下载、PNG/JPEG、5 MB 及权限检查由上游执行。EXAMPLES 的 on ly_pick_orders... 是拼写错误，采用 Schema 中完整字段 only_pick_orders_with_required_ship_date_today_or_earlier。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WarehouseProfileCreateInput!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.profile` | `String!` | 必填 |
| `data.invoice_address` | `WarehouseProfileAddressInput!` | 必填 |
| `data.invoice_address.name` | `String!` | 必填 |
| `data.invoice_address.address1` | `String!` | 必填 |
| `data.invoice_address.address2` | `String` | 可省略，可为 null |
| `data.invoice_address.city` | `String!` | 必填 |
| `data.invoice_address.state` | `String!` | 必填 |
| `data.invoice_address.zip` | `String!` | 必填 |
| `data.invoice_address.country` | `String!` | 必填 |
| `data.label_address` | `WarehouseProfileAddressInput!` | 必填 |
| `data.label_address.name` | `String!` | 必填 |
| `data.label_address.address1` | `String!` | 必填 |
| `data.label_address.address2` | `String` | 可省略，可为 null |
| `data.label_address.city` | `String!` | 必填 |
| `data.label_address.state` | `String!` | 必填 |
| `data.label_address.zip` | `String!` | 必填 |
| `data.label_address.country` | `String!` | 必填 |
| `data.phone_number` | `String` | 可省略，可为 null |
| `data.invoice_email` | `String` | 可省略，可为 null |
| `data.invoice_note` | `String` | 可省略，可为 null |
| `data.invoice_logo_url` | `String` | 可省略，可为 null |
| `data.language` | `String` | 可省略，可为 null |
| `data.manual_order_prefix` | `String` | 可省略，可为 null |
| `data.show_phone_on_invoice` | `Boolean` | 可省略，可为 null |
| `data.only_pick_orders_with_required_ship_date_today_or_earlier` | `Boolean` | 可省略，可为 null |
| `data.exclude_stock_from_available_to_sell` | `Boolean` | 可省略，可为 null |

响应入口：`data.warehouse_profile_create.warehouse_profile`。request_id、complexity 保留在 `data.warehouse_profile_create` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.CreateWarehouseProfile(pb.CreateWarehouseProfileRequest(**{'data': {'warehouse_id': 'W', 'profile': 'Retail', 'invoice_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'label_address': {'name': 'Company', 'address1': '123 Test Street', 'city': 'New York', 'state': 'NY', 'zip': '10001', 'country': 'US'}, 'show_phone_on_invoice': False}}))
if response.code == 0:
    result = getattr(response.data, "warehouse_profile_create")
```


## Webhook

### ListWebhooks

查询事件回调配置列表。Query · `webhooks` · [API 文档](https://developer.shiphero.com/schema/queries/webhooks.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/webhooks.html#query) · [静态语句](../shiphero_service/queries/webhooks.graphql) · [返回索引](#全部接口)

**请求**　`ListWebhooksRequest`　`customer_account_id string`、`analyze bool`

**响应**　`ListWebhooksResponse` → `data.webhooks`　`request_id string`、`complexity int32`、`data WebhookConnectionResponse`

按客户查询回调订阅首页。使用默认页大小，保留游标。响应含签名密钥，避免记录完整响应。

```python
response = await stub.ListWebhooks(pb.ListWebhooksRequest(**{"customer_account_id": "QWNjb3VudDoxMjM0"}))
if response.code == 0:
    result = getattr(response.data, "webhooks").data
```

### ListWebhooksCallLogs

查询事件回调调用日志。Query · `webhooks_call_logs` · [API 文档](https://developer.shiphero.com/schema/queries/webhooks-call-logs.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/webhooks-call-logs.html#query) · [静态语句](../shiphero_service/queries/webhooks_call_logs.graphql) · [返回索引](#全部接口)

**请求**　`ListWebhooksCallLogsRequest`　`webhook_id string`、`date_from string`、`date_to string`、`first int32`、`after string`、`analyze bool`

**响应**　`ListWebhooksCallLogsResponse` → `data.webhooks_call_logs`　`request_id string`、`complexity int32`、`data WebhookCallLogPageResponse`

按订阅和UTC时间范围查询回调日志。时间范围最多一周，默认最近一小时。根节点 first 默认 10，最多 100，after 使用 page_info.end_cursor。

```python
response = await stub.ListWebhooksCallLogs(pb.ListWebhooksCallLogsRequest(**{"webhook_id": "V2ViaG9vazox", "first": 10, "after": "c"}))
if response.code == 0:
    result = getattr(response.data, "webhooks_call_logs").data
```

### CreateWebhook

创建事件订阅回调。Mutation · `webhook_create` · [API 文档](https://developer.shiphero.com/schema/mutations/webhook-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/webhook-create.html#mutation) · [静态语句](../shiphero_service/queries/webhook_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateWebhookRequest` → `CreateWebhookInputRequest`　`customer_account_id string`、`name string`、`url string`、`enabled bool`、`shop_name string`

**固定必填字段**　`name`、`url`。条件必填项见操作说明。

**响应**　`CreateWebhookResponse` → `data.webhook_create`　`request_id string`、`complexity int32`、`webhook WebhookResponse`

注册回调订阅。

```python
response = await stub.CreateWebhook(pb.CreateWebhookRequest(**{"data": {"name": "Order Shipped Webhook", "url": "https://example.com/resource", "enabled": False}}))
if response.code == 0:
    result = getattr(response.data, "webhook_create")
```

### DeleteWebhook

删除事件订阅。Mutation · `webhook_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/webhook-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/webhook-delete.html#mutation) · [静态语句](../shiphero_service/queries/webhook_delete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DeleteWebhookRequest` → `DeleteWebhookInputRequest`　`customer_account_id string`、`name string`、`shop_name string`

**固定必填字段**　`name`。条件必填项见操作说明。

**响应**　`DeleteWebhookResponse` → `data.webhook_delete`　`request_id string`、`complexity int32`

按名称删除回调订阅。多店铺存在同名订阅时传 shop_name。

```python
response = await stub.DeleteWebhook(pb.DeleteWebhookRequest(**{"data": {"name": "Order Shipped Webhook", "shop_name": "ExampleShop"}}))
if response.code == 0:
    result = getattr(response.data, "webhook_delete")
```

### DisableWebhook

禁用事件回调。Mutation · `webhook_disable` · [API 文档](https://developer.shiphero.com/schema/mutations/webhook-disable.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/webhook-disable.html#mutation) · [静态语句](../shiphero_service/queries/webhook_disable.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`DisableWebhookRequest` → `DisableWebhookInputRequest`　`webhook_id string`

**固定必填字段**　`webhook_id`。条件必填项见操作说明。

**响应**　`DisableWebhookResponse` → `data.webhook_disable`　`request_id string`、`complexity int32`、`webhook WebhookResponse`

按编号停用回调订阅。

```python
response = await stub.DisableWebhook(pb.DisableWebhookRequest(**{"data": {"webhook_id": "V2ViaG9vazoxMjM0"}}))
if response.code == 0:
    result = getattr(response.data, "webhook_disable")
```

### EnableWebhook

启用事件回调。Mutation · `webhook_enable` · [API 文档](https://developer.shiphero.com/schema/mutations/webhook-enable.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/webhook-enable.html#mutation) · [静态语句](../shiphero_service/queries/webhook_enable.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`EnableWebhookRequest` → `EnableWebhookInputRequest`　`webhook_id string`

**固定必填字段**　`webhook_id`。条件必填项见操作说明。

**响应**　`EnableWebhookResponse` → `data.webhook_enable`　`request_id string`、`complexity int32`、`webhook WebhookResponse`

按编号启用回调订阅。

```python
response = await stub.EnableWebhook(pb.EnableWebhookRequest(**{"data": {"webhook_id": "V2ViaG9vazoxMjM0"}}))
if response.code == 0:
    result = getattr(response.data, "webhook_enable")
```

### UpdateWebhookUrl

更新事件回调地址。Mutation · `webhook_update_url` · [API 文档](https://developer.shiphero.com/schema/mutations/webhook-update-url.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/webhook-update-url.html#mutation) · [静态语句](../shiphero_service/queries/webhook_update_url.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateWebhookUrlRequest` → `UpdateUrlWebhookInputRequest`　`webhook_id string`、`new_url string`

**固定必填字段**　`webhook_id`、`new_url`。条件必填项见操作说明。

**响应**　`UpdateWebhookUrlResponse` → `data.webhook_update_url`　`request_id string`、`complexity int32`、`webhook WebhookResponse`

更新订阅回调地址。

```python
response = await stub.UpdateWebhookUrl(pb.UpdateWebhookUrlRequest(**{"data": {"webhook_id": "V2ViaG9vazoxMjM0", "new_url": "https://example.com/resource"}}))
if response.code == 0:
    result = getattr(response.data, "webhook_update_url")
```

## 批发订单

### GetWholesaleOrder

查询指定批发订单。Query · `wholesale_order` · [API 文档](https://developer.shiphero.com/schema/queries/wholesale-order.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/wholesale-order.html#query) · [静态语句](../shiphero_service/queries/wholesale_order.graphql) · [返回索引](#全部接口)

**请求**　`GetWholesaleOrderRequest`　`id string`、`order_id string`、`analyze bool`

**响应**　`GetWholesaleOrderResponse` → `data.wholesale_order`　`request_id string`、`complexity int32`、`data WholesaleDetailResponse`

按批发单编号或订单编号查询批发单。明细前 10 条，商品前 2 条，反向引用订单按摘要展开。

```python
response = await stub.GetWholesaleOrder(pb.GetWholesaleOrderRequest(**{"order_id": "T3JkZXI6MTIzNA=="}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order").data
```

### ListWholesaleOrders

查询批发订单列表。Query · `wholesale_orders` · [API 文档](https://developer.shiphero.com/schema/queries/wholesale-orders.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/wholesale-orders.html#query) · [静态语句](../shiphero_service/queries/wholesale_orders.graphql) · [返回索引](#全部接口)

**请求**　`ListWholesaleOrdersRequest`　`customer_account_id string`、`partner_order_id string`、`updated_from string`、`updated_to string`、`order_date_from string`、`order_date_to string`、`analyze bool`

**响应**　`ListWholesaleOrdersResponse` → `data.wholesale_orders`　`request_id string`、`complexity int32`、`data WholesaleDetailConnectionResponse`

按客户、外部订单号和时间范围查询批发单首页。主列表使用默认页大小，明细前 10 条，深层商品前 2 条。

```python
response = await stub.ListWholesaleOrders(pb.ListWholesaleOrdersRequest(**{"partner_order_id": "SHOPIFY-100045"}))
if response.code == 0:
    result = getattr(response.data, "wholesale_orders").data
```

### CreateWholesaleOrder

创建批发订单。Mutation · `wholesale_order_create` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#wholesale-order-create) · [静态语句](../shiphero_service/queries/wholesale_order_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateWholesaleOrderRequest` → `CreateWholesaleOrderInputRequest`　`customer_account_id string`、`order_number string`、`partner_order_id string`、`shop_name string`、`fulfillment_status string`、`order_date string`、`total_tax string`、`subtotal string`、`total_discounts string`、`total_price string`、`box_name string`、`currency string`、`ready_to_ship bool`、`insurance_amount string`、`shipping_lines CreateShippingLinesInputRequest`、`shipping_address CreateOrderAddressInputRequest`、`billing_address CreateOrderAddressInputRequest`、`third_party_shipper ThirdPartyShipperInputRequest`、`from_name string`、`note_attributes OrderNoteAttributeInputRequest[]`、`tags string[]`、`line_items CreateWholesaleLineItemInputRequest[]`、`gift_note string`、`gift_invoice bool`、`require_signature bool`、`adult_signature_required bool`、`alcohol bool`、`insurance bool`、`allow_partial bool`、`allow_split bool`、`custom_invoice_url string`、`email string`、`profile string`、`packing_note string`、`required_ship_date string`、`auto_print_return_label bool`、`hold_until_date string`、`incoterms string`、`tax_id string`、`tax_type string`、`flagged bool`、`saturday_delivery bool`、`ignore_address_validation_errors bool`、`skip_address_validation bool`、`priority_flag bool`、`allocation_priority int32`、`holds HoldsInputRequest`、`dry_ice_weight_in_lbs string`、`ftr_exemption string`、`address_is_business bool`、`tote_qa bool`、`do_not_print_invoice bool`、`ignore_payment_capture_errors bool`、`service_point_id string`、`partner_source_name string`、`shipping_option string`、`staging_location_id int32`、`picking_flow string`、`outbound_progress string`、`pickup_date string`、`preparation_date string`、`order_type string`、`gs1_labels_required bool`、`trading_partner_id string`、`trading_partner_name string`、`store_location_number string`、`store_address1 string`、`store_city string`、`store_country string`、`store_state string`、`store_zip string`、`distribution_center string`、`distribution_center_number string`、`purchase_order_type string`、`vendor string`、`vendor_id string`、`requested_delivery_date string`、`ship_not_before_date string`、`ship_no_later_than_date string`、`depositor_order_number string`、`department string`、`department_number string`、`customer_po_number string`、`division string`、`service_level string`、`internal_supplier_number string`、`terms_of_sale string`、`retailer_notes string`、`quote_number string`、`sales_requirement_code string`、`reference_fields Value`、`wholesale_shipping_details WholesaleShippingDetailsInputRequest`

**固定必填字段**　`shipping_address`。条件必填项见操作说明。

**响应**　`CreateWholesaleOrderResponse` → `data.wholesale_order_create`　`request_id string`、`complexity int32`、`wholesale_order WholesaleDetailResponse`

创建批发订单。[批发订单创建示例](https://developer.shiphero.com/examples/#wholesale-order-create)。

```python
response = await stub.CreateWholesaleOrder(pb.CreateWholesaleOrderRequest(**{"data": {"order_number": "11223344", "shipping_address": {"country": "US", "zip": "73008"}, "line_items": [{"sku": "testSKU12345", "partner_line_item_id": "L1", "unit_of_measure": "EA", "quantity": 2, "price": "75.00"}], "tote_qa": False}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_create")
```

### EditWholesaleOrderOutboundSchedule

修改出库计划。Mutation · `wholesale_order_edit_outbound_schedule` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-edit-outbound-schedule.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-edit-outbound-schedule.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_edit_outbound_schedule.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`EditWholesaleOrderOutboundScheduleRequest` → `WholesaleOrderEditOutboundScheduleInputRequest`　`order_id string`、`outbound_progress string`、`pickup_date string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`EditWholesaleOrderOutboundScheduleResponse` → `data.wholesale_order_edit_outbound_schedule`　`request_id string`、`complexity int32`、`ok bool`

修改批发订单出库进度与提货日期。按 Schema 传日期和正式枚举值。已履约订单不可修改。

```python
response = await stub.EditWholesaleOrderOutboundSchedule(pb.EditWholesaleOrderOutboundScheduleRequest(**{"data": {"order_id": "O", "outbound_progress": "READY_TO_PICKUP", "pickup_date": "2026-07-09"}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_edit_outbound_schedule")
```

### GenerateWholesaleOrderBolDocument

生成运输提单（BOL）。Mutation · `wholesale_order_generate_bol_document` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-generate-bol-document.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-generate-bol-document.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_generate_bol_document.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`GenerateWholesaleOrderBolDocumentRequest` → `WholesaleOrderGenerateBOLInputRequest`　`order_id string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`GenerateWholesaleOrderBolDocumentResponse` → `data.wholesale_order_generate_bol_document`　`request_id string`、`complexity int32`、`pdf_url string`

生成批发订单提单并返回PDF地址。

```python
response = await stub.GenerateWholesaleOrderBolDocument(pb.GenerateWholesaleOrderBolDocumentRequest(**{"data": {"order_id": "O"}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_generate_bol_document")
```

### GenerateWholesaleOrderLabels

生成批发订单标签。Mutation · `wholesale_order_generate_labels` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-generate-labels.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-generate-labels.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_generate_labels.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`GenerateWholesaleOrderLabelsRequest` → `WholesaleOrderGenerateLabelsInputRequest`　`order_id string`、`generate_carton_labels bool`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`GenerateWholesaleOrderLabelsResponse` → `data.wholesale_order_generate_labels`　`request_id string`、`complexity int32`、`wholesale_order WholesaleDetailResponse`

异步生成批发订单配送及箱标签。依据 [官方批发流程第 11 步](https://developer.shiphero.com/flows/wholesale-orders-packed-outside-shiphero/#11-generate-labels-optional) 核对输入与返回。已核对独立 Mutation 页的输入类型名称、Variables 与响应根节点，输入和输出类型详情页仍未能独立复核。

```python
response = await stub.GenerateWholesaleOrderLabels(pb.GenerateWholesaleOrderLabelsRequest(**{"data": {"order_id": "T3JkZXI6Njg2MzAwMDEz", "generate_carton_labels": False}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_generate_labels")
```

### PrintWholesaleOrderPackingList

打印装箱清单。Mutation · `wholesale_order_print_packing_list` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-print-packing-list.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-print-packing-list.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_print_packing_list.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`PrintWholesaleOrderPackingListRequest` → `WholesaleOrderPrintPackingListInputRequest`　`order_id string`、`skip_printing bool`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`PrintWholesaleOrderPackingListResponse` → `data.wholesale_order_print_packing_list`　`request_id string`、`complexity int32`、`packing_list_url string`

生成批发订单装箱清单。示例只获取链接，跳过实体打印。

```python
response = await stub.PrintWholesaleOrderPackingList(pb.PrintWholesaleOrderPackingListRequest(**{"data": {"order_id": "O", "skip_printing": True}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_print_packing_list")
```

### PrintWholesaleOrderPackingSlip

打印随货装箱单。Mutation · `wholesale_order_print_packing_slip` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-print-packing-slip.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-print-packing-slip.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_print_packing_slip.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`PrintWholesaleOrderPackingSlipRequest` → `WholesaleOrderPrintPackingSlipInputRequest`　`order_id string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`PrintWholesaleOrderPackingSlipResponse` → `data.wholesale_order_print_packing_slip`　`request_id string`、`complexity int32`、`pdf_url string`

生成批发订单装箱单PDF。

```python
response = await stub.PrintWholesaleOrderPackingSlip(pb.PrintWholesaleOrderPackingSlipRequest(**{"data": {"order_id": "O"}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_print_packing_slip")
```

### UpdateWholesaleOrder

更新批发订单。Mutation · `wholesale_order_update` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-update.html) · [EXAMPLES](https://developer.shiphero.com/examples/#wholesale-order-update) · [静态语句](../shiphero_service/queries/wholesale_order_update.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateWholesaleOrderRequest` → `UpdateWholesaleOrderInputRequest`　`order_id string`、`staging_location_id int32`、`pickup_date string`、`preparation_date string`、`order_type string`、`gs1_labels_required bool`、`trading_partner_id string`、`trading_partner_name string`、`store_location_number string`、`store_address1 string`、`store_city string`、`store_country string`、`store_state string`、`store_zip string`、`distribution_center string`、`distribution_center_number string`、`purchase_order_type string`、`vendor string`、`vendor_id string`、`requested_delivery_date string`、`ship_not_before_date string`、`ship_no_later_than_date string`、`depositor_order_number string`、`department string`、`department_number string`、`customer_po_number string`、`division string`、`service_level string`、`internal_supplier_number string`、`terms_of_sale string`、`retailer_notes string`、`quote_number string`、`sales_requirement_code string`、`reference_fields Value`、`wholesale_shipping_details WholesaleShippingDetailsInputRequest`、`wholesale_line_items UpdateWholesaleLineItemInputRequest[]`、`shipping_option string`

**固定必填字段**　`order_id`。条件必填项见操作说明。

**响应**　`UpdateWholesaleOrderResponse` → `data.wholesale_order_update`　`request_id string`、`complexity int32`、`wholesale_order WholesaleDetailResponse`

更新批发订单和明细计量单位。[批发更新示例](https://developer.shiphero.com/examples/#wholesale-order-update)。

```python
response = await stub.UpdateWholesaleOrder(pb.UpdateWholesaleOrderRequest(**{"data": {"order_id": "O", "wholesale_line_items": [{"wholesale_line_item_id": "L", "unit_of_measure": "EA"}]}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_update")
```

### ListWholesaleStagingLocationCandidates

查询可用暂存库位候选。query · `wholesale_staging_location_candidates` · [API 文档](https://developer.shiphero.com/schema/queries/wholesale-staging-location-candidates.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/wholesale-staging-location-candidates.html#query) · [静态语句](../shiphero_service/queries/wholesale_staging_location_candidates.graphql)

warehouse_id 必填，search 可按名称筛选批发暂存候选库位。返回库位 Connection，并按官方当前页展开商品和批次等关联。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String!` | 必填 |
| `search` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.wholesale_staging_location_candidates.data`。request_id、complexity 保留在 `data.wholesale_staging_location_candidates` 下。 当前 RPC 未暴露 first/after，返回上游默认大小的当前页；保留 pageInfo、edges[].cursor，不自动遍历所有页。

```python
response = await stub.ListWholesaleStagingLocationCandidates(pb.ListWholesaleStagingLocationCandidatesRequest(warehouse_id="WAREHOUSE_ID", analyze=False))
if response.code == 0:
    result = getattr(response.data, "wholesale_staging_location_candidates")
```


### AutoAllocateWholesaleOrderForPicking

自动分配拣货库存。mutation · `wholesale_order_auto_allocate_for_picking` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-auto-allocate-for-picking.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-auto-allocate-for-picking.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_auto_allocate_for_picking.graphql)

order_id 必填；可指定优先库位、批次和库存排序，prioritize_largest_uom 省略采用上游默认 true，显式 false 保留。allocations[] 为联合类型，通过 typename（__typename 别名）区分 AllocatedAllocationType、HospitalAllocationType、MissingAllocationType、AllocationErrorType。quantity、status、message、location 按分支可用性读取，保持强类型字段。业务分配条件由上游检查。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderAutoAllocateInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |
| `data.prioritized_location_ids` | `[String!]` | 可省略，可为 null；上游默认 [] |
| `data.sort_lots` | `WholesaleSortBinByLotsDate` | 可省略，可为 null；上游默认 RECEIVING_FIFO；RECEIVING_FIFO, RECEIVING_LIFO, EXPIRATION_FEFO, EXPIRATION_LEFO |
| `data.location_type` | `WholesaleLocationType` | 可省略，可为 null；上游默认 NON_PICKABLE；PICKABLE, NON_PICKABLE, SELLABLE |
| `data.sort_stock` | `WholesaleSortBinByStock` | 可省略，可为 null；上游默认 LEAST；LEAST, MOST |
| `data.prioritize_largest_uom` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.lot_expires_in_days` | `Int` | 可省略，可为 null |

响应入口：`data.wholesale_order_auto_allocate_for_picking.line_items[]`。request_id、complexity 保留在 `data.wholesale_order_auto_allocate_for_picking` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.AutoAllocateWholesaleOrderForPicking(pb.AutoAllocateWholesaleOrderForPickingRequest(**{'data': {'order_id': 'O', 'prioritized_location_ids': ['L'], 'sort_lots': 'RECEIVING_FIFO', 'location_type': 'NON_PICKABLE', 'sort_stock': 'LEAST', 'prioritize_largest_uom': False, 'lot_expires_in_days': 0}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_auto_allocate_for_picking")
```


### FulfillWholesaleOrder

执行批发订单履约。mutation · `wholesale_order_fulfill` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-fulfill.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-fulfill.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_fulfill.graphql)

order_id、is_packed_externally 必填，false 也是有效显式值。官方要求订单存在且仅有一个待处理发货单，外部装箱状态及履约业务限制由上游检查。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `FulfillWholesaleOrderInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |
| `data.is_packed_externally` | `Boolean!` | 必填 |

响应入口：`data.wholesale_order_fulfill.wholesale_order`。request_id、complexity 保留在 `data.wholesale_order_fulfill` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.FulfillWholesaleOrder(pb.FulfillWholesaleOrderRequest(**{'data': {'order_id': 'O', 'is_packed_externally': False}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_fulfill")
```


### ImportWholesaleOrderPackingLayout

导入装箱布局。mutation · `wholesale_order_import_packing_layout` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-import-packing-layout.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-import-packing-layout.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_import_packing_layout.graphql)

order_id、packing_data 必填。packing_data 为 JSONObjectScalar，使用 google.protobuf.Value 表达对象及多层 containers、details、line_items，保留数组、null、false 和 0；请用 ParseDict 构造请求。容器、商品数量和套件组件的业务一致性由上游校验。Value 数字使用双精度，大整数编号应使用字符串。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderImportPackingLayoutInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |
| `data.packing_data` | `JSONObjectScalar!` | 必填 |

响应入口：`data.wholesale_order_import_packing_layout.wholesale_order`。request_id、complexity 保留在 `data.wholesale_order_import_packing_layout` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ImportWholesaleOrderPackingLayout(ParseDict({'data': {'order_id': 'O', 'packing_data': {'containers': [{'type': 'Box', 'details': {'container_number': 1, 'line_items': [{'line_item_id': 'LI', 'quantity': 0}]}}], 'notes': None, 'ready': False}}}, pb.ImportWholesaleOrderPackingLayoutRequest()))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_import_packing_layout")
```


### MarkWholesaleOrderAsPacked

标记订单已打包。mutation · `wholesale_order_mark_as_packed` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-mark-as-packed.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-mark-as-packed.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_mark_as_packed.graphql)

order_id 必填，标记装箱完成，返回 ok；ok=false 必须结合返回状态判断，不能视作字段缺失。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderMarkAsPackedInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |

响应入口：`data.wholesale_order_mark_as_packed.ok`。request_id、complexity 保留在 `data.wholesale_order_mark_as_packed` 下。

```python
response = await stub.MarkWholesaleOrderAsPacked(pb.MarkWholesaleOrderAsPackedRequest(**{'data': {'order_id': 'O'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_mark_as_packed")
```


### PrintWholesaleOrderLabels

打印批发订单标签。mutation · `wholesale_order_print_labels` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-print-labels.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-print-labels.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_print_labels.graphql)

order_id 必填，返回 labels_url。文件生成和可用性由上游负责，服务不下载文件。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderPrintLabelsInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |

响应入口：`data.wholesale_order_print_labels.labels_url`。request_id、complexity 保留在 `data.wholesale_order_print_labels` 下。

```python
response = await stub.PrintWholesaleOrderLabels(pb.PrintWholesaleOrderLabelsRequest(**{'data': {'order_id': 'O'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_print_labels")
```


### PrintWholesaleOrderManualPickingSheet

打印人工拣货单。mutation · `wholesale_order_print_manual_picking_sheet` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-print-manual-picking-sheet.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-print-manual-picking-sheet.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_print_manual_picking_sheet.graphql)

order_id 必填，返回 picking_sheet_url；保留官方文件 URL，不改写成二进制响应。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderPrintManualPickingSheetInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |

响应入口：`data.wholesale_order_print_manual_picking_sheet.picking_sheet_url`。request_id、complexity 保留在 `data.wholesale_order_print_manual_picking_sheet` 下。

```python
response = await stub.PrintWholesaleOrderManualPickingSheet(pb.PrintWholesaleOrderManualPickingSheetRequest(**{'data': {'order_id': 'O'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_print_manual_picking_sheet")
```


### TransferWholesaleOrderPicksToStaging

将已拣货物转入暂存区。mutation · `wholesale_order_transfer_picks_to_staging` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-transfer-picks-to-staging.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-transfer-picks-to-staging.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_transfer_picks_to_staging.graphql)

order_id 必填，将已拣商品转入当前暂存区；返回更新的 wholesale_order。库存和拣货状态由上游校验。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateWholesaleOrderInputBase!` | 必填 |
| `data.order_id` | `String!` | 必填 |

响应入口：`data.wholesale_order_transfer_picks_to_staging.wholesale_order`。request_id、complexity 保留在 `data.wholesale_order_transfer_picks_to_staging` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.TransferWholesaleOrderPicksToStaging(pb.TransferWholesaleOrderPicksToStagingRequest(**{'data': {'order_id': 'O'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_transfer_picks_to_staging")
```


### UpdateWholesaleOrderPickingFlow

更新拣货流程。mutation · `wholesale_order_update_picking_flow` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-update-picking-flow.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-update-picking-flow.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_update_picking_flow.graphql)

order_id 必填，picking_flow 可选，枚举为 DESKTOP、MOBILE、MOBILE_ONLY_PICKING。省略字段不主动改写为某个流程。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateWholesaleOrderPickingFlowInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |
| `data.picking_flow` | `WholesaleOrderPickingFlow` | 可省略，可为 null；DESKTOP, MOBILE, MOBILE_ONLY_PICKING |

响应入口：`data.wholesale_order_update_picking_flow.wholesale_order`。request_id、complexity 保留在 `data.wholesale_order_update_picking_flow` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.UpdateWholesaleOrderPickingFlow(pb.UpdateWholesaleOrderPickingFlowRequest(**{'data': {'order_id': 'O', 'picking_flow': 'MOBILE'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_update_picking_flow")
```


### UpdateWholesaleOrderStagingLocation

更新暂存库位。mutation · `wholesale_order_update_staging_location` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-order-update-staging-location.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-order-update-staging-location.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_order_update_staging_location.graphql)

order_id、staging_location_id 必填；此处 staging_location_id 为 String 公开编号，与创建批发订单使用的整数库位参数区分。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateWholesaleOrderStagingLocationInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |
| `data.staging_location_id` | `String!` | 必填 |

响应入口：`data.wholesale_order_update_staging_location.wholesale_order`。request_id、complexity 保留在 `data.wholesale_order_update_staging_location` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.UpdateWholesaleOrderStagingLocation(pb.UpdateWholesaleOrderStagingLocationRequest(**{'data': {'order_id': 'O', 'staging_location_id': 'L'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_order_update_staging_location")
```


### SetWholesaleOrderReadyToPick

设置为待拣货状态。mutation · `wholesale_set_as_ready_to_pick` · [API 文档](https://developer.shiphero.com/schema/mutations/wholesale-set-as-ready-to-pick.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/wholesale-set-as-ready-to-pick.html#mutation) · [静态语句](../shiphero_service/queries/wholesale_set_as_ready_to_pick.graphql)

order_id 必填，设置订单为可拣货状态并返回 ok；此调用不轮询后续拣货流程。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `WholesaleOrderSetReadyToPickInput!` | 必填 |
| `data.order_id` | `String!` | 必填 |

响应入口：`data.wholesale_set_as_ready_to_pick.ok`。request_id、complexity 保留在 `data.wholesale_set_as_ready_to_pick` 下。

```python
response = await stub.SetWholesaleOrderReadyToPick(pb.SetWholesaleOrderReadyToPickRequest(**{'data': {'order_id': 'O'}}))
if response.code == 0:
    result = getattr(response.data, "wholesale_set_as_ready_to_pick")
```


## 工单

### GetWorkOrder

查询指定作业工单。Query · `work_order` · [API 文档](https://developer.shiphero.com/schema/queries/work-order.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/work-order.html#query) · [静态语句](../shiphero_service/queries/work_order.graphql) · [返回索引](#全部接口)

**请求**　`GetWorkOrderRequest`　`id int32`、`analyze bool`

**响应**　`GetWorkOrderResponse` → `data.work_order`　`request_id string`、`complexity int32`、`data WorkOrderIdentifiableTypeResponse`

根据整数编号查询工单及其组装信息和费用。请求 id 为 Int，返回 id 为 String。库位关联分页取前 2 条。

```python
response = await stub.GetWorkOrder(pb.GetWorkOrderRequest(**{"id": 1234}))
if response.code == 0:
    result = getattr(response.data, "work_order").data
```

### ListWorkOrders

查询作业工单列表。Query · `work_orders` · [API 文档](https://developer.shiphero.com/schema/queries/work-orders.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/work-orders.html#query) · [静态语句](../shiphero_service/queries/work_orders.graphql) · [返回索引](#全部接口)

**请求**　`ListWorkOrdersRequest`　`ids string[]`、`status string[]`、`wo_type string[]`、`requested_date_from string`、`requested_date_to string`、`updated_at_from string`、`updated_at_to string`、`customer_account_id int32`、`analyze bool`

**响应**　`ListWorkOrdersResponse` → `data.work_orders`　`request_id string`、`complexity int32`、`data WorkOrderIdentifiableTypeConnectionResponse`

根据工单编号、状态、类型、客户和时间范围查询工单首页。主列表默认页大小，关联库位分页前 2 条。

```python
response = await stub.ListWorkOrders(pb.ListWorkOrdersRequest(**{"wo_type": ["ASSEMBLY"], "customer_account_id": 1234}))
if response.code == 0:
    result = getattr(response.data, "work_orders").data
```

### AutoAssignWorkOrderPickLocations

自动分配工单拣货库位。Mutation · `work_order_auto_assign_pick_locations` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-auto-assign-pick-locations.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/work-order-auto-assign-pick-locations.html#mutation) · [静态语句](../shiphero_service/queries/work_order_auto_assign_pick_locations.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`AutoAssignWorkOrderPickLocationsRequest` → `AutoAssignPickLocationsInputRequest`　`customer_account_id string`、`work_order_id string`

**固定必填字段**　`work_order_id`。条件必填项见操作说明。

**响应**　`AutoAssignWorkOrderPickLocationsResponse` → `data.work_order_auto_assign_pick_locations`　`request_id string`、`complexity int32`、`work_order WorkOrderIdentifiableTypeResponse`、`assigned_component_skus string[]`、`unassigned_component_skus string[]`

自动分配工单拣货库位。

```python
response = await stub.AutoAssignWorkOrderPickLocations(pb.AutoAssignWorkOrderPickLocationsRequest(**{"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ="}}))
if response.code == 0:
    result = getattr(response.data, "work_order_auto_assign_pick_locations")
```

### CompleteWorkOrder

完成工单。Mutation · `work_order_complete` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-complete.html) · [EXAMPLES](https://developer.shiphero.com/examples/#work-order-complete) · [静态语句](../shiphero_service/queries/work_order_complete.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CompleteWorkOrderRequest` → `CompleteWorkOrderInputRequest`　`customer_account_id string`、`work_order_id string`、`message string`、`update_special_project bool`

**固定必填字段**　`work_order_id`。条件必填项见操作说明。

**响应**　`CompleteWorkOrderResponse` → `data.work_order_complete`　`request_id string`、`complexity int32`、`work_order WorkOrderIdentifiableTypeResponse`

完成工单。仅工单所属账户可完成工单。组装工单需完成全部组装并设置收货库位。[EXAMPLES](https://developer.shiphero.com/examples/#work-order-complete)

```python
response = await stub.CompleteWorkOrder(pb.CompleteWorkOrderRequest(**{"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ=", "update_special_project": False}}))
if response.code == 0:
    result = getattr(response.data, "work_order_complete")
```

### CreateWorkOrder

创建作业工单。Mutation · `work_order_create` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/work-order-create.html#mutation) · [静态语句](../shiphero_service/queries/work_order_create.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`CreateWorkOrderRequest` → `CreateWorkOrderInputRequest`　`customer_account_id string`、`warehouse_id string`、`requested_date string`、`name string`、`packing_details string`、`assembly_details string`、`type string`、`instructions string`、`create_special_project bool`、`priority string`、`attachments WorkOrderAttachmentTypeRequest[]`、`assembly_sku AssemblySKUTypeRequest`

**固定必填字段**　`warehouse_id`、`requested_date`、`type`。条件必填项见操作说明。

**响应**　`CreateWorkOrderResponse` → `data.work_order_create`　`request_id string`、`complexity int32`、`work_order WorkOrderIdentifiableTypeResponse`

创建工单。Variables 将 assembly_sku 简写为字符串，按 [AssemblySKUType](https://developer.shiphero.com/schema/types/assembly-skutype.html) 传对象，附件为一维对象列表。

```python
response = await stub.CreateWorkOrder(pb.CreateWorkOrderRequest(**{"data": {"warehouse_id": "V2FyZWhvdXNlOjEyMzQ=", "requested_date": "2026-07-09T15:30:00Z", "type": "ASSEMBLY", "assembly_sku": {"sku": "BLUE-TEE-M", "quantity": 2}}}))
if response.code == 0:
    result = getattr(response.data, "work_order_create")
```

### RemoveWorkOrderFees

移除工单费用。Mutation · `work_order_remove_fees` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-remove-fees.html) · [EXAMPLES](https://developer.shiphero.com/examples/#work-order-remove-fees) · [静态语句](../shiphero_service/queries/work_order_remove_fees.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`RemoveWorkOrderFeesRequest` → `RemoveWorkOrderFeeInputRequest`　`customer_account_id string`、`work_order_id string`、`fees string[]`

**固定必填字段**　`work_order_id`、`fees`。条件必填项见操作说明。

**响应**　`RemoveWorkOrderFeesResponse` → `data.work_order_remove_fees`　`request_id string`、`complexity int32`、`work_order WorkOrderIdentifiableTypeResponse`

移除工单费用。仅 3PL 用户可操作，已完成或已取消的工单无法移除费用。[EXAMPLES](https://developer.shiphero.com/examples/#work-order-remove-fees)

```python
response = await stub.RemoveWorkOrderFees(pb.RemoveWorkOrderFeesRequest(**{"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ=", "fees": ["UmVjb3JkOjEyMzQ="]}}))
if response.code == 0:
    result = getattr(response.data, "work_order_remove_fees")
```

### UpdateWorkOrderFees

更新工单费用。Mutation · `work_order_update_fees` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-update-fees.html) · [EXAMPLES](https://developer.shiphero.com/examples/#work-order-update-fees) · [静态语句](../shiphero_service/queries/work_order_update_fees.graphql) · [返回索引](#全部接口)

**请求中的 `data`**　`UpdateWorkOrderFeesRequest` → `UpdateWorkOrderFeeInputRequest`　`customer_account_id string`、`work_order_id string`、`fees UpdateFeeInputTypeRequest[]`

**固定必填字段**　`work_order_id`、`fees`。条件必填项见操作说明。

**响应**　`UpdateWorkOrderFeesResponse` → `data.work_order_update_fees`　`request_id string`、`complexity int32`、`work_order WorkOrderIdentifiableTypeResponse`

更新工单费用。按输入类型及 [EXAMPLES](https://developer.shiphero.com/examples/#work-order-update-fees) 传一维费用列表，每项必填 id。仅 3PL 用户可修改未完成且未取消的工单费用。

```python
response = await stub.UpdateWorkOrderFees(pb.UpdateWorkOrderFeesRequest(**{"data": {"work_order_id": "V29ya09yZGVyOjEyMzQ1", "fees": [{"id": "V29ya09yZGVyRmVlOjEyMw==", "unit_rate": "25.00"}]}}))
if response.code == 0:
    result = getattr(response.data, "work_order_update_fees")
```

### AddWorkOrderFees

添加工单费用。mutation · `work_order_add_fees` · [API 文档](https://developer.shiphero.com/schema/mutations/work-order-add-fees.html) · [EXAMPLES](https://developer.shiphero.com/examples/#work-order-add-fees) · [静态语句](../shiphero_service/queries/work_order_add_fees.graphql)

work_order_id、fees 必填。每条费用 labor_unit、unit_rate、quantity 必填；新增费用不接收 id。unit_rate、quantity 使用 Decimal 字符串，支持高精度和零值，拒绝 NaN/Infinity。labor_unit 支持 HOURS、UNITS、ORDERS、TRACKED_HOURS、TRACKED_MINUTES。响应完整保留工单、费用和有限展开的组装对象。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AddWorkOrderFeeInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.work_order_id` | `String!` | 必填 |
| `data.fees` | `[AddFeeInputType]!` | 必填 |
| `data.fees[].labor_unit` | `LaborUnit!` | 必填；HOURS, UNITS, ORDERS, TRACKED_HOURS, TRACKED_MINUTES |
| `data.fees[].unit_rate` | `Decimal!` | 必填 |
| `data.fees[].quantity` | `Decimal!` | 必填 |
| `data.fees[].description` | `String` | 可省略，可为 null |

响应入口：`data.work_order_add_fees.work_order`。request_id、complexity 保留在 `data.work_order_add_fees` 下。 嵌套 Connection 返回上游默认大小的当前页，保留 pageInfo、edges 与 cursor；循环关联按独立静态语句有限展开。

```python
response = await stub.AddWorkOrderFees(pb.AddWorkOrderFeesRequest(data={'work_order_id':'W','fees':[{'labor_unit':'HOURS','unit_rate':'1.234567890123456789','quantity':'0'}]}))
if response.code == 0:
    result = getattr(response.data, "work_order_add_fees")
```


## 账户与计费组合调用

使用 [调用约定](#调用约定) 中的 gRPC 客户端。下表中的路径从 RPC 应答开始，编号均使用 ShipHero Public API ID。

| RPC | 必填条件 | 返回路径 |
| --- | --- | --- |
| [GetAccount](https://developer.shiphero.com/schema/queries/account.html) | 无，使用令牌所属账户 | data.account.data |
| [ListAdHocCharges](https://developer.shiphero.com/schema/queries/ad-hoc-charges.html) | ids、bill_id、customer_account_id 或完整日期范围，至少选一项 | data.ad_hoc_charges.data.edges[].node |
| [GetBill](https://developer.shiphero.com/schema/queries/bill.html) | id 为账单编号 | data.bill.data |
| [GetBillCharge](https://developer.shiphero.com/schema/queries/bill-charge.html) | id 为费用编号 | data.bill_charge.data |
| [ListBillCharges](https://developer.shiphero.com/schema/queries/bill-charges.html) | bill_id 为账单编号 | data.bill_charges.data.edges[].node |

所有请求均支持 analyze=True，仅估算复杂度。成功时 request_id 和 complexity 位于查询根节点。先检查 code，失败时读取 msg 和 data.request_id。金额及费率使用字符串，legacy_id 使用 int64。

账户按 [Account 示例](https://developer.shiphero.com/examples/#account) 支持可选 warehouse_id，传入仓库公开 ID 获取客户在该仓库的关系及批次设置。客户首页最多 10 条，每个仓库的 products 首页最多 2 条，保留 pageInfo 与 cursor。计费接口使用上表各 Schema 页面内的 Query、Variables 和 Response 示例。账单的 totals 和 bill_exports 分别返回首页。两项费用列表支持 sort、first、after、last、before，作用于 data。first 与 last 互斥，账单费用每页最多 100 条。日期使用 YYYY-MM-DD，包含首尾两天。

### Python 异步调用

将示例中的编号替换为实际编号。这里的 stub 是 ShipHeroRpcControllerStub 实例。

```python
from shiphero_service.grpc import shiphero_service_pb2 as pb


async def query_examples(stub, bill_id, charge_id):
    account = await stub.GetAccount(pb.GetAccountRequest())
    # 指定客户关系的仓库时，传入上一步返回的公开 ID。
    if account.code == 0 and account.data.account.data.warehouses:
        warehouse = account.data.account.data.warehouses[0]
        account = await stub.GetAccount(pb.GetAccountRequest(warehouse_id=warehouse.id))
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

## 订单补充说明

发货和退货明细的 warehouse.products.edges[].node 返回完整的商品选择集，包括尺寸、图片、库存及组件。关联商品反向引用仓库时使用有限层级，防止循环。商品连接每次取前 2 条，后续记录以 pageInfo 为准。

[请求与响应示例](#getorder) · [完整消息类型和字段编号](../shiphero_service/grpc/shiphero_service.proto) · [中文字段说明](../shiphero_service/serializers/serializer_order.py)

更新客户端桩后直接访问 data。外层 code 为 0 表示成功，msg 为状态说明，外层 request_id 供错误追踪。

| 查询 | 上游请求信息 | 订单主体 | 查询模板 |
| --- | --- | --- | --- |
| GetOrder | data.order.request_id 和 complexity | data.order.data | [单查](../shiphero_service/queries/order.graphql) |
| ListOrders | data.orders.request_id 和 complexity | data.orders.data.edges[i].node | [列查](../shiphero_service/queries/orders.graphql) |

单查与列查共用 OrderResponse。商品明细位于 order.line_items.edges[i].node，游标在同一条边。分配记录中的 allocations[i].line_items 是普通数组，无 edges。分析模式可省略内层 data。

```python
if response.code:
    raise RuntimeError(response.msg)
page = response.data.orders.data
for edge in page.edges:
    order = edge.node
    for line in order.line_items.edges:
        print(order.order_number, line.node.sku, line.node.quantity)
```

legacy_id 用 int64，标准 ProtoJSON 可能将其输出为字符串。动态字段 custom_options、packing_layout、reference_fields 使用 google.protobuf.Value，数字按双精度处理。普通可选字段的 null 与未返回均对应缺省，重复字段缺省与空数组均读作空列表。转换为 JSON 时可使用 MessageToDict(response, preserving_proto_field_name=True) 保留字段拼写。

### 查询范围与成本响应示例展示消息的逻辑层级。data 是嵌套消息，可直接访问。[字段说明](#订单补充说明)

展开多层分页会增加查询成本。上线前用相同的筛选条件设置 `analyze=true` 估算复杂度，检查账户额度，再将其改为 false 获取数据。页大小由各自的 GraphQL 文件固定，RPC 不接收分页参数。当前每次 RPC 只发一次请求，不自动翻页，也不自动重试。详见 [ShipHero 查询额度说明](https://developer.shiphero.com/graphql-primer/)。

### 单笔订单详解

[项目架构与启动步骤](README.md) · [Proto 定义](../shiphero_service/grpc/shiphero_service.proto) · [Order 示例](https://developer.shiphero.com/examples/#order) · [Orders 示例](https://developer.shiphero.com/examples/#orders) · [ShipHero 官方 order 查询](https://developer.shiphero.com/schema/queries/order.html)

完整方法路径为 `/shiphero_rpc_python.shiphero_service.ShipHeroRpcController/GetOrder`，请求类型为 `GetOrderRequest`，返回类型为 `GetOrderResponse`。

服务端通过 `POST https://public-api.shiphero.com/graphql` 请求上游，并自行添加 Bearer 凭证。调用方无需传递 ShipHero Token。

### 请求 GetOrderRequest

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | ShipHero Public API 的订单 ID。不能用展示订单号 `order_number` 替代。空值或纯空白会被拒绝 |
| `analyze` | bool | 否 | 默认 false。设为 true 时仅估算查询复杂度，不返回订单 |

示例使用 Proto 原始字段名。下列 ID 和返回数据均为示例，联调时换成当前账号可访问的订单 ID。

```json
{"id": "T3JkZXI6MTIzNA=="}
```

### 响应 GetOrderResponse

本次协议变更需要同步更新客户端。RPC 保留 `code` 和 `msg`。成功时按 ShipHero 层级读取 `data.order.request_id`、`data.order.complexity` 和 `data.order.data`。上游请求追踪 ID 位于 `data.request_id`。仅估算时，最内层业务数据可以缺省。

```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "order": {
      "request_id": "r1",
      "complexity": 100,
      "data": {
        "order_number": "SO-001",
        "line_items": {
          "edges": [{"cursor": "a", "node": {"sku": "A", "quantity": 2}}],
          "pageInfo": {"hasNextPage": false},
          "total_count": 1
        }
      }
    }
  }
}
```

### Python 调用示例

启动本地服务后，在项目根目录使用以下示例查询一笔订单。请求只接受 id 和 analyze。

```python
import grpc
from shiphero_service.grpc.shiphero_service_pb2 import GetOrderRequest
from shiphero_service.grpc.shiphero_service_pb2_grpc import ShipHeroRpcControllerStub

with grpc.insecure_channel("127.0.0.1:23678") as channel:
    stub = ShipHeroRpcControllerStub(channel)
    request = GetOrderRequest(id="T3JkZXI6MTIzNA==", analyze=False)
    response = stub.GetOrder(request, timeout=20)
    if response.code:
        raise RuntimeError(response.msg)
    result = response.data.order
    if result.HasField("data"):
        order = result.data
        page = order.line_items.pageInfo
        print(order.order_number, page.hasNextPage if page.HasField("hasNextPage") else None)
```

### 错误处理

先检查 gRPC 通道是否成功，再检查响应中的 `code`。空白 ID 现在返回 code=400 和 meta.errors 中的参数明细，不调用上游。HTTP/GraphQL 失败也通过同类型应答返回，原始响应保存在 meta.raw_response。客户端等待超时仍可能得到 DEADLINE_EXCEEDED，写入结果需由调用方核对。

| 响应 code | 触发条件 | 建议处理 |
| --- | --- | --- |
| 0 | 上游无错误，包括合法空值；中转层不自行推断未找到 | 按业务规则判断空值 |
| 206 | 上游错误与可用业务数据并存 | 结合 meta.errors 决定如何使用部分结果 |
| 400 | 本地请求校验失败或上游参数错误 | 查看 validation_errors / upstream_code |
| 404 | 上游明确返回数字码 5 | 由调用方核对资源和可见范围 |
| 500 | 未配置令牌、内部失败或强类型无法表示 | 查看 errors.source/kind；已接收的完整响应见 raw_response |
| 502 | 网络、未知 GraphQL 错误或解析问题 | 全部错误及完整原始响应见 meta |
| 504 | 请求 ShipHero 时触发超时 | 检查上游耗时，连接及等待连接池各限 5 秒，读写各限 15 秒 |
| 其他上游 HTTP 错误 | 保留上游 HTTP 状态码，例如 401、403、429 | 检查令牌、权限或请求频率 |

上游实际 HTTP 状态保留在 meta.upstream_http_status / raw_response.status_code，原始数字错误码保留在 errors[].upstream_code。外层 code/msg 只作摘要；全部错误、校验明细和原始实体继续转发。异常处理与是否重试由调用方决定，不根据 msg 文本猜测 HTTP 状态。

### 订单列表详解

按条件查询一页订单。完整方法路径为 `/shiphero_rpc_python.shiphero_service.ShipHeroRpcController/ListOrders`。对应 [ShipHero orders](https://developer.shiphero.com/schema/queries/orders.html) 和 [列表查询模板](../shiphero_service/queries/orders.graphql)。

#### 请求 ListOrdersRequest

所有字段均可选。空请求查询首批 10 笔订单。未传布尔值时不筛选该属性，显式传 false 会筛选该属性为假的订单。普通 Proto repeated 不区分缺失与空数组；能够明确表达且已校验通过的值不在 Process 层再次过滤。

| 字段 | 类型 | 用途 |
| --- | --- | --- |
| `ids` | string[] | ShipHero 公共订单 ID 列表 |
| `shop_name`、`partner_order_id`、`order_number` | string | 店铺、外部订单 ID、展示订单号 |
| `warehouse_id`、`allocated_warehouse_id` | string | 仓库和已分配仓库的公共 ID |
| `fulfillment_status` | string | 指定履约状态 |
| `fulfillment_status_not_in` | string[] | 排除的状态，最多 100 项，每项最多 32 字符 |
| `sku`、`email`、`profile`、`tag` | string | 商品、邮箱、配置名称、标签 |
| `customer_account_id` | string | 3PL 客户账号 ID |
| `updated_from`、`updated_to` | string | 更新时间范围 |
| `order_date_from`、`order_date_to` | string | 下单时间范围 |
| `created_from`、`created_to` | string | 创建时间范围 |
| `required_ship_date_from`、`required_ship_date_to` | string | 要求发货时间范围 |
| `allocated_from`、`allocated_to` | string | 分配时间范围 |
| `has_hold`、`operator_hold`、`address_hold`、`payment_hold`、`fraud_hold` | bool | 是否挂起，以及操作员、地址、支付和欺诈相关挂起条件 |
| `ready_to_ship`、`has_backorder`、`is_wholesale_order`、`pause_shipping` | bool | 是否可发货、欠货、批发订单、暂停发货 |
| `analyze` | bool | true 时仅返回复杂度等信息 |

时间使用 ISO 8601，建议带时区。起始时间不能晚于结束时间。创建、要求发货、分配三个时间范围只传一端时，上游默认取 30 天，两端同时提供时上游限制跨度为一年。

```json
{
  "updated_from": "2026-12-01T00:00:00Z",
  "updated_to": "2026-12-02T00:00:00Z",
  "has_hold": false
}
```

#### 响应 ListOrdersResponse

读取 `data.orders.request_id`、`data.orders.complexity` 和 `data.orders.data`。空结果的 edges 为空列表。

```json
{
  "code": 0,
  "msg": "success",
  "data": {
    "orders": {
      "request_id": "r2",
      "data": {
        "edges": [{"cursor": "o1", "node": {"order_number": "SO-001", "line_items": {"edges": []}}}],
        "total_count": 1,
        "pageInfo": {"hasNextPage": false, "endCursor": "o1"}
      }
    }
  }
}
```

### 分页字段的缺省语义

pageInfo 缺失不能推断为最后一页。可选字段用 HasField 判断是否存在。普通 null 对应缺省，重复字段缺省时读作空列表。

### 固定查询范围

两个 RPC 仅接受对应根查询的官方参数。下表中的数字来自 GraphQL 文件中的固定 first 值，不能作为 RPC 参数传入。ListOrders 只获取前 10 笔订单。hasNextPage 为 true 时表示数据未全部返回，当前接口不接收游标，不自动续查。重复提交相同请求不会翻到下一页。

| 明细标识 | 对应连接 | 最多返回条数 |
| --- | --- | ---: |
| `line_items` | 订单商品 | 单笔 50，列表 10 |
| `attachments` | 订单附件 | 10 |
| `wholesale_line_items` | 批发商品 | 10 |
| `shipment_line_items` | 发货商品 | 10 |
| `label_line_items` | 运单关联的商品 | 10 |
| `inbounds` | 仓库商品在途明细 | 2 |
| `inventory_locations` | 仓库商品库位 | 2 |
| `warehouse_products` | 仓库关联商品 | 2 |
| `lpns` | 库位库存容器 | 2 |
| `location_products` | 库位商品 | 2 |
| `expiration_lots` | 库位效期批次 | 2 |
| `lot_locations` | 批次库位 | 2 |
| `purchase_orders` | 批次关联采购单 | 2 |

## 盘点

### CreateItemsCycleCount

按商品创建循环盘点任务。mutation · `cycle_count_items_create` · [API 文档](https://developer.shiphero.com/schema/mutations/cycle-count-items-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#cycle-count-items-create) · [静态语句](../shiphero_service/queries/cycle_count_items_create.graphql)

name、warehouse_id 必填。skus 与 item_filters 互斥；item_filters 是一层对象数组，每项 sku、location 必填。官方 Variables 中出现的双层数组与 Schema 不符，本服务按 Schema 使用一层。创建为异步任务，QUEUED 不表示盘点已完成。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateItemsCycleCountInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.name` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.due_date` | `ISODateTime` | 可省略，可为 null |
| `data.sort_by` | `String` | 可省略，可为 null |
| `data.max_items` | `Int` | 可省略，可为 null |
| `data.assigned_user_ids` | `[String]` | 可省略，可为 null |
| `data.skus` | `[String]` | 可省略，可为 null |
| `data.item_filters` | `[ItemFilterInput]` | 可省略，可为 null |
| `data.item_filters[].sku` | `String!` | 必填 |
| `data.item_filters[].location` | `String!` | 必填 |
| `data.client_ids` | `[String]` | 可省略，可为 null |
| `data.vendor_ids` | `[String]` | 可省略，可为 null |
| `data.tags` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters` | `ExclusionFiltersInput` | 可省略，可为 null |
| `data.exclusion_filters.exclusion_parameters` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters.exclude_location_type_ids` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters.last_n_days` | `Int` | 可省略，可为 null |

响应入口：`data.cycle_count_items_create.cycle_count`。request_id、complexity 保留在 `data.cycle_count_items_create` 下。

```python
response = await stub.CreateItemsCycleCount(pb.CreateItemsCycleCountRequest(**{"data": {"name": "SKU count", "warehouse_id": "W", "skus": ["SKU"]}}))
if response.code == 0:
    result = getattr(response.data, "cycle_count_items_create")
```


### CreateLocationsCycleCount

按库位创建循环盘点任务。mutation · `cycle_count_locations_create` · [API 文档](https://developer.shiphero.com/schema/mutations/cycle-count-locations-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#cycle-count-locations-create) · [静态语句](../shiphero_service/queries/cycle_count_locations_create.graphql)

按库位 prefixes、location_type_ids、client_ids 和 exclusion_filters 筛选；name、warehouse_id 必填。sort_by 支持数量或库位名称的正反排序。创建后读取队列和盘点状态。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateLocationsCycleCountInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.name` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.due_date` | `ISODateTime` | 可省略，可为 null |
| `data.sort_by` | `String` | 可省略，可为 null |
| `data.max_items` | `Int` | 可省略，可为 null |
| `data.assigned_user_ids` | `[String]` | 可省略，可为 null |
| `data.prefixes` | `[String]` | 可省略，可为 null |
| `data.location_type_ids` | `[String]` | 可省略，可为 null |
| `data.client_ids` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters` | `ExclusionFiltersInput` | 可省略，可为 null |
| `data.exclusion_filters.exclusion_parameters` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters.exclude_location_type_ids` | `[String]` | 可省略，可为 null |
| `data.exclusion_filters.last_n_days` | `Int` | 可省略，可为 null |

响应入口：`data.cycle_count_locations_create.cycle_count`。request_id、complexity 保留在 `data.cycle_count_locations_create` 下。

```python
response = await stub.CreateLocationsCycleCount(pb.CreateLocationsCycleCountRequest(**{'data': {'name': 'Location count', 'warehouse_id': 'W', 'prefixes': ['A-', 'B-'], 'exclusion_filters': {'last_n_days': 0}}}))
if response.code == 0:
    result = getattr(response.data, "cycle_count_locations_create")
```


### CreateRecountCycleCount

创建复盘任务。mutation · `cycle_count_recount_create` · [API 文档](https://developer.shiphero.com/schema/mutations/cycle-count-recount-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#cycle-count-recount-create) · [静态语句](../shiphero_service/queries/cycle_count_recount_create.graphql)

对先前盘点有差异的商品创建复盘任务，name、warehouse_id 必填；可按 skus、客户、供应商、标签及排除库位类型过滤。此接口不接受 item_filters 或 exclusion_filters 对象。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateRecountCycleCountInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.name` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.due_date` | `ISODateTime` | 可省略，可为 null |
| `data.sort_by` | `String` | 可省略，可为 null |
| `data.max_items` | `Int` | 可省略，可为 null |
| `data.assigned_user_ids` | `[String]` | 可省略，可为 null |
| `data.skus` | `[String]` | 可省略，可为 null |
| `data.client_ids` | `[String]` | 可省略，可为 null |
| `data.vendor_ids` | `[String]` | 可省略，可为 null |
| `data.tags` | `[String]` | 可省略，可为 null |
| `data.exclude_location_type_ids` | `[String]` | 可省略，可为 null |

响应入口：`data.cycle_count_recount_create.cycle_count`。request_id、complexity 保留在 `data.cycle_count_recount_create` 下。

```python
response = await stub.CreateRecountCycleCount(pb.CreateRecountCycleCountRequest(**{'data': {'name': 'Recount', 'warehouse_id': 'W', 'skus': ['S'], 'exclude_location_type_ids': ['T']}}))
if response.code == 0:
    result = getattr(response.data, "cycle_count_recount_create")
```

### GetCycleCount

查询指定循环盘点任务。query · `cycle_count` · [API 文档](https://developer.shiphero.com/schema/queries/cycle-count.html) · [EXAMPLES](https://developer.shiphero.com/examples/#cycle-count) · [静态语句](../shiphero_service/queries/cycle_count.graphql)

id 必填，为盘点批次公开编号。返回盘点状态、排队状态、百分比、已盘/未盘数量及 locations、skus 两组 total/counted 进度。仅查询已提交的任务，不把 QUEUED 状态视作盘点完成。analyze=true 时可仅返回复杂度。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String!` | 必填 |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.cycle_count.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetCycleCount(ParseDict({'id': 'CC', 'analyze': False}, pb.GetCycleCountRequest()))
if response.code == 0:
    result = response.data.cycle_count
```


### ListCycleCounts

查询循环盘点任务列表。query · `cycle_counts` · [API 文档](https://developer.shiphero.com/schema/queries/cycle-counts.html) · [EXAMPLES](https://developer.shiphero.com/examples/#cycle-counts) · [静态语句](../shiphero_service/queries/cycle_counts.graphql)

warehouse_id 必填。status 仅接受 uncounted、in_progress、closed 数组，count_type 使用官方枚举数组；日期以 ISODateTime 传入，按创建时间筛选，同时提供 date_from、date_to 时，结束时间不能早于开始时间。无效状态或时间范围在请求上游前拒绝。返回上游默认大小的一页，保留 edges、cursor、pageInfo；当前 RPC 不暴露 Connection 上的 first/after，不自动翻页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String!` | 必填 |
| `customer_account_id` | `String` | 可省略，可为 null |
| `sku` | `String` | 可省略，可为 null |
| `status` | `[String]` | 可省略，可为 null |
| `count_type` | `[DSCycleCountBatchCountTypes]` | 可省略，可为 null；PRODUCTS, LOCATIONS, RECOUNT |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.cycle_counts.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListCycleCounts(ParseDict({'warehouse_id': 'W', 'status': ['in_progress'], 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListCycleCountsRequest()))
if response.code == 0:
    result = response.data.cycle_counts
```


## 包装

### GetCarrierBox

查询指定承运商包装箱。query · `carrier_box` · [API 文档](https://developer.shiphero.com/schema/queries/carrier-box.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/carrier-box.html#query) · [静态语句](../shiphero_service/queries/carrier_box.graphql)

box_code 必填，warehouse_identifier 按仓库显示标识筛选。返回承运商包装的库存、启用状态、条码、国际运输标志及尺寸；price、area 为 Decimal，保持精确字符串，尺寸保持官方 String 类型。analyze=true 只分析复杂度，业务 data 可缺省。本接口不分页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `box_code` | `String!` | 必填 |
| `warehouse_identifier` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.carrier_box.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetCarrierBox(ParseDict({'box_code': 'STANDARD', 'warehouse_identifier': 'Primary', 'analyze': False}, pb.GetCarrierBoxRequest()))
if response.code == 0:
    result = response.data.carrier_box
```

### ListCarrierBoxes

查询承运商包装箱列表。query · `carrier_boxes` · [API 文档](https://developer.shiphero.com/schema/queries/carrier-boxes.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/carrier-boxes.html#query) · [静态语句](../shiphero_service/queries/carrier_boxes.graphql)

按仓库公开编号、显示标识、承运商和启用/库存状态筛选。false 明确保留。返回 data.edges[].node、cursor、pageInfo 及 total_count；RPC 与当前官方操作页一致，不新增根级 first/after，使用上游默认页大小，不自动遍历。关联 Dimensions 使用官方 String。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `warehouse_identifier` | `String` | 可省略，可为 null |
| `carrier` | `String` | 可省略，可为 null |
| `only_active` | `Boolean` | 可省略，可为 null |
| `only_in_stock` | `Boolean` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.carrier_boxes.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListCarrierBoxes(ParseDict({'warehouse_id': 'W', 'carrier': 'ups', 'only_active': False, 'only_in_stock': False}, pb.ListCarrierBoxesRequest()))
if response.code == 0:
    result = response.data.carrier_boxes
```

### GetCustomBox

查询指定自定义包装箱。query · `custom_box` · [API 文档](https://developer.shiphero.com/schema/queries/custom-box.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/custom-box.html#query) · [静态语句](../shiphero_service/queries/custom_box.graphql)

id 在官方 Schema 中为可选 String，使用包装公开编号定位。返回历史 int64 编号、启用状态、库存、包装类型和尺寸。cost、price 使用 Decimal 字符串，不转换为浮点数；analyze=true 时允许业务 data 缺省。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.custom_box.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetCustomBox(ParseDict({'id': 'BOX', 'analyze': False}, pb.GetCustomBoxRequest()))
if response.code == 0:
    result = response.data.custom_box
```

### ListCustomBoxes

查询自定义包装箱列表。query · `custom_boxes` · [API 文档](https://developer.shiphero.com/schema/queries/custom-boxes.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/custom-boxes.html#query) · [静态语句](../shiphero_service/queries/custom_boxes.graphql)

按仓库及包装启用/有库存标志筛选，保留显式 false。返回上游默认大小的一页，保留 total_count、pageInfo、edges[].cursor 和完整包装节点；当前 RPC 不暴露 Connection 上的分页参数，不自动翻页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `only_active` | `Boolean` | 可省略，可为 null |
| `only_in_stock` | `Boolean` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.custom_boxes.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListCustomBoxes(ParseDict({'warehouse_id': 'W', 'only_active': False, 'only_in_stock': False}, pb.ListCustomBoxesRequest()))
if response.code == 0:
    result = response.data.custom_boxes
```

### UpdateCarrierBox

更新承运商包装箱配置。mutation · `carrier_box_update` · [API 文档](https://developer.shiphero.com/schema/mutations/carrier-box-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/carrier-box-update.html#mutation) · [静态语句](../shiphero_service/queries/carrier_box_update.graphql)

box_code、warehouse_id 必填。on_hand、price 省略或显式 null 时按官方行为保留当前值，显式 0/0.00 原样发送；price 使用 Decimal 字符串。返回 carrier_box 的完整官方字段和尺寸，不推断为自定义包装接口。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateCarrierBoxInput!` | 必填 |
| `data.box_code` | `String!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.on_hand` | `Int` | 可省略，可为 null |
| `data.price` | `Decimal` | 可省略，可为 null |

响应入口：`data.carrier_box_update.carrier_box`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateCarrierBox(ParseDict({'data': {'box_code': 'STANDARD', 'warehouse_id': 'W', 'on_hand': 0, 'price': '0.00'}}, pb.UpdateCarrierBoxRequest()))
if response.code == 0:
    result = response.data.carrier_box_update
```


### CreateCustomBox

创建自定义包装箱。mutation · `custom_box_create` · [API 文档](https://developer.shiphero.com/schema/mutations/custom-box-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/custom-box-create.html#mutation) · [静态语句](../shiphero_service/queries/custom_box_create.graphql)

name、warehouse_id、dimensions 必填。dimensions 依 Schema 的 DimensionsInput 使用 String，不照抄示例中的浮点对象；其四个子字段按官方可选性保留。barcode、on_hand、price、active、packaging_type 的默认值由上游处理，服务不补写；显式 0、false 和空字符串与省略区分。返回 custom_box，包含精确金额、库存、包装类型和 int64 历史编号。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateCustomBoxInput!` | 必填 |
| `data.name` | `String!` | 必填 |
| `data.barcode` | `String` | 可省略，可为 null；上游默认 "" |
| `data.warehouse_id` | `String!` | 必填 |
| `data.dimensions` | `DimensionsInput!` | 必填 |
| `data.dimensions.weight` | `String` | 可省略，可为 null |
| `data.dimensions.height` | `String` | 可省略，可为 null |
| `data.dimensions.width` | `String` | 可省略，可为 null |
| `data.dimensions.length` | `String` | 可省略，可为 null |
| `data.on_hand` | `Int` | 可省略，可为 null；上游默认 0 |
| `data.price` | `Decimal` | 可省略，可为 null；上游默认 "0.00" |
| `data.active` | `Boolean` | 可省略，可为 null；上游默认 true |
| `data.packaging_type` | `String` | 可省略，可为 null；上游默认 "" |

响应入口：`data.custom_box_create.custom_box`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateCustomBox(ParseDict({'data': {'name': '12x10x4 Box', 'warehouse_id': 'W', 'dimensions': {'length': '12.5', 'width': '10', 'height': '4', 'weight': '0'}, 'on_hand': 0, 'price': '0.00', 'active': False}}, pb.CreateCustomBoxRequest()))
if response.code == 0:
    result = response.data.custom_box_create
```


### DeleteCustomBox

删除自定义包装箱。mutation · `custom_box_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/custom-box-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/custom-box-delete.html#mutation) · [静态语句](../shiphero_service/queries/custom_box_delete.graphql)

custom_box_id 必填，使用自定义包装公开编号。返回官方 ok，false 原样保留；不把请求参数改名为通用 id。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteCustomBoxInput!` | 必填 |
| `data.custom_box_id` | `String!` | 必填 |

响应入口：`data.custom_box_delete.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.DeleteCustomBox(ParseDict({'data': {'custom_box_id': 'BOX'}}, pb.DeleteCustomBoxRequest()))
if response.code == 0:
    result = response.data.custom_box_delete
```


### UpdateCustomBox

更新自定义包装箱规格。mutation · `custom_box_update` · [API 文档](https://developer.shiphero.com/schema/mutations/custom-box-update.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/custom-box-update.html#mutation) · [静态语句](../shiphero_service/queries/custom_box_update.graphql)

custom_box_id 必填。其他字段省略或显式 null 时由上游保留当前值；显式 false、0、0.00 和空条码不能在变量组装中丢失。dimensions 使用官方 String 子字段，price 为 Decimal 字符串；返回更新后的完整 custom_box。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateCustomBoxInput!` | 必填 |
| `data.custom_box_id` | `String!` | 必填 |
| `data.name` | `String` | 可省略，可为 null |
| `data.barcode` | `String` | 可省略，可为 null |
| `data.warehouse_id` | `String` | 可省略，可为 null |
| `data.on_hand` | `Int` | 可省略，可为 null |
| `data.price` | `Decimal` | 可省略，可为 null |
| `data.active` | `Boolean` | 可省略，可为 null |
| `data.dimensions` | `DimensionsInput` | 可省略，可为 null |
| `data.dimensions.weight` | `String` | 可省略，可为 null |
| `data.dimensions.height` | `String` | 可省略，可为 null |
| `data.dimensions.width` | `String` | 可省略，可为 null |
| `data.dimensions.length` | `String` | 可省略，可为 null |
| `data.packaging_type` | `String` | 可省略，可为 null |

响应入口：`data.custom_box_update.custom_box`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateCustomBox(ParseDict({'data': {'custom_box_id': 'BOX', 'on_hand': 0, 'price': '0.00', 'active': False, 'barcode': ''}}, pb.UpdateCustomBoxRequest()))
if response.code == 0:
    result = response.data.custom_box_update
```


## 数据导出

### ListDataExports

查询数据导出任务及文件。query · `data_exports` · [API 文档](https://developer.shiphero.com/schema/queries/data-exports.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/data-exports.html#query) · [静态语句](../shiphero_service/queries/data_exports.graphql)

export_types 为必填枚举数组，FULL 与 DELTA 可以同时请求，不能把官方网页 Variables 的字符串 [FULL, DELTA] 当作一个枚举值。modules 同样为枚举数组。timestamp_from 为包含的 UTC 起点，timestamp_to 为不包含的终点；提供终点时须提供起点，终点省略由上游采用当前时间，两个时间均省略则取最新导出。返回 full[]、delta[] 下的 modules[].tables[].files[]，一张表有多个文件时应全部读取；size 为字节数，使用 int64，signed_url 原样返回，服务不下载文件。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `export_types` | `[DataExportType!]!` | 必填；FULL, DELTA |
| `timestamp_from` | `ISODateTime` | 可省略，可为 null |
| `timestamp_to` | `ISODateTime` | 可省略，可为 null |
| `modules` | `[DataExportModuleName!]` | 可省略，可为 null；ORDERS, SHIPMENTS, RETURNS, PRODUCTS, INVENTORY, PURCHASE_ORDERS, THREEPL, USERS, LABOR, LVK, WHOLESALE |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.data_exports.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListDataExports(ParseDict({'export_types': ['FULL', 'DELTA'], 'timestamp_from': '2026-12-01T00:00:00Z', 'timestamp_to': '2026-12-16T00:00:00Z', 'modules': ['ORDERS'], 'analyze': False}, pb.ListDataExportsRequest()))
if response.code == 0:
    result = response.data.data_exports
```

### GetLakeheroDataExport

查询LakeHero 数据导出信息。query · `lakehero_data_export` · [API 文档](https://developer.shiphero.com/schema/queries/lakehero-data-export.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/lakehero-data-export.html#query) · [静态语句](../shiphero_service/queries/lakehero_data_export.graphql)

date 使用 YYYY-MM-DD，非 null 值在请求上游前校验日期有效性，校验后仍保留原始字符串。run_hour_utc 用于选择最接近的 UTC 导出批次。可选字段省略时交由上游处理默认行为。返回 files[] 的表名、签名下载地址、创建时间、int64 字节数、FULL/DELTA 类型和批次时间，并保留 expires_at；服务不下载或合并文件，不照抄网页不具备实际业务意义的示例小时 100。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `date` | `String` | 可省略，可为 null |
| `run_hour_utc` | `Int` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.lakehero_data_export.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetLakeheroDataExport(ParseDict({'date': '2026-12-15', 'run_hour_utc': 0, 'analyze': False}, pb.GetLakeheroDataExportRequest()))
if response.code == 0:
    result = response.data.lakehero_data_export
```


### GetRecurringDataExport

查询周期性数据导出信息。query · `recurring_data_export` · [API 文档](https://developer.shiphero.com/schema/queries/recurring-data-export.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/recurring-data-export.html#query) · [静态语句](../shiphero_service/queries/recurring_data_export.graphql)

date 按 YYYY-MM-DD 传入，非 null 值在请求上游前校验日期有效性。run_hour_utc 指定 UTC 批次小时，省略时采用上游默认查询行为。与 LakeHero 导出接口使用相同的官方返回类型，保留 files[] 的表名、签名链接、int64 字节数、导出类型和运行时间，以及 expires_at。RPC 不下载文件或把文件内容转换为 JSON；校验后的日期字符串和批次筛选原样发送。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `date` | `String` | 可省略，可为 null |
| `run_hour_utc` | `Int` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.recurring_data_export.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetRecurringDataExport(ParseDict({'date': '2026-12-15', 'run_hour_utc': 0, 'analyze': False}, pb.GetRecurringDataExportRequest()))
if response.code == 0:
    result = response.data.recurring_data_export
```


## 人员绩效

### ListLaborJobs

查询人工作业任务。query · `labor_jobs` · [API 文档](https://developer.shiphero.com/schema/queries/labor-jobs.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/labor-jobs.html#query) · [静态语句](../shiphero_service/queries/labor_jobs.graphql)

warehouse_id 必填，使用 Base64 公开仓库编号。first 省略时由上游采用 20，后续页使用本接口的 cursor，不能改名为 after。原样保留 edges[].node 与 page_info.has_next_page、has_previous_page、start_cursor、end_cursor；edges 没有 Relay cursor 字段。父任务和子任务按官方展示展开，并在更深的 parent_job 保留 id/name/type，避免无限循环。官方标注该接口为 EXPERIMENTAL，可能无通知变更、重命名或删除，并明确要求不要用于集成。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String!` | 必填 |
| `first` | `Int` | 可省略，可为 null |
| `cursor` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.labor_jobs.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListLaborJobs(ParseDict({'warehouse_id': 'V2FyZWhvdXNlOjEyMzQ=', 'first': 20, 'analyze': False}, pb.ListLaborJobsRequest()))
if response.code == 0:
    result = response.data.labor_jobs
```

### ListLaborUnits

查询人工服务计量单位。query · `labor_units` · [API 文档](https://developer.shiphero.com/schema/queries/labor-units.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/labor-units.html#query) · [静态语句](../shiphero_service/queries/labor_units.graphql)

按仓库公开编号查询计费劳动单位，保留 id、int64 legacy_id、name、warehouse_id。此接口使用 Relay 的 pageInfo、edges[].cursor，与 labor_jobs/labor_workers 的 page_info 结构不同。返回上游默认大小的当前页，RPC 不额外暴露 Connection 上的分页参数。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.labor_units.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListLaborUnits(ParseDict({'warehouse_id': 'W', 'analyze': False}, pb.ListLaborUnitsRequest()))
if response.code == 0:
    result = response.data.labor_units
```

### ListLaborWorkers

查询仓库作业人员。query · `labor_workers` · [API 文档](https://developer.shiphero.com/schema/queries/labor-workers.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/labor-workers.html#query) · [静态语句](../shiphero_service/queries/labor_workers.graphql)

warehouse_id 必填，使用 Base64 公开仓库编号。使用 first、cursor 分页，上游默认每页 20；page_info 与字段名保持原样，edges 不添加不存在的 cursor。返回工人资料、告警数组、特殊项目、当前班次、排班管理、当前活动和分配任务；活动及任务中的父任务按静态语句有限展开。官方标注该接口为 EXPERIMENTAL，可能无通知变更、重命名或删除，并明确要求不要用于集成。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String!` | 必填 |
| `first` | `Int` | 可省略，可为 null |
| `cursor` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.labor_workers.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListLaborWorkers(ParseDict({'warehouse_id': 'V2FyZWhvdXNlOjEyMzQ=', 'first': 20, 'analyze': False}, pb.ListLaborWorkersRequest()))
if response.code == 0:
    result = response.data.labor_workers
```

### GetPackersPerformanceDashboard

查询打包人员绩效统计。query · `packers_performance_dashboard` · [API 文档](https://developer.shiphero.com/schema/queries/packers-performance-dashboard.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/packers-performance-dashboard.html#query) · [静态语句](../shiphero_service/queries/packers_performance_dashboard.graphql)

warehouse_id 为 ID!，原样发送该绩效接口认可的仓库标识；不要从 labor_workers 的 String! 规则推断它必须采用相同格式。日期严格按当前 Schema 的 ISODateTime 声明，first/cursor 使用 Workforce 分页，上游默认每页 20；保留 page_info 和无 cursor 的 edges。装箱耗时、在岗时长、告警时长以秒表示；score、productivity 及所有 Float 使用 double。统计装箱事件数量可能与唯一发货单数量不同。上游旧说明中的 String 日期示例不能覆盖当前 Schema 类型。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `ID!` | 必填 |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `first` | `Int` | 可省略，可为 null |
| `cursor` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.packers_performance_dashboard.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetPackersPerformanceDashboard(ParseDict({'warehouse_id': '1234', 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'first': 20, 'analyze': False}, pb.GetPackersPerformanceDashboardRequest()))
if response.code == 0:
    result = response.data.packers_performance_dashboard
```


### ListPacksPerDay

查询每日打包数量。query · `packs_per_day` · [API 文档](https://developer.shiphero.com/schema/queries/packs-per-day.html) · [EXAMPLES](https://developer.shiphero.com/examples/#packs-per-day) · [静态语句](../shiphero_service/queries/packs_per_day.graphql)

按仓库、操作用户、订单 ID/订单号和日期查询打包记录，保留包裹字段、发货与订单的官方完整展开关联。RPC 返回默认页大小的一页，保留 Relay pageInfo、edges[].cursor；循环关联按文件内边界片段有限展开。EXAMPLES 说明 date_to 不包含终点；Schema 的通用参数说明写作包含终点，两处描述不一致，本服务直接转发时间，不自行加一天或改写边界。legacy_id 保持 int64，数量 0 和布尔 false 原样映射。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `user_id` | `String` | 可省略，可为 null |
| `order_id` | `String` | 可省略，可为 null |
| `order_number` | `String` | 可省略，可为 null |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.packs_per_day.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListPacksPerDay(ParseDict({'warehouse_id': 'W', 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListPacksPerDayRequest()))
if response.code == 0:
    result = response.data.packs_per_day
```


### GetPickersPerformanceDashboard

查询拣货人员绩效统计。query · `pickers_performance_dashboard` · [API 文档](https://developer.shiphero.com/schema/queries/pickers-performance-dashboard.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/pickers-performance-dashboard.html#query) · [静态语句](../shiphero_service/queries/pickers_performance_dashboard.graphql)

warehouse_id 为 ID!，使用该统计接口认可的仓库标识。日期按当前 Schema 使用 ISODateTime。first/cursor 分页保持 page_info.has_next_page 等名称，不改成 after/pageInfo。保留批次、订单、件数、拣货时间、转移时间、在岗时间、告警时间、评分和生产率，所有时长以秒表示，Float 使用 double。此接口为官方实验性统计入口，调用方需关注上游兼容性。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `ID!` | 必填 |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `first` | `Int` | 可省略，可为 null |
| `cursor` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.pickers_performance_dashboard.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetPickersPerformanceDashboard(ParseDict({'warehouse_id': '1234', 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'first': 20, 'analyze': False}, pb.GetPickersPerformanceDashboardRequest()))
if response.code == 0:
    result = response.data.pickers_performance_dashboard
```


### ListPicksPerDay

查询每日拣货数量。query · `picks_per_day` · [API 文档](https://developer.shiphero.com/schema/queries/picks-per-day.html) · [EXAMPLES](https://developer.shiphero.com/examples/#line-items-pick) · [静态语句](../shiphero_service/queries/picks_per_day.graphql)

按仓库与 ISODateTime 范围查询拣货记录，完整保留官方展开的 line_item、order 及各层数组、分页和关联。返回默认页大小的一页，不自动遍历，日期和游标不改写。官方使用说明将 date_to 描述为不包含终点，但当前 Schema 的通用参数说明写作包含终点，本服务原样传递，未通过真实账户验证该边界差异。拣货数量、当前数量为 0 时保留 presence；循环关联使用文件内固定边界片段。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.picks_per_day.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListPicksPerDay(ParseDict({'warehouse_id': 'W', 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListPicksPerDayRequest()))
if response.code == 0:
    result = response.data.picks_per_day
```


## LPN

### ListLicensePlateNumbers

查询物流容器编号及关联信息。query · `license_plate_numbers` · [API 文档](https://developer.shiphero.com/schema/queries/license-plate-numbers.html) · [EXAMPLES](https://developer.shiphero.com/examples/#license-plate-numbers) · [静态语句](../shiphero_service/queries/license_plate_numbers.graphql)

可按 LPN ID、订单、条码、仓库、库位、父容器、状态、容器类型、SKU、批次、库存记录和客户账户过滤，创建/更新时间支持 ISODateTime 范围。status 省略时由上游使用 UNUSED、INUSE、USED，不补写默认值；枚举数组逐项校验。返回 LicensePlateNumberV2 的仓库、库位、orders、父容器、嵌套容器及 line_items，完整保留官方当前页已展开字段。循环关系在文件内使用明确的边界片段，仅保留相关对象的标识、业务摘要及本层分页结构；更深的 V2 容器保留标识、类型、状态、位置和时间，避免循环展开造成不必要的复杂度。所有 Connection 保留本层分页结构；当前 RPC 不额外增加 Connection 游标参数，返回上游默认页大小。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `ids` | `[String]` | 可省略，可为 null |
| `order_ids` | `[String]` | 可省略，可为 null |
| `barcodes` | `[String]` | 可省略，可为 null |
| `warehouse_id` | `String` | 可省略，可为 null |
| `location_ids` | `[String]` | 可省略，可为 null |
| `parent_lpn_ids` | `[String]` | 可省略，可为 null |
| `status` | `[LicensePlateNumberV2Status]` | 可省略，可为 null；UNUSED, INUSE, USED, DELETED |
| `container_types` | `[LicensePlateNumberV2ContainerType]` | 可省略，可为 null；BOX, PALLET, STAGING |
| `skus` | `[String]` | 可省略，可为 null |
| `lot_ids` | `[String]` | 可省略，可为 null |
| `item_bin_ids` | `[String]` | 可省略，可为 null |
| `customer_account_ids` | `[String]` | 可省略，可为 null |
| `created_from` | `ISODateTime` | 可省略，可为 null |
| `created_to` | `ISODateTime` | 可省略，可为 null |
| `updated_from` | `ISODateTime` | 可省略，可为 null |
| `updated_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.license_plate_numbers.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListLicensePlateNumbers(ParseDict({'warehouse_id': 'W', 'barcodes': ['LPN-1'], 'status': ['INUSE'], 'analyze': False}, pb.ListLicensePlateNumbersRequest()))
if response.code == 0:
    result = response.data.license_plate_numbers
```

### CreateLicensePlateNumbers

创建物流容器编号。mutation · `license_plate_numbers_create` · [API 文档](https://developer.shiphero.com/schema/mutations/license-plate-numbers-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/license-plate-numbers-create.html#mutation) · [静态语句](../shiphero_service/queries/license_plate_numbers_create.graphql)

warehouse_id、container_type、quantity 必填，数量范围 1–1300。支持 BOX、PALLET、STAGING；官方示例也展示小写 pallet，校验容器类型不区分大小写并保留原值转发。可选条码数组的数量须等于 quantity，忽略大小写后唯一，最长 22 字符，以字母/数字开头且仅含字母、数字或 . _ / + -；账户内条码是否占用由上游判断。返回 license_plate_numbers 普通数组及完整展开的仓库、库位、订单、批次和容器关联，循环关系按本文件边界结束。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateLicensePlateNumbersInput!` | 必填 |
| `data.warehouse_id` | `String!` | 必填 |
| `data.container_type` | `String!` | 必填 |
| `data.quantity` | `Int!` | 必填 |
| `data.barcodes` | `[String!]` | 可省略，可为 null |

响应入口：`data.license_plate_numbers_create.license_plate_numbers[]`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateLicensePlateNumbers(ParseDict({'data': {'warehouse_id': 'W', 'container_type': 'PALLET', 'quantity': 2, 'barcodes': ['LPN-001', 'LPN-002']}}, pb.CreateLicensePlateNumbersRequest()))
if response.code == 0:
    result = response.data.license_plate_numbers_create
```


### MoveLicensePlateNumbers

移动 LPN 对应物流单元。mutation · `license_plate_numbers_move` · [API 文档](https://developer.shiphero.com/schema/mutations/license-plate-numbers-move.html) · [EXAMPLES](https://developer.shiphero.com/examples/#license-plate-numbers-move) · [静态语句](../shiphero_service/queries/license_plate_numbers_move.graphql)

lpn_ids 必填，一次最多 1000 个。未提供 destination_lpn_id 或显式 null 时，destination_location_id 必须提供；提供目标 LPN 时可省略库位并由上游采用其位置。若目标 LPN 当前为 UNUSED，仍须提供目标库位，该状态依赖约束交由上游判断，服务不额外读取账户。返回移动后的普通 LPN 数组；省略、null 和空字符串不混同，不自行拆解 ID。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `MoveLicensePlateNumbersInput!` | 必填 |
| `data.lpn_ids` | `[String!]!` | 必填 |
| `data.destination_location_id` | `String` | 可省略，可为 null |
| `data.destination_lpn_id` | `String` | 可省略，可为 null |

响应入口：`data.license_plate_numbers_move.license_plate_numbers[]`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.MoveLicensePlateNumbers(ParseDict({'data': {'lpn_ids': ['LPN'], 'destination_location_id': 'LOCATION'}}, pb.MoveLicensePlateNumbersRequest()))
if response.code == 0:
    result = response.data.license_plate_numbers_move
```


## 通用

### GetNode

查询按全局 ID 获取节点对象。query · `node` · [API 文档](https://developer.shiphero.com/schema/queries/node.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/node.html#query) · [静态语句](../shiphero_service/queries/query_node.graphql)

Query 根 node 使用全局 ID! 查询 Relay Node，按官方当前操作页仅返回 Node.id。它不使用 request_id/complexity/data 的 GraphQL 包装，RPC 路径为 data.node.id；不会虚构上游不存在的字段。此封装名为 GetNode，静态文件为 query_node.graphql，与 Mutation 根的同名 node 分开维护。未解析公开 ID 中的类型或数字。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `ID!` | 必填 |

响应入口：`data.node.id`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetNode(ParseDict({'id': 'T3JkZXI6MTIzNA=='}, pb.GetNodeRequest()))
if response.code == 0:
    result = response.data.node
```

### GetUuid

查询旧版 ID 对应的全局标识。query · `uuid` · [API 文档](https://developer.shiphero.com/schema/queries/uuid.html) · [EXAMPLES](https://developer.shiphero.com/examples/#uuid) · [静态语句](../shiphero_service/queries/uuid.graphql)

legacy_id、entity 必填；legacy_id 按当前 Schema 使用 BigInt! 和 Protobuf int64，避免照抄旧说明中的 Int! 而截断大整数。entity 逐项采用当前 EntityType 官方枚举值。使用 ParseDict 时可将 int64 写成十进制字符串，服务校验后向上游发送整数，不拆解或重建公开 ID。返回 data.uuid.data.id 和 legacy_id，analyze=true 可仅估算复杂度。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `legacy_id` | `BigInt!` | 必填 |
| `entity` | `EntityType!` | 必填；Account, User, Warehouse, PurchaseOrder, Order, LineItem, Return, Product, Bin, LocationType, PurchaseOrderLineItem, ReturnItem, Shipment, ShippedLineItem, WarehouseProduct, Vendor, Tote |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.uuid.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetUuid(ParseDict({'legacy_id': '9007199254740993', 'entity': 'Order', 'analyze': False}, pb.GetUuidRequest()))
if response.code == 0:
    result = response.data.uuid
```


### GetMutationNode

按全局 ID 返回节点；不代表通用更新操作。mutation · `node` · [API 文档](https://developer.shiphero.com/schema/mutations/node.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/node.html#mutation) · [静态语句](../shiphero_service/queries/mutation_node.graphql)

这是 Mutation 根上的 Relay node，官方参数直接为 id: ID!，没有 data 输入对象。按当前操作页仅返回 Node.id，不虚构 request_id、complexity 或其他实体字段。RPC 使用 GetMutationNode，文件名 mutation_node.graphql，与 Query 根 GetNode/query_node.graphql 独立维护；保留官方操作种类，不把它重写成 Query。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `ID!` | 必填 |

响应入口：`data.node.id`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetMutationNode(ParseDict({'id': 'T3JkZXI6MTIzNA=='}, pb.GetMutationNodeRequest()))
if response.code == 0:
    result = response.data.node
```


## 运输容器

### GetShippingContainer

查询指定运输容器。query · `shipping_container` · [API 文档](https://developer.shiphero.com/schema/queries/shipping-container.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/shipping-container.html#query) · [静态语句](../shiphero_service/queries/shipping_container.graphql)

按运输容器公开编号查询，id 在 Schema 中可选。保留容器编号、承运商、运输方式数组、备注、需要舱单标志及创建/修改/发运时间，完整展开 shipping_labels 与 shipping_container_labels 两组连接及官方页中已展开的关联。嵌套分页各自保留 pageInfo/edges/cursor，使用默认页大小；循环关系仅在明确边界片段展开到标识和摘要。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.shipping_container.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetShippingContainer(ParseDict({'id': 'CONTAINER', 'analyze': False}, pb.GetShippingContainerRequest()))
if response.code == 0:
    result = response.data.shipping_container
```

### ListShippingContainers

查询运输容器列表。query · `shipping_containers` · [API 文档](https://developer.shiphero.com/schema/queries/shipping-containers.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/shipping-containers.html#query) · [静态语句](../shiphero_service/queries/shipping_containers.graphql)

按仓库、承运商、运输方式及创建/更新/发运时间过滤运输容器。主列表保留 total_count、pageInfo、edges[].cursor，各容器的两组标签 Connection 分层保留，不平铺。当前 RPC 与操作页一致使用 Connection 默认页大小，不额外添加根级 first/after。官方循环关联按静态语句中的有限边界返回，所有 int64、金额字符串、布尔值和数组保持类型。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `warehouse_id` | `String` | 可省略，可为 null |
| `carrier` | `String` | 可省略，可为 null |
| `shipping_method` | `String` | 可省略，可为 null |
| `created_from` | `ISODateTime` | 可省略，可为 null |
| `created_to` | `ISODateTime` | 可省略，可为 null |
| `updated_from` | `ISODateTime` | 可省略，可为 null |
| `updated_to` | `ISODateTime` | 可省略，可为 null |
| `shipped_date_from` | `ISODateTime` | 可省略，可为 null |
| `shipped_date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.shipping_containers.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListShippingContainers(ParseDict({'warehouse_id': 'W', 'carrier': 'ups', 'created_from': '2026-12-01T00:00:00Z', 'created_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListShippingContainersRequest()))
if response.code == 0:
    result = response.data.shipping_containers
```

### AddShippingLabelToContainer

为运输容器添加面单。mutation · `shipping_container_add_shipping_label` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-container-add-shipping-label.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-container-add-shipping-label.html#mutation) · [静态语句](../shiphero_service/queries/shipping_container_add_shipping_label.graphql)

shipping_label_id 必填，shipping_container_id 与 shipping_container_barcode 至少提供一项，保留官方两种定位方式；两项同时传入时不在服务内替换或重写。返回更新后的 shipping_container，包含两组标签连接及官方已展开关联；循环关系按本文件边界结束，分页保持本层结构。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `AddShippingLabelToShippingContainerInput!` | 必填 |
| `data.shipping_label_id` | `String!` | 必填 |
| `data.shipping_container_id` | `String` | 可省略，可为 null |
| `data.shipping_container_barcode` | `String` | 可省略，可为 null |

响应入口：`data.shipping_container_add_shipping_label.shipping_container`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.AddShippingLabelToContainer(ParseDict({'data': {'shipping_label_id': 'LABEL', 'shipping_container_id': 'CONTAINER'}}, pb.AddShippingLabelToContainerRequest()))
if response.code == 0:
    result = response.data.shipping_container_add_shipping_label
```


### CreateShippingContainers

创建运输容器。mutation · `shipping_container_create` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-container-create.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-container-create.html#mutation) · [静态语句](../shiphero_service/queries/shipping_container_create.graphql)

carrier 必填。warehouse_id 省略时使用上游用户仓库；methods 省略默认空数组，quantity 省略默认 1，创建数量校验为 1–100，服务不补写默认值。返回 shipping_containers 普通对象数组，不误当作单个容器或 Connection；每个容器保留官方完整展开的标签、订单等关联。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateShippingContainerInput!` | 必填 |
| `data.carrier` | `String!` | 必填 |
| `data.warehouse_id` | `String` | 可省略，可为 null |
| `data.methods` | `[String]` | 可省略，可为 null；上游默认 [] |
| `data.quantity` | `Int` | 可省略，可为 null；上游默认 1 |

响应入口：`data.shipping_container_create.shipping_containers[]`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateShippingContainers(ParseDict({'data': {'carrier': 'ups', 'warehouse_id': 'W', 'methods': ['ups_ground'], 'quantity': 2}}, pb.CreateShippingContainersRequest()))
if response.code == 0:
    result = response.data.shipping_container_create
```


### DeleteShippingContainers

删除运输容器。mutation · `shipping_container_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-container-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-container-delete.html#mutation) · [静态语句](../shiphero_service/queries/shipping_container_delete.graphql)

shipping_container_ids 为必填数组，一次最多 100 个，保留显式空数组与未传的区别。由上游删除目标容器，返回 ok，不虚构 deleted_ids。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteShippingContainerInput!` | 必填 |
| `data.shipping_container_ids` | `[String]!` | 必填 |

响应入口：`data.shipping_container_delete.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.DeleteShippingContainers(ParseDict({'data': {'shipping_container_ids': ['CONTAINER']}}, pb.DeleteShippingContainersRequest()))
if response.code == 0:
    result = response.data.shipping_container_delete
```


### PrintShippingContainerBarcodeLabels

打印运输容器条码标签。mutation · `shipping_container_print_barcode_labels` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-container-print-barcode-labels.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-container-print-barcode-labels.html#mutation) · [静态语句](../shiphero_service/queries/shipping_container_print_barcode_labels.graphql)

shipping_container_ids 必填，print_single_document 省略由上游默认 false，显式 false 保留。完整返回 barcode_label_urls[] 的 shipping_container_id/url 与合并文档 barcode_labels_url；是否合并由上游执行，服务不下载或拼接 PDF。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `PrintShippingContainerBarcodeLabelsInput!` | 必填 |
| `data.shipping_container_ids` | `[String]!` | 必填 |
| `data.print_single_document` | `Boolean` | 可省略，可为 null；上游默认 false |

响应入口：`data.shipping_container_print_barcode_labels.barcode_label_urls[]`、`data.shipping_container_print_barcode_labels.barcode_labels_url`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.PrintShippingContainerBarcodeLabels(ParseDict({'data': {'shipping_container_ids': ['CONTAINER'], 'print_single_document': False}}, pb.PrintShippingContainerBarcodeLabelsRequest()))
if response.code == 0:
    result = response.data.shipping_container_print_barcode_labels
```


### RemoveShippingLabelFromContainer

移除运输容器关联面单。mutation · `shipping_container_remove_shipping_label` · [API 文档](https://developer.shiphero.com/schema/mutations/shipping-container-remove-shipping-label.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/shipping-container-remove-shipping-label.html#mutation) · [静态语句](../shiphero_service/queries/shipping_container_remove_shipping_label.graphql)

shipping_label_id 必填，并须提供容器 ID 或条码至少一项。仅移除指定容器关联，返回 ok；不自行删除面单、退款或修改其他容器。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `RemoveShippingLabelFromShippingContainerInput!` | 必填 |
| `data.shipping_label_id` | `String!` | 必填 |
| `data.shipping_container_id` | `String` | 可省略，可为 null |
| `data.shipping_container_barcode` | `String` | 可省略，可为 null |

响应入口：`data.shipping_container_remove_shipping_label.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.RemoveShippingLabelFromContainer(ParseDict({'data': {'shipping_label_id': 'LABEL', 'shipping_container_barcode': 'SC-1'}}, pb.RemoveShippingLabelFromContainerRequest()))
if response.code == 0:
    result = response.data.shipping_container_remove_shipping_label
```


## 周转箱

### GetTote

查询指定周转箱。query · `tote` · [API 文档](https://developer.shiphero.com/schema/queries/tote.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/tote.html#query) · [静态语句](../shiphero_service/queries/tote.graphql)

可按 id 或条码结合仓库查询周转箱，三个筛选项按官方 Schema 均可省略。返回周转箱名称、条码及文件地址、颜色、运输箱标志、最后活动、已拣数量、状态和仓库；orders、picks 为普通对象数组，不能改成 Connection。按官方页保留已展开的订单、拣货、库位、商品和批次关系，循环关联在文件内通过有限边界结束；嵌套 Connection 返回本层默认大小的页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `id` | `String` | 可省略，可为 null |
| `barcode` | `String` | 可省略，可为 null |
| `warehouse_id` | `String` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.tote.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.GetTote(ParseDict({'barcode': 'TOTE-1', 'warehouse_id': 'W', 'analyze': False}, pb.GetToteRequest()))
if response.code == 0:
    result = response.data.tote
```

### ListToteHistory

查询周转箱历史记录。query · `tote_history` · [API 文档](https://developer.shiphero.com/schema/queries/tote-history.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/tote-history.html#query) · [静态语句](../shiphero_service/queries/tote_history.graphql)

按周转箱名称或公开编号及日期范围查询历史。返回 tote_name、tote_id、action、created_at；保留 data.pageInfo、data.edges[].node 和 cursor。日期使用 ISODateTime，开始时间不能晚于结束时间。当前 RPC 返回上游默认大小的一页，不自动翻页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `tote_name` | `String` | 可省略，可为 null |
| `tote_id` | `String` | 可省略，可为 null |
| `date_from` | `ISODateTime` | 可省略，可为 null |
| `date_to` | `ISODateTime` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.tote_history.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListToteHistory(ParseDict({'tote_id': 'TOTE', 'date_from': '2026-12-01T00:00:00Z', 'date_to': '2026-12-16T00:00:00Z', 'analyze': False}, pb.ListToteHistoryRequest()))
if response.code == 0:
    result = response.data.tote_history
```

### ListTotes

查询周转箱列表。query · `totes` · [API 文档](https://developer.shiphero.com/schema/queries/totes.html) · [EXAMPLES](https://developer.shiphero.com/schema/queries/totes.html#query) · [静态语句](../shiphero_service/queries/totes.graphql)

按搜索词、包含/排除状态数组和仓库数组查询周转箱。保留数组的省略、显式 null 和空数组差别，不补写默认状态。主列表保持 pageInfo、edges[].node、cursor；周转箱 orders/picks 保持普通数组，并按官方页保留完整展开字段。循环关系使用固定边界片段，不递归无限展开；关联 Connection 各自返回默认大小的一页。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `search` | `String` | 可省略，可为 null |
| `status` | `[String]` | 可省略，可为 null |
| `status_not_in` | `[String]` | 可省略，可为 null |
| `warehouse_ids` | `[String]` | 可省略，可为 null |
| `analyze` | `Boolean` | 可省略，可为 null |

响应入口：`data.totes.data`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ListTotes(ParseDict({'search': 'TOTE', 'warehouse_ids': ['W'], 'analyze': False}, pb.ListTotesRequest()))
if response.code == 0:
    result = response.data.totes
```

### ClearTote

清空周转箱（与 tote_clear 功能相同）。mutation · `clear_tote` · [API 文档](https://developer.shiphero.com/schema/mutations/clear-tote.html) · [EXAMPLES](https://developer.shiphero.com/examples/#clear-tote) · [静态语句](../shiphero_service/queries/clear_tote.graphql)

tote_id 必填，return_inventory 省略时由上游采用 true，显式 false 必须保留。该接口和 tote_clear 为 Excel 中两个独立 Mutation 根，分别维护静态文件与 RPC。返回 ok，并保留 false 的字段存在性；库存回算由上游执行。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `ClearToteInput!` | 必填 |
| `data.tote_id` | `String!` | 必填 |
| `data.return_inventory` | `Boolean` | 可省略，可为 null；上游默认 true |

响应入口：`data.clear_tote.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ClearTote(ParseDict({'data': {'tote_id': 'TOTE', 'return_inventory': False}}, pb.ClearToteRequest()))
if response.code == 0:
    result = response.data.clear_tote
```

### ClearToteContents

清空周转箱。mutation · `tote_clear` · [API 文档](https://developer.shiphero.com/schema/mutations/tote-clear.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/tote-clear.html#mutation) · [静态语句](../shiphero_service/queries/tote_clear.graphql)

tote_id 必填。此接口为官方 tote_clear Mutation，RPC 名为 ClearToteContents，与 clear_tote/ClearTote 分别维护；共享同构 ClearToteInput。return_inventory 默认 true，但服务仅发送明确提供的字段，false 不得丢失；库存回算由上游执行，返回 ok。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `ClearToteInput!` | 必填 |
| `data.tote_id` | `String!` | 必填 |
| `data.return_inventory` | `Boolean` | 可省略，可为 null；上游默认 true |

响应入口：`data.tote_clear.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.ClearToteContents(ParseDict({'data': {'tote_id': 'TOTE', 'return_inventory': False}}, pb.ClearToteContentsRequest()))
if response.code == 0:
    result = response.data.tote_clear
```

### CreateTote

创建周转箱。mutation · `tote_create` · [API 文档](https://developer.shiphero.com/schema/mutations/tote-create.html) · [EXAMPLES](https://developer.shiphero.com/examples/#tote-create) · [静态语句](../shiphero_service/queries/tote_create.graphql)

warehouse_id 必填，customer_account_id 为可选客户上下文。print_barcodes 与 is_shipping_box 省略时由上游默认 false，显式 false 保留。返回完整 tote 及 url；当请求打印条码时 url 对应上游生成的 PDF，不自行下载。orders、picks 保持普通数组，关联连接的分页和循环边界按静态语句保留。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `CreateToteInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.warehouse_id` | `String!` | 必填 |
| `data.print_barcodes` | `Boolean` | 可省略，可为 null；上游默认 false |
| `data.is_shipping_box` | `Boolean` | 可省略，可为 null；上游默认 false |

响应入口：`data.tote_create.tote`、`data.tote_create.url`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.CreateTote(ParseDict({'data': {'warehouse_id': 'W', 'print_barcodes': False, 'is_shipping_box': False}}, pb.CreateToteRequest()))
if response.code == 0:
    result = response.data.tote_create
```

### DeleteTote

删除周转箱。mutation · `tote_delete` · [API 文档](https://developer.shiphero.com/schema/mutations/tote-delete.html) · [EXAMPLES](https://developer.shiphero.com/schema/mutations/tote-delete.html#mutation) · [静态语句](../shiphero_service/queries/tote_delete.graphql)

tote_id 必填，可选 customer_account_id 用于客户上下文。由上游校验周转箱删除条件，返回 ok；不自行清空库存或创建额外数据迁移操作。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `DeleteToteInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.tote_id` | `String!` | 必填 |

响应入口：`data.tote_delete.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.DeleteTote(ParseDict({'data': {'tote_id': 'TOTE'}}, pb.DeleteToteRequest()))
if response.code == 0:
    result = response.data.tote_delete
```

### TransferToteToLocation

将周转箱库存转移至库位。mutation · `tote_transfer_to_location` · [API 文档](https://developer.shiphero.com/schema/mutations/tote-transfer-to-location.html) · [EXAMPLES](https://developer.shiphero.com/examples/#tote-transfer-to-location) · [静态语句](../shiphero_service/queries/tote_transfer_to_location.graphql)

tote_id、location_id 必填，使用公开编号。转移周转箱内容到指定库位，数量、状态和权限由上游验证。返回 ok，不虚构库位或库存对象；失败不自动重试。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `TransferToteToLocationInput!` | 必填 |
| `data.tote_id` | `String!` | 必填 |
| `data.location_id` | `String!` | 必填 |

响应入口：`data.tote_transfer_to_location.ok`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.TransferToteToLocation(ParseDict({'data': {'tote_id': 'TOTE', 'location_id': 'LOCATION'}}, pb.TransferToteToLocationRequest()))
if response.code == 0:
    result = response.data.tote_transfer_to_location
```

### UpdateTote

更新周转箱。mutation · `tote_update` · [API 文档](https://developer.shiphero.com/schema/mutations/tote-update.html) · [EXAMPLES](https://developer.shiphero.com/examples/#tote-update) · [静态语句](../shiphero_service/queries/tote_update.graphql)

tote_id、name 必填；is_shipping_box 省略保留当前值，显式 false 原样发送。customer_account_id 可提供客户上下文。返回完整 tote 及官方展开的仓库、订单、拣货与多层关联；orders、picks 不平铺，循环对象通过文件内固定边界结束。

| 字段路径 | 官方类型 | 要求 |
|---|---|---|
| `data` | `UpdateToteInput!` | 必填 |
| `data.customer_account_id` | `String` | 可省略，可为 null |
| `data.tote_id` | `String!` | 必填 |
| `data.name` | `String!` | 必填 |
| `data.is_shipping_box` | `Boolean` | 可省略，可为 null |

响应入口：`data.tote_update.tote`。嵌套字段按本节静态语句和 Proto 强类型结构读取；未展开的循环关联保留本节明确选择的有限字段。

```python
from google.protobuf.json_format import ParseDict

response = await stub.UpdateTote(ParseDict({'data': {'tote_id': 'TOTE', 'name': 'TOTE-001', 'is_shipping_box': False}}, pb.UpdateToteRequest()))
if response.code == 0:
    result = response.data.tote_update
```
