# ShipHero 响应解析与失败转发

日期：2026-12-16。状态：**已接入全部 213 个 RPC**。正式契约以 [生成协议](../shiphero_service/grpc/shiphero_service.proto) 为准，顶层仅有 `code/msg/data/count`。code=1、msg=2、data=4 保留，新增 count=6；根编号 3、5 保留不用，request_id、meta 仅在 data 内声明。业务读取路径保持不变。

按本轮要求，中转服务负责请求校验、HTTP 转发、响应解析和失败信息封装。**失败时也回复；业务异常处置、重试、补偿、权限修复和写入状态核对由调用方完成。** 服务不自动重试、刷新凭证、追加额度查询、改写选择集或裁剪失败响应。

## 1. 当前应答结构

| 字段 | Proto 类型 | 编号 | 说明 |
|---|---|---:|---|
| code | optional int32 | 1 | 结果摘要；原始上游码独立保留 |
| msg | optional string | 2 | 上游说明或必要的本地失败说明 |
| data | 各接口专属消息 | 4 | 可表示的业务数据，保持原有路径 |
| count | optional int64 | 6 | 主集合总数；未知或不适用时缺省 |

业务数据继续使用强类型对象。例如 GetOrder 为 `data.order.data`，ListOrders 为 `data.orders.data.edges[].node`。统一请求编号放在 data.request_id，完整转发信息放在 data.meta；原始 HTTP 实体放在 data.meta 中，不将业务 data 改成 JSON 字符串。

## 2. data.meta 参数

| 字段 | 含义 |
|---|---|
| trace_id | 每次 RPC 独立生成的本地追踪 ID |
| upstream_http_status | 已接收到的上游 HTTP 状态；连接失败时缺省 |
| outcome | SUCCESS、PARTIAL 或 FAILURE |
| errors[] | 全部已归一化的上游错误及必要的中转失败信息 |
| warnings[] | scope 警告及结构化投影警告 |
| retry | 只返回 automatic_retry_allowed=false，表示服务自身不自动重试；不代调用方制定策略 |
| throttling | 上游复杂度、费用明细及额度信息 |
| mutation_outcome | 可观察的写入状态，见下文 |
| attempt_count | 本次发起的 HTTP 调用次数，正常为 1；未转发为 0 |
| data_state | AVAILABLE、NULL、ABSENT、ANALYZE_ONLY 或 UNREPRESENTABLE |
| null_paths[] | 上游显式 null 的位置；字段名与数组下标分别表示 |
| upstream_request_ids[] | 上游根节点及错误中的请求 ID，按首次出现顺序去重 |
| primary_error_index | 用于摘要的错误下标；0 有有效含义 |
| failure_phase | ADMISSION、CONNECT、WRITE、READ、PARSE 或 ENCODE 等阶段 |
| additional_extensions | 上游完整 extensions 的安全结构化投影 |
| diagnostics_truncated | 结构化投影有不可表示的值；完整原值仍在 raw_response.body |
| errors_total | 归一化错误数量，包括必要的 HTTP/中转诊断 |
| raw_response | 已接收到的完整上游 HTTP 响应 |

所有新增标量保持 optional presence，0、false、空字符串与缺省分别处理。data.request_id 在上游提供编号时返回主编号；成功的 request_id/complexity 同时保留在原有查询根节点；本地 trace_id 不冒充 ShipHero request_id。

## 3. errors[] 与 warnings[]

每条 errors 包含：`source`、`kind`、`upstream_code`、`symbolic_code`、`message`、`operation`、`field`、`request_id`、`details[]`、`path[]`、`locations[]`、`credits`、`additional_extensions`、`details_total`、`validation_errors`。

- source 为 UPSTREAM_GRAPHQL、UPSTREAM_HTTP、TRANSPORT 或 PROXY。
- upstream_code 是原始数字码；不强制转换为 gRPC 状态码。extensions 中的字符串码保留在 symbolic_code。
- details 保留合法的数字 code/message 投影，details_total 是原数组长度；未展开或不符合预期格式的原值仍完整存在于原始响应。
- path 只使用上游实际提供的路径，不根据 field 名猜测。每段输出 field 或 index 之一，index=0 保持 presence。正式生成协议为两个 optional 字段，服务保证每段只填其中一个。
- locations 为行列位置；credits 保留 required_credits、remaining_credits 和带单位的 time_remaining。
- 本地参数失败的 validation_errors 保留 DRF 字段层级、说明及错误码。
- 上游每条错误的 additional_extensions 同时保留完整原始错误对象的安全 JSON 投影；本地错误在此补充 exception_type，原始异常栈及凭证不转发。

