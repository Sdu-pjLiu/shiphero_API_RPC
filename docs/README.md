<!-- 中文说明：项目功能、调用链和本地开发指南。 -->
# ShipHero RPC 服务

本项目向内部调用方提供 gRPC 接口，由服务端统一访问 ShipHero GraphQL。另见 [全部 213 个 RPC 的接口手册](API.md) 和 [接口进度表](ShipHero_API.xlsx)。

订单模块已实现 [GetOrder 单笔订单查询](API.md#getorder) 和 [ListOrders 订单列表查询](API.md#listorders)，支持按订单 ID 查询订单信息、收货地址和商品明细，也可只估算查询复杂度。

本服务提供 78 个查询和 135 个写入接口，不缓存业务数据。请先阅读[写入约定](API.md#写入约定)。写入会改变 ShipHero 业务数据，超时后须先确认业务状态。

[全部绿色接口验收记录](IMPLEMENTATION.md) 按 Excel 行号列出全部 213 个接口、静态 GraphQL 文件和 RPC 调用示例；[官方字段核查报告](FIELD_AUDIT.md) 记录本轮逐项核查结果及修正。

[开发规范复查](CODE_REVIEW_20261216.md) 记录此前对全部 213 个接口的代码检查、校验修正、同构字段复用和验证范围；其中未运行测试的说明只对应当时状态。

[响应解析与失败转发](ERROR_HANDLING_DESIGN.md) 已接入全部 213 个 RPC。根节点仅有 code/msg/data/count，失败时在 data.meta 返回完整上游响应，异常处置由调用方负责；当前配置与验证见[四字段应答与时限](RESPONSE_STANDARDIZATION.md)，此前[实现记录](FORWARDING_20261216.md) 为历史审计。

## 早期实现与检查

2026-12-16 早期按 Excel 顺序完成全部剩余 55 个接口，当前 213/213 已实现并标绿。当时按要求未运行测试；逐接口字段/结构静态核查、213 份 GraphQL、Django 及 Proto 一致性检查通过。历史 198 项测试结果仅对应此前 158 个接口，不能视为当前 213 个接口的测试结果。详见[早期检查记录](audit/results_20261216.json)。当前四字段应答与异步时限的验证结果见[最新记录](RESPONSE_STANDARDIZATION.md)。

## 调用链

```mermaid
sequenceDiagram
    participant C as gRPC 调用方
    participant S as ShipHeroRpcService
    participant P as OrderProcess
    participant H as ShipHeroClient
    participant G as ShipHero GraphQL
    C->>S: GetOrder 或 ListOrders
    S->>S: 校验请求字段
    alt 参数无效
        S-->>C: code=400 和 data.meta 参数错误
    else 参数有效
        S->>P: await get_order 或 list_orders
        P->>H: 查询模板和变量
        H->>G: HTTPS POST 携带 Bearer 凭证
        G-->>H: JSON 响应
        H-->>P: 成功或失败信封，保留完整上游响应
        P-->>S: 保留业务数据、请求编号与 data.meta
        S-->>C: 序列化为 GetOrderResponse
    end
```

## 代码位置

| 文件或目录 | 职责 |
| --- | --- |
| [项目配置](../shiphero_rpc_python/settings.py) | 启用异步 gRPC，指定服务注册入口，读取环境变量 |
| [服务注册](../shiphero_rpc_python/handlers.py) | 使用 AppHandlerRegistry 注册 ShipHeroRpcService |
| [服务实现](../shiphero_service/services/service_shiphero.py) | 声明 RPC，调用序列化器，直接 await 异步 Process 和 HTTP 请求，支持取消 |
| [订单序列化器](../shiphero_service/serializers/serializer_order.py) | 按 GetOrder 和 ListOrders 分区定义请求与响应，两个接口共用嵌套订单消息 |
| [订单处理](../shiphero_service/processes/process_order.py) | 加载查询，拼装变量，保留分页、边和节点层级，映射业务错误 |
| [单笔模板](../shiphero_service/queries/order.graphql) 和 [列表模板](../shiphero_service/queries/orders.graphql) | 每个文件独立声明查询变量、分页参数和完整明细字段 |
| [公共客户端](../proj_utils/shiphero_client.py) | 添加认证头、单次转发并保留完整成功/失败响应 |
| [公共应答](../shiphero_service/serializers/serializer_gateway.py) | 所有接口共享失败参数和 bytes 原始响应 |
| [协议目录](../shiphero_service/grpc/) | 存放 Proto、Python 消息类、客户端桩和类型声明 |
| [接口测试](../shiphero_service/tests.py) | 启动本地 gRPC 服务，模拟上游 HTTP 响应 |

## 本地运行

在含 `manage.py` 的项目根目录使用 PowerShell。项目已在 Python 3.11.9、Django 5.2.20 和 django-socio-grpc 0.25.0 下测试。已有可用虚拟环境时可跳过前两条命令。

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test shiphero_service
```

需要 pytest、覆盖率、格式及类型检查时，安装开发依赖；这些工具不属于服务运行依赖。pytest.ini 同时包含历史 tests.py 和 test_*.py，避免遗漏集成用例。

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest
```

本地测试无需真实凭证。访问真实订单时，在启动服务的终端设置环境变量，只填令牌本身。当前服务使用单一凭证，启动时读取，更新后需重启。

```powershell
$env:SHIPHERO_ACCESS_TOKEN = "替换为有效令牌"
.\.venv\Scripts\python.exe manage.py grpcrunaioserver 127.0.0.1:23678 --dev
```

另开终端，按 [API 文档](API.md) 调用。示例使用本机明文 gRPC，仅用于本地开发。不要将真实凭证、收货地址或电话提交到仓库。

## 调用日志

默认向控制台输出四阶段 JSON 日志，PyCharm 的运行或调试窗口可直接查看：

| event | 含义 |
| --- | --- |
| `rpc.request` | 收到的 RPC 方法和请求字段 |
| `shiphero.request` | 发往 ShipHero 的地址、GraphQL 文档和 variables，不记录认证头 |
| `shiphero.response` | 收到的 HTTP 状态、脱敏响应头及解码后的 JSON 响应体 |
| `rpc.response` | 返回给客户端的 RPC 消息或取消状态 |

同一次 RPC 的日志共享 `trace_id`，并包含 `operation`；响应日志包含 `duration_ms`。
请求校验失败时没有 HTTP 阶段；取消或网络失败时记录已接收的响应及结果状态，不重试。
日志内容是脱敏副本，不是原始实体的存档：Token、密码、Cookie、email、phone 等字段隐藏；非 JSON 或无法解码的实体省略。
其他业务内容仍可能包含敏感信息，请限制控制台日志的访问和保留范围。
应用不限制日志长度。设置 `SHIPHERO_LOG_ENABLED=false` 可关闭日志。
完整上游原始实体仍通过 `data.meta.raw_response.body` 返回。当前不额外写入日志文件。
配置修改后需重启服务。

## 修改字段与生成协议

单查和列查的请求、响应分别在顶层序列化器的 `Meta.proto_class` 绑定对应消息。响应直接读取嵌套字段，无需解析 JSON。

先检查查询模板是否选取目标字段，再更新业务映射和序列化器。如果 RPC 消息发生变化，运行以下命令并核对已有字段编号是否保持不变。

```powershell
.\.venv\Scripts\python.exe -X utf8 manage.py generateproto
.\.venv\Scripts\python.exe -m grpc_tools.protoc -I. --pyi_out=. shiphero_service/grpc/shiphero_service.proto
.\.venv\Scripts\python.exe manage.py test shiphero_service
```

生成命令可能覆盖生成文件的头部注释。部署时须包含整个 `shiphero_service/queries/` 目录，业务模块在导入时会读取各接口文件。

## GraphQL 查询与验证

每个接口在 `shiphero_service/queries/` 保存一份完整的 ShipHero 查询。模块导入时用 `load_query()` 读取，发送时将原文和 `variables` 分开传递。禁止动态拼接或生成查询。修改文件后重启工作进程。

HTTPX AsyncClient 在每个进程和事件循环首次发送请求时创建共享连接池，最多 100 个连接，保留最多 20 个空闲连接。认证头按请求传入。连接和等待连接池各限 5 秒，读写各限 15 秒；RPC 总预算默认 60 秒，采用更短的客户端剩余 deadline，预留 0.25 秒用于应答。全部值以秒配置，详见[四字段应答与时限](RESPONSE_STANDARDIZATION.md)。服务退出时关闭连接池。

完整原始响应和强类型投影同时传输；gRPC 收发上限默认为 64 MiB，可通过 SHIPHERO_GRPC_MAX_MESSAGE_BYTES 调整，客户端需同步配置接收上限。服务不会截断原始 body 来规避限制，也不自动重试。

在项目目录执行以下命令。最后一条需将路径替换为官方 Schema 文件，也支持内省 JSON。

```powershell
python -m pip install -r requirements.txt
python manage.py test shiphero_service
python manage.py checkgraphql
python manage.py checkgraphql --schema D:\schemas\shiphero.sdl
```

不传 Schema 时，逐文件检查语法、变量与片段的定义和引用、片段循环及重复参数。校验不会请求 ShipHero 或改写文件。传入官方 SDL 或内省 JSON 后，才会对照上游类型校验字段、参数和选择集。

运行 `python manage.py test shiphero_service.test_contracts` 可核对每个 RPC 与静态文件的对应关系、变量名、列表参数以及响应根节点和嵌套字段。该检查只验证项目内部的一致性。新增接口及上游字段调整时仍须对照 [官方 Schema](https://developer.shiphero.com/schema/) 和 EXAMPLES。

运行 `python manage.py test shiphero_service.test_official_contracts` 可按 Excel 绿色行顺序对照 `docs/audit/schema_contract_20261215.json` 中保存的官方定义，检查根参数、嵌套参数位置和类型、片段类型、字段基数、输入必填项及枚举、官方展开选择集、EXAMPLES 字段、完整响应序列化和手册请求示例。快照覆盖全部 213 个 RPC，来源包括官方网页和 ShipHero 官方连接器，不等于服务端完整 SDL；修改接口后需要重新阅读官方文档并同步核查依据。
