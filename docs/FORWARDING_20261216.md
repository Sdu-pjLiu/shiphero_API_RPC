# 失败应答与完整转发实现记录

> 历史审计记录。当前应答根节点与异步时限规范已更新，见[四字段应答与时限](RESPONSE_STANDARDIZATION.md)。本页旧协议编号、同步调用及未运行测试说明仅对应当时状态。

日期：2026-12-16。全部 **213/213 RPC** 已接入统一失败应答，异常处置留给调用方。没有新增业务 API，没有改动 Excel 行状态或静态 GraphQL 选择集。

## 实现结果

- 所有应答保留 code/msg/request_id/data 的字段 1..4，统一追加字段 5：meta。
- meta 共 18 个字段，包含 errors/details/path/locations、scope 警告、throttling、写入状态、空值路径及完整 raw_response。
- raw_response 保留实际 HTTP 状态、重复响应头、保留 Content-Encoding 的原始实体 bytes、版本和 body_complete。结构化解析使用单独的解码副本，解压失败仍保留完整实体。读取中途失败时保留实际已接收的字节；尚未收到上游响应时不伪造响应。
- HTTP、GraphQL、网络及本地参数失败均可通过同类型应答返回。强类型表示失败时仍保留完整原始实体，不把异常改成一次新的上游调用。
- 公共层不自动重试、补偿、刷新凭证、查询额度、查询写入状态或把正常 null 改成资源不存在。
- 请求使用 request_values 保留 presence，只传 validated_data；Process 移除原来的本地响应处置标志，保留静态文件原文及变量。
- 维护公共字段清单、历史参数失败断言和 HTTP 模拟返回格式。按要求没有运行这些测试。

具体字段、客户端示例及通道边界见 [失败转发说明](ERROR_HANDLING_DESIGN.md)。正式定义位于 [Proto](../shiphero_service/grpc/shiphero_service.proto)，旧设计草案已归并，不再维护第二份协议。

## 静态与协议检查

| 检查项 | 结果 |
|---|---|
| 统一 meta=5 与失败应答装饰器 | 213/213 |
| 强类型应答公共基类与 Proto 绑定 | 213/213 |
| 原有消息保留 | 1,931 个 |
| 原有字段编号、类型及 presence 保留 | 13,580 个 |
| 原有 RPC 名称和输入/输出类型 | 保持一致 |
| 原有 GraphQL 文件哈希 | 213/213 不变 |
| 官方业务字段、层级、参数与协议静态契约 | 213/213 通过，依据此前保存的官方定义 |
| GraphQL 语法、变量和片段 | 213 份通过；没有服务端完整 SDL |
| 自有协议 float32 字段 | 0 |
| Python AST、Django check | 通过 |
| generateproto --check | 通过 |
| pb2、gRPC stub、pyi | 已生成 |
| 测试框架 / 模拟 RPC 用例执行 | 未执行 |
| 真实账户请求 | 未执行 |

机器记录：[完整性检查](audit/forwarding_integrity_20261216.json)、[213 项业务契约静态检查](audit/forwarding_contracts_20261216.json)。以上不表示故障用例已经进行运行测试或真实联调。

客户端需同步更新生成协议。服务端消息上限默认为 64 MiB，可通过 SHIPHERO_GRPC_MAX_MESSAGE_BYTES 调整，客户端应设置对应接收上限；通道断开、客户端取消、无法解码或超过传输限制时，无法保证业务应答体交付，仍由调用方处理 gRPC 状态。