warnings 保留 kind、code、message、field_id、parent_type、field、required_scopes[]、occurrences。字段 scope 警告与 errors 分开：无错误且存在警告时，继续返回 code=0 和业务数据。

结构化投影只使用可表示的类型，不强行把未知大整数转成 double。JSON Value 不能无损表示的数值或字符串使 diagnostics_truncated=true；这不会裁剪 raw_response.body。原始响应是处理未知字段、非标准错误、无效 JSON 或投影差异时的完整依据。

## 4. raw_response：失败也完整转发

| 字段 | 含义 |
|---|---|
| status_code | 实际 HTTP 状态 |
| headers[] | name/value 列表，保留重复响应头及顺序；字节按 Latin-1 映射为字符串 |
| body | **Proto bytes**，保留 Content-Encoding 的原始实体字节，不做解压或文本重编码 |
| body_decoded | 当前为 false；结构化解析使用单独的解码副本，不改变此实体 |
| body_complete | true 表示完整接收；中途读取失败时为 false，并保留已接收字节 |
| http_version | HTTP 版本 |
| reason_phrase | HTTP 状态说明 |

HTTP 401/403/429/5xx、HTML、纯文本、空 body 和未知 JSON 形态都保留原始响应，包括解压失败时仍完整保留压缩实体。HTTPX 已处理传输分块等帧信息；body 是 HTTP 实体而非 TCP 报文。Content-Length/Content-Encoding 等响应头保留上游原值，重新生成 HTTP 响应时需按实际传输方式处理相应头。

