# ShipHero 全部接口字段与结构检查报告

日期：2026-12-16。按 [Excel](ShipHero_API.xlsx) 行号完成剩余 **55/55** 个接口，全部 **213/213** 已封装并标绿（78 个查询、135 个写入），未封装数量为 **0**。

后续开发规范复查见 [代码检查报告](CODE_REVIEW_20261216.md)：补齐导出日期及盘点筛选校验，复用同构序列化字段，清理导入和字段注释；全部 213 个接口重新通过静态契约与调用链检查，未运行测试。

本轮按用户要求**不运行测试**。已完成逐接口官方字段、参数、对象/数组层级、标量类型、输入约束、片段及异步分层的静态核查，并通过 GraphQL、Django 和 Proto 一致性检查。未调用生产账户。历史 198 项测试仅针对前一轮的 158 个接口，不作为本轮 213 个接口的测试结果。

## 结果

| 检查项 | 结果 |
|---|---|
| 原剩余 API 实现 | 55/55，按 Excel 顺序逐个完成 |
| Excel、RPC、静态文件、统一手册 | 213/213 对应一致 |
| 根参数、嵌套参数位置和类型 | 213/213 静态核查通过 |
| 所选返回字段、对象层级、列表基数和标量 | 213/213 静态核查通过 |
| 输入对象字段、必填项及枚举 | 按实际使用逐层静态核查通过 |
| 官方展开和同名 EXAMPLES 路径 | 均保留；折叠循环关系以文件内有限片段结束 |
| Python 语法、Django 检查 | 通过 |
| 独立 GraphQL 文档 | 213 份通过语法、变量和片段检查 |
| Proto 与 pb2、gRPC stub、pyi | 已生成；generateproto --check 通过 |
| 测试执行 | 按用户要求未运行 |
| 生产账户联调 | 未执行 |

## 本轮处理要点

- Query 的 node 与 Mutation 的 node 分为 GetNode/query_node.graphql、GetMutationNode/mutation_node.graphql；保持官方操作类型和直接 id 参数，不增加不存在的上游包装。Relay 节点为 null 时按未找到处理。
- clear_tote 与 tote_clear 分别封装 ClearTote、ClearToteContents，保留原有根字段及同构输入。
- 人员查询使用 cursor 和 page_info；绩效 Float 使用 double，时长按秒读取；接口的实验性说明已写入手册。
- uuid 的 legacy_id 依当前 Schema 为 BigInt!，使用 int64，未照搬旧说明的 Int!。
- LPN 创建数量、条码长度/字符/唯一性/数量，移动数量与目标条件，批量库位的命名来源互斥、分段形式及 1300 个上限均维护明确输入校验。
- LocationNameSegmentInput.from 保留官方字段名，采用既有 locals()["from"] 写法；不改名为 from_。
- 账单 Decimal/Money 保持字符串，状态按明确说明校验，导出类型为非空枚举数组；不虚构仅返回元数据的操作结果。
- 运输容器定位条件、数量上限、标签地址数组/合并地址，以及托盘 floor_loaded=true 时允许 quantity=0 的边界保留。
- 新增方法保留省略、null、空数组、空字符串、0、false；查询在保留变量的同时校验分页结构。所有关联对象按当前官方页已展开字段维护，循环边界避免无限展开。

## 官方样例差异

当前 Schema 与部分说明/展示示例存在差异，统一手册分别记录：data_exports 的枚举数组伪示例；DimensionsInput 的 String 字段与数字示例；location_bulk_create 同时填写互斥参数并夹带说明文本；order_fulfill、shipping_plan_create 的双层数组/不存在的输入字段；bill_update 示例 pending 与明确支持状态冲突；绩效日期及 uuid 的旧类型说明。实现采用当前 Schema，明确的额外输入约束采用官方类型说明。

packs_per_day/picks_per_day 的通用 Schema 描述和使用说明对 date_to 是否包含终点不一致。服务原样转发，不自动改时间；本轮没有通过生产请求验证该业务边界。

## 依据和边界

[逐项静态记录](audit/results_20261216.json)、[55 项进度](audit/remaining_55_progress_20261216.json)、[官方类型及选择集快照](audit/schema_contract_20261215.json)、[本轮来源原文](audit/remaining_55_sources/)保存核查依据。快照文件沿用既有路径，updated 标记为 2026-12-16。部分类型使用官方连接器内置 schema_describe 补充，不能等同于服务端完整 SDL 或实时 introspection。

本轮结论为代码、字段、结构和生成协议的静态检查通过。未执行单元/集成测试，未验证生产权限、实际业务写入、复杂度上限或所有数据页。普通 null 映射为 Protobuf 缺省；repeated 不能表达 null 元素，也不能区分缺省和空数组；动态 JSON 数字受 google.protobuf.Value 双精度限制。客户端应同步更新本次生成的协议文件。

静态复验命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 manage.py check
.\.venv\Scripts\python.exe -X utf8 manage.py checkgraphql
.\.venv\Scripts\python.exe -X utf8 manage.py generateproto --check
```
