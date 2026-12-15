# 四字段应答与时限

日期：2026-12-16。适用于全部 213 个 RPC。只统一转发契约，不改变已有 GraphQL 业务选择集或增加上游请求。

## 应答契约

| 根字段 | Proto | 含义 |
|---|---|---|
| code | optional int32，编号 1 | 中转结果摘要；成功 0，部分成功 206，失败非零 |
| msg | optional string，编号 2 | 成功说明或主要失败原因；不能依赖解析 msg 获取请求编号 |
| data | 各接口专属消息，编号 4 | 原 ShipHero 查询节点、request_id 和 meta |
| count | optional int64，编号 6 | 主列表总数，未知或不适用时缺省 |

根编号 3、5 已 reserved，不能复用；根字段名称严格限定为上述四个。data 中的业务节点仍使用原编号；新增 data.request_id、data.meta。客户端必须更新生成代码，不能继续从根读取旧字段。

成功时仍从 data.order.data 或 data.orders.data.edges[].node 读取订单。ShipHero 的 request_id、complexity、edges、cursor、pageInfo 与多层明细保持原层级。data.request_id 提供便于统一读取的上游主编号，没有上游编号时缺省；本地 trace_id 在 data.meta.trace_id，不冒充上游编号。

失败时 data 仍可以存在，其中的 meta 保存 errors、warnings、额度信息、写入状态和已接收的原始 HTTP 实体 bytes。部分成功同时保留业务数据和所有错误。消息只表达当前查询实际选择的字段；无法强类型表示或出现未映射字段时返回失败及原始响应，不静默丢弃字段。

count 当前只来自 carrier_boxes、custom_boxes、inbound_shipments、orders、shipments、shipping_containers 的 data.total_count，并保留内部 total_count。0 是有效总数，使用 HasField("count") 判断是否提供；单查、写入、analyze、无总数或错误时未知均不填。当前页长度及同步任务统计不属于此字段。

## 调用方收到的结果

| 情况 | gRPC 状态 | 响应体 |
|---|---|---|
| 上游成功 | OK | code=0，保留数据和警告 |
| GraphQL 多条错误且仍有可用数据 | OK | code=206，数据及全部 errors 同时保留 |
| ShipHero HTTP/GraphQL 失败 | OK | code 非零，保留原始错误码和已收到的 HTTP 响应 |
| 请求参数错误 | OK | code=400，data.meta.errors 中含字段错误，attempt_count=0 |
| 连接、读写超时 | OK，通道仍可交付时 | code=504；连接池等待超时为 503 |
| 网络失败或无效上游 JSON | OK，通道仍可交付时 | code=502，保留已有原始响应 |
| RPC 有效转发预算到期 | OK，通道仍可交付时 | code=504，取消 HTTP 读取，保留已接收实体 |
| 未知本地错误或强类型编码失败 | OK，通道仍可交付时 | code=500，不暴露异常堆栈，原始响应仍保留 |
| 客户端 deadline 已到、取消、断连、RPC 解码失败或消息超限 | 相应 gRPC 状态 | 不保证业务响应体可交付 |

code 是项目摘要码，data.meta.errors[].upstream_code 才是原始 ShipHero 数字码。HTTP 200 不等于业务成功。业务对象内的 success/status/error 字段按官方类型返回，公共层不凭字段名推断操作成功。写入 ACKNOWLEDGED 只表示上游确认，不能保证异步任务完成。

## 时限配置

| 环境变量 | 默认秒数 | 作用 |
|---|---:|---|
| SHIPHERO_RPC_TIMEOUT_SECONDS | 60 | RPC 服务方法的总时限 |
| SHIPHERO_HTTP_CONNECT_TIMEOUT_SECONDS | 5 | 建立上游连接 |
| SHIPHERO_HTTP_POOL_TIMEOUT_SECONDS | 5 | 等待本地连接池 |
| SHIPHERO_HTTP_READ_TIMEOUT_SECONDS | 15 | 等待下一批响应字节 |
| SHIPHERO_HTTP_WRITE_TIMEOUT_SECONDS | 15 | 等待发送请求数据 |
| SHIPHERO_RESPONSE_RESERVE_SECONDS | 0.25 | 从较短总时限预留的应答时间 |