body 通过 Protobuf bytes 传输，Python 客户端直接获得 bytes。展示成 Proto JSON 时会按规范显示为 Base64。服务现在提供四阶段脱敏日志：记录请求变量、GraphQL 文档和应答的可读副本，原始实体不直接写日志。Authorization、Cookie、Token、密码、email 和 phone 等字段脱敏，非 JSON 实体省略，不截断长日志；RPC 原始实体不受影响。详情见 [日志配置](README.md#调用日志)。

连接尚未建立时没有可转发的上游响应，此时 raw_response 缺省，errors 记录网络阶段。客户端取消、连接断开、无法解码 RPC 请求或消息超过 gRPC 传输限制时，RPC 通道本身可能无法交付应答，仍按 gRPC 传输层结果处理。

## 5. 成功、部分结果与失败

- 没有上游错误：code=0。scope 警告不变成业务失败，合法空列表与 null 也不由中转推断成资源不存在。
- GraphQL 错误与可用业务结果共存：code=206，outcome=PARTIAL，保留 data 和全部错误。
- HTTP 或 GraphQL 失败：outcome=FAILURE，保留能表示的 data、全部错误与原始响应。
- analyze 模式允许业务数据缺省，data_state=ANALYZE_ONLY。
- 业务 data 内的 error、code、success、status 等字段不被公共层解释成失败，继续原样映射。
- 强类型无法表示上游值（例如 repeated 中有 null、类型不符、整数越界）时，code=500、data_state=UNREPRESENTABLE；不丢弃数组元素或填假值，完整 body 仍返回给调用方。

项目 code 仅供摘要：ShipHero 3/20→400、5→404、6/10→409、7→403、9→412、14/21→503、22/未知→502、30→429；HTTP 401/403/429/503/504 保留相应摘要码。HTTP 失败优先作为摘要，GraphQL 原始错误继续保留，必要的 HTTP 错误追加在后。2xx 的错误摘要采用第一条，不替调用方排序或决定异常处置。

仅当上游实际报未找到错误时才使用相应摘要码；**无错误的空单查不再自行改成 404**。本地参数失败回复 code=400，尚未发送时 attempt_count=0；缺少凭证或其他本地失败也返回同类型应答。可到达方法边界的这些失败使用正常 gRPC 应答体，调用方先检查 RPC 通道状态，再检查 code/meta。

## 6. 写入状态与处置边界

mutation_outcome：

- query：NOT_APPLICABLE。
- 请求校验、配置检查或已证明尚未发出业务请求：NOT_SENT。
- 完整上游响应仅报告执行前的额度拒绝：NOT_EXECUTED。
- 上游正常回复且无错误：ACKNOWLEDGED，仅表示收到上游确认，不表示异步业务已完成。
- 写入发出后超时、断连或上游报错：UNKNOWN。强类型转换失败仍保留先前收到的上游执行证据，不改成未执行。

中转服务不执行重试、退避、额度缓存、自动 GetUserQuota、状态查询、幂等补偿、认证刷新或自动修改请求。Retry-After 在完整 headers 中，额度等待说明在 credits 中。是否等待、重试、修正权限、降低请求成本或查询写入状态，由调用方决定。

## 7. 客户端读取

```python
import json
import grpc
import httpx

options = [("grpc.max_receive_message_length", 64 * 1024 * 1024)]
# 创建 channel 时传入 options；stub 仍使用重新生成后的现有接口类。
response = await stub.GetOrder(request, timeout=20)

if response.code != 0:
    for error in response.data.meta.errors:
        print(error.source, error.kind, error.message)
        if error.HasField("upstream_code"):
            print(error.upstream_code)
    if response.data.meta.HasField("raw_response"):
        raw = response.data.meta.raw_response
        upstream_body = raw.body  # bytes；不需要 Base64 解码，可能仍有 Content-Encoding
        # 由调用方按 status_code、Content-Type、body_complete 决定怎样解析和处理。
        # 完整实体可先做内容解码；这里只创建本地 Response，不发网络请求。
        if raw.body_complete:
            headers = [(item.name.encode("latin-1"), item.value.encode("latin-1")) for item in raw.headers]
            entity = upstream_body if raw.body_decoded else httpx.Response(raw.status_code, headers=headers, content=upstream_body).content
            # 由调用方决定是否对 entity 执行 json.loads，以及如何处理解码失败。

# 部分结果按调用方规则使用；成功/失败处理不在中转服务内执行。
```

服务器默认收发消息上限为 64 MiB，可通过 SHIPHERO_GRPC_MAX_MESSAGE_BYTES 调整。原始响应与强类型投影同时传输会增加消息大小，客户端必须设置相应接收上限。协议不通过截断原始 body 来凑传输限制；超限属于 RPC 传输失败。

## 8. 实现位置

| 文件 | 职责 |
|---|---|
| [shiphero_transport.py](../proj_utils/shiphero_transport.py) | 单次流式读取，保留 HTTP 状态、重复响应头、完整或部分实体 |
| [shiphero_client.py](../proj_utils/shiphero_client.py) | 调用上游并始终整理转发结果 |
| [shiphero_response.py](../proj_utils/shiphero_response.py) | errors、warnings、extensions、null 路径及必要失败元数据 |
| [shiphero_context.py](../proj_utils/shiphero_context.py) | 每次 RPC 独立保存已接收到的转发证据 |
| [forwarding.py](../shiphero_service/services/forwarding.py) | 全部方法的失败应答边界，保持响应类型一致 |
| [serializer_gateway.py](../shiphero_service/serializers/serializer_gateway.py) | 共用外壳及所有失败字段 |
| [serializer_fields.py](../shiphero_service/serializers/serializer_fields.py) | int64、double、Value、bytes 字段 |

请求先经 is_valid，再只发送 validated_data。使用 request_values 保留可选字段 presence，避免把未传字段补成 null；已经明确传入并校验通过的 null、空字符串、空数组、0、false 不在 Process 层过滤。所有静态 GraphQL 文件和业务字段保持原有定义。

## 9. 官方依据与验证

已对照 [Error Glossary](https://developer.shiphero.com/troubleshooting/error-glossary/) 和 [Getting Started](https://developer.shiphero.com/getting-started/) 中的错误、额度、扩展与示例。原有 213 个业务接口的字段仍按已保存的官方契约静态核对，本次没有重新修改业务选择集。

四字段应答已生成到 .proto、pb2、gRPC stub 和 pyi。当前规范与验证记录见 [四字段应答与时限](RESPONSE_STANDARDIZATION.md)；此前实现记录仅作为历史审计，不代表本次运行结果。未进行真实账户或线上集群联调。

## 10. count 与时限

count 只复制已选择的主集合 total_count，目前来源为 carrier_boxes、custom_boxes、inbound_shipments、orders、shipments、shipping_containers 的 data.total_count。合法 0 保持 presence。单查、写入、analyze、无总数及失败时总数未知均缺省。inventory_sync_status.total_count 属于同步任务统计，不作为列表总数；不会递归寻找明细中的 total_count。

RPC 默认总时限 60 秒，HTTP 连接/池等待各 5 秒、读写各 15 秒。取客户端剩余 deadline 与服务端总时限的较小值，再预留 0.25 秒用于应答。每阶段 HTTP 超时不超过剩余预算，总预算还能终止持续有字节但长期不结束的读取。全部时限单位为秒，配置见 [四字段应答与时限](RESPONSE_STANDARDIZATION.md)。

异步 HTTP 在 RPC 取消或预算到期时关闭本地连接；这不撤销 ShipHero 已接收的写入。客户端 deadline 到期后无法保证业务应答送达，调用方仍需先处理 gRPC 状态。CPU 解析/编码与事件循环调度不构成硬实时保证，预留时间也不是应答送达承诺。
