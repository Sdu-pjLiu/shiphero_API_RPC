# 当前代码开发规范复查

> 历史审计记录。当前应答根节点与异步时限规范已更新，见[四字段应答与时限](RESPONSE_STANDARDIZATION.md)。本页旧协议编号、同步调用及未运行测试说明仅对应当时状态。

本报告记录公共失败转发能力接入前的复查时点。后续追加的 meta 及完整原始响应见[失败转发实现记录](FORWARDING_20261216.md)，原业务字段继续使用本报告的官方契约依据。

日期：2026-12-16。依据 [AGENTS.md](../AGENTS.md)，检查当前全部 **213 个 RPC**（78 个查询、135 个写入），并修正发现的问题。本轮按用户要求不运行测试、不调用真实账户。

## 已修正的问题

| 问题 | 修正 |
|---|---|
| LakeHero 和周期性导出的 date 只有字符串字段，缺少日期校验 | 两个请求增加 YYYY-MM-DD 格式与日历有效性检查；保留原始字符串、缺省和 null 的语义 |
| 循环盘点列表缺少状态值与时间范围顺序校验 | status 仅接受 uncounted、in_progress、closed；同时提供 date_from/date_to 时拒绝反向范围 |
| 同构响应片段重复声明字段 | 164 个响应类通过继承复用已有序列化器，减少 965 处重复字段声明；保留各接口原有展开边界及 Proto 消息名称 |
| 无效导入、重复导入块 | 删除 27 个未使用导入并合并重复导入块 |
| 部分注释缺乏含义或上下文错误 | 修正 LPN 编号、SKU 列表、任务类型、地址、账单费用、导出与人员绩效等注释，替换“某模块字段：英文名称”占位说明 |

本次只调整请求校验、源代码复用及注释，没有新增或删除 API、GraphQL 字段或协议字段。[统一接口文档](API.md) 已更新三个接口的请求约束。

## 检查范围与结果

| 检查项 | 结果 |
|---|---|
| Excel、RPC、GraphQL 文件及统一文档索引 | 213/213 一致，Excel 仍全部标绿 |
| 请求、响应的 Meta.proto_class 绑定 | 与各 RPC 的协议消息对应 |
| Service 实际调用的 Process 与静态语句 | 213/213 逐条对应，独立文件通过 load_query 加载 |
| 请求校验与数据来源 | 先 is_valid(raise_exception=True)，使用 validated_data；无未校验请求直接透传路径 |
| 同步 HTTP 调用与响应转换 | 213/213 使用 sync_to_async，等待 ResponseSerializer(instance=result).amessage |
| 根参数、嵌套参数、返回字段、层级和列表基数 | 213/213 对照保存的官方契约静态检查通过 |
| 输入对象、必填项、枚举与查询片段 | 静态检查通过；部分旧查询的必填校验位于 Service，已一并核对 |
| 字段声明、中文注释与 Meta | 字段默认 required=False、allow_null=True；无空 Meta 或 fields="__all__" |
| 独立 GraphQL 文档 | 213 份通过语法、变量及片段检查 |
| 公共客户端与连接池 | 复用 ShipHeroClient、进程级 HTTPX；已阅读网络、HTTP、GraphQL、JSON 和结构错误处理 |
| Django 系统检查 | 通过 |
| Proto 生成一致性 | generateproto --check 通过，生成结果与现有协议文件完全一致 |
| 既有协议基线 | 1,056 个消息、5,970 个既有字段的编号和类型保持一致；当前自有协议无 float32 字段 |
| Python 语法与改动空白检查 | 通过 |

检查覆盖 24 个序列化模块中的 1,957 个类定义；整理前有 11,899 处字段声明，复用后为 10,934 处。继承的字段仍保留在序列化器和协议中，并未裁剪返回字段。

分层检查还核对了省略值、显式 null、空字符串、空列表、0、false 的实现方式，确认写入请求通过公共输入封装保留这些区别。此项是代码检查，没有执行边界用例。

## 官方依据与验证边界

本轮针对实际调整请求规则的三个接口重新阅读了官方 Schema 页面及其请求、变量、响应示例：

- [lakehero_data_export](https://developer.shiphero.com/schema/queries/lakehero-data-export.html)：date 说明为 YYYY-MM-DD；EXAMPLES 无独立章节，采用同页示例。
- [recurring_data_export](https://developer.shiphero.com/schema/queries/recurring-data-export.html)：date 说明为 YYYY-MM-DD；EXAMPLES 无独立章节，采用同页示例。
- [cycle_counts](https://developer.shiphero.com/schema/queries/cycle-counts.html) 和 [EXAMPLES](https://developer.shiphero.com/examples/#cycle-counts)：核对状态、日期类型、枚举及 Connection 路径。

其余接口的字段与结构复查使用 [官方定义快照](audit/schema_contract_20261215.json)（已更新至 2026-12-16）及前轮保存的官方展开选择集和示例依据。本轮没有重新打开其余 210 个接口的全部网页。序列化器复用按已有字段声明与协议描述符完全相同的投影进行，不更改选择集。

未获取服务端完整 SDL；GraphQL 命令检查语法和变量，字段类型检查由保存的官方契约补充。未运行单元测试、模拟 RPC、真实账户查询或写入，因此以上结果不代表功能联调或全部运行边界已验证。

## 检查记录

- [逐 RPC 调用链、静态契约与源码摘要](audit/code_review_20261216.json)
- [Excel、文档与协议基线完整性](audit/integrity_20261216.json)
- [全部接口字段检查报告](FIELD_AUDIT.md)

执行的项目检查命令：

```powershell
.\.venv\Scripts\python.exe -X utf8 manage.py check
.\.venv\Scripts\python.exe -X utf8 manage.py checkgraphql
.\.venv\Scripts\python.exe -X utf8 manage.py generateproto --check
```

另用临时静态脚本逐条读取契约、解析 GraphQL/AST/协议描述符、导入服务定义并检查调用目标，没有执行 RPC 或测试框架。检查中合并导入导致的一处任务引用类缺失已恢复，最终重新通过全部静态契约和协议检查。