所有值必须为有限正数，预留时间必须小于服务端总时限，启动时校验。有效转发预算为 min(服务端总时限, 客户端剩余 deadline) - 应答预留时间；客户端未设 deadline 时使用服务端时限。剩余预算不足则不发送上游请求。每个 HTTP 阶段超时均受剩余总预算约束。

HTTP 的 read timeout 是等待字节的时限，不能单独限制持续缓慢返回数据的总耗时；RPC 总预算另行限制整个等待。取消使用完整异步链 Service → Process → ShipHeroClient → HTTPX AsyncClient，关闭本地上游流，不留下继续等待的同步 HTTP 工作线程。连接池按进程和事件循环复用，服务退出时释放。

取消与超时无法撤销 ShipHero 已接收的请求。写入是否执行不确定时 mutation_outcome=UNKNOWN；只有已证明未发送时才为 NOT_SENT。中转层不自动重试、补偿、刷新令牌或核对写入状态。Python 事件循环取消是协作式的，CPU 解析/编码与网络回传不构成硬实时保证。

## 调用示例

```python
response = await stub.ListOrders(pb.ListOrdersRequest(), timeout=20)
if response.code == 0:
    orders = response.data.orders.data
    total = response.count if response.HasField("count") else None
elif response.code == 206:
    # 由调用方决定如何使用部分数据，并检查全部错误。
    errors = response.data.meta.errors
else:
    request_id = response.data.request_id
    errors = response.data.meta.errors
    if response.data.meta.HasField("raw_response"):
        raw = response.data.meta.raw_response
        # body 为 bytes，可能仍有 Content-Encoding；body_complete 表示是否完整接收。
```

先捕获 gRPC 通道异常，再按 code 处理响应体。Protobuf 转 JSON 时 count 缺省可能不展示；不能把缺省理解为零。默认关闭 DJANGO_DEBUG，可用 DJANGO_DEBUG=true 在本地开启。

## 验证范围

验证包括全部接口的协议与业务字段一致性、生成协议检查、模拟 RPC/HTTP 错误、部分成功、总数 presence、HTTP 阶段超时、总预算和客户端取消。没有调用真实 ShipHero 账户或线上集群。

| 验证 | 本次结果 |
|---|---|
| pytest 全部用例，包含历史 tests.py | 216 项测试、9,118 个子用例通过 |
| 客户端、HTTP 传输、时限及 RPC 失败边界覆盖率 | 98.91%，其中客户端、时限及失败边界为 100% |
| Django check | 通过 |
| generateproto --check | 通过；已生成 proto、pb2、gRPC stub、pyi |
| GraphQL 文档语法、变量、片段 | 213/213 通过；未提供服务端完整 SDL |
| 已保存官方契约、关联字段及完整响应序列化 | 全部 213 个 RPC 通过 |
| 本轮开始时的工作区协议对比 | 213 个 RPC 名称及输入/输出类型不变；1,944 个消息保留，12,805 个非根字段的类型、编号和 presence 保留 |
| 静态查询文件哈希对比 | 213/213 不变 |
| 新增和调整的异步基础模块检查 | mypy --strict 通过 7 个模块；ruff 与 black 检查通过 9 个文件 |

类型检查使用 --follow-imports=skip --ignore-missing-imports，将缺少类型声明的框架作为外部边界；不表示整个既有项目完成严格类型覆盖。覆盖率仅针对本轮四个运行模块，不代表全部业务代码覆盖率。完整性记录见[机器核对结果](audit/response_standardization_20261216.json)。

```powershell
.\.venv\Scripts\python.exe -B -m pytest --cov=proj_utils.shiphero_timeouts --cov=proj_utils.shiphero_transport --cov=proj_utils.shiphero_client --cov=shiphero_service.services.forwarding --cov-report=term-missing --cov-fail-under=90 -q
```

依据：[ShipHero 错误格式](https://developer.shiphero.com/troubleshooting/error-glossary/)、[订单总数示例](https://developer.shiphero.com/examples/#orders)、[HTTPX 超时](https://www.python-httpx.org/advanced/timeouts/)、[HTTPX 异步客户端](https://www.python-httpx.org/async/)、[gRPC deadline](https://grpc.io/docs/guides/deadlines/)。
