# ShipHero RPC 开发规范

每次开发前先读本文，再对照现有 `GetOrder`、`ListOrders` 的完整调用链。直接修改当前项目，只实现本次指定的 API，默认不打包。

## 开发前必读与验收依据

1. 每个 API 开发、修改或评审前，先从 [接口索引](docs/ShipHero_API.xlsx) 打开该接口的官方 Schema 文档及 [EXAMPLES](https://developer.shiphero.com/examples/)。逐条阅读参数、返回类型、关联类型、示例请求、变量和响应，不能用相邻接口推断。没有独立章节时，阅读同一 Schema 页的 Query 或 Mutation、Variables、Response，并在索引标注来源。无法访问时记录未核实项。
2. Schema 决定字段、类型、可空性和参数位置。EXAMPLES 用于核对实际调用及嵌套路径，示例为提高可读性会省略字段。禁止按短示例裁剪响应、照搬示例 ID、猜测参数或把网页折叠标记当作可执行语句。差异须先核对关联类型并在接口文档说明。
3. 以官方完整选择集为基准，逐层保留当前页所有已选字段。循环关系明确展开边界，分页说明页大小及游标用途。每次调整同步核对 GraphQL、Serializer、Proto、调用示例与测试。出现未覆盖的上游字段应修复映射，不得静默丢弃或改用 JSON 字符串。
4. 提交前逐接口对照官方样例验证 RPC 返回，覆盖多层数组、空值、0、false、大整数和分页。维护索引的 API 文档与示例两个可点击链接，勿猜测不存在的 Examples 锚点。

## 分层与命名

- 本服务负责将内部 gRPC 请求转换为 ShipHero GraphQL 调用。订单流转、库存计算等业务逻辑留给调用方。
- `services/` 负责 RPC 注册、入参校验和响应转换。`processes/` 负责组织变量、调用接口和映射数据。`serializers/` 定义请求、响应及嵌套对象。Process 和 Serializer 文件按业务模块划分。
- 单查用 `GetOrder / get_order`，列查用 `ListOrders / list_orders`。核心方法用中文文档字符串说明用途、查询条件或分页范围。
- 仅在需要持久化或 ORM 查询时创建 Model。无需求时不创建 models、filters 或空占位模块。

## 接口实现

- 对照官方 Schema 和示例检查参数、返回类型、列表和可空性。每个 API 在 `queries/` 独立维护完整的 `.graphql` 文件。单查、列查分别维护字段，不拼接查询语句，不跨文件共享字段片段。
- 核对上游参数、类型和分页层级。`order` 顶层不传 `after`。明细游标只传给 `line_items`，与 `orders.data` 主列表游标分开。列查默认每次返回一页，保留游标、下一页标志及可用的总数。
- 请求先调用 `is_valid(raise_exception=True)`，仅用 `validated_data` 发起查询。保留有效的 `False` 和 `0`。写入接口须区分未传、显式 `null`、空字符串和空列表。
- 统一复用 `ShipHeroClient` 和公共失败应答封装。请求失败也回复同类型消息，完整转发上游错误及原始 HTTP 响应；异常处置、重试、补偿和状态核对由调用方完成，中转层不自动执行。Service、Process、ShipHeroClient 与 HTTPX 使用完整异步调用链，直接 await，保证取消能关闭本地 HTTP 流；同步解析与业务字段定义不发起额外请求。
- 处理 HTTP、GraphQL、JSON 解析异常和必要的结构错误。响应使用 `ResponseSerializer(instance=result).amessage` 并等待结果，不额外调用响应的 `is_valid()`。
## 序列化与应答

- 按业务模块组织序列化器，单查、列查用 region 分区。每个字段写中文注释，默认 required=False、allow_null=True，仍须在发出请求前校验上游必填条件。顶层请求和应答绑定 Meta.proto_class，普通 ProtoSerializer 不写 fields="__all__" 或空 Meta。
- 按 GraphQL 选择集定义强类型嵌套应答。同构片段共用序列化器，关联对象按选中的字段有限展开。对象数组用 many=True，标量数组用 ListField。动态 JSON 标量用 google.protobuf.Value，注意数字精度，legacy_id 使用 int64。GraphQL Float 使用 Protobuf double，禁止默认降为 float32；测试须覆盖高精度小数的请求与应答。
- data 直接返回消息对象，不编码成 JSON 文本，不保留旧客户端兼容字段。根节点仅保留 code/msg/data/count；data.request_id 用于错误追踪。count 仅复制已选择的主集合总数，未知或不适用时缺省，不用当前页长度代替。成功时 request_id、complexity 保留在查询根节点下，analyze 模式允许业务数据缺省。
- 全部 RPC 使用公共 `GatewayResponseSerializer` 和 `forward_rpc_errors`，固定 code=1、msg=2、data=4、count=6；根字段编号 3、5 保留不用，request_id、meta 仅在 data 内声明。请求编号和完整转发详情放在 data.request_id、data.meta。完整上游实体通过 data.meta.raw_response.body 的 bytes 转发；不得用自动业务处置代替失败回复。具体约定见 docs/ERROR_HANDLING_DESIGN.md。
- 订单单查路径为 data.order.data，列查为 data.orders.data.edges[].node。原样保留 line_items.edges[].node、cursor、pageInfo、hasNextPage 等名称和层级，不平铺或填充分页默认值。订单接口当前不暴露 first、after。
- Protobuf 可选字段用 HasField 区分缺省与 0、false、空字符串。普通 null 映射为缺省，repeated 不区分缺失和空列表。新增查询字段时同步更新协议，不能依赖未知字段透传。

## 提交前检查

- 所有已实现接口统一维护在 [接口手册](docs/API.md)，按业务模块更新目录、请求参数、响应路径、调用示例与官方链接。验收通过后，将 Excel 对应行的 A 至 I 列设为与已有接口相同的绿色高亮，保留原有超链接。
- 对照官方展开路径检查关联对象。新增字段时同时维护 `test_related_fields.py`，确保关联字段经过 RPC 序列化后仍可读取。
- 对照本次涉及的全部查询及所有片段核对字段名、类型、层级和列表基数。开发阶段不维护旧协议副本。协议有变化时按 docs/README.md 重新生成 .proto、_pb2.py、_pb2_grpc.py 和 _pb2.pyi，执行 generateproto --check。
- 同步更新 docs/ 和调用示例。测试覆盖请求校验、单查列查、多层明细、空值、分页、大整数、复杂度分析、异常以及查询与协议的一致性。说明未验证项。

## GraphQL 请求约定

- 直接使用 ShipHero 官方查询文档，模块级调用 `load_query()`，只通过 variables 传参。禁止生成查询或 Python 查询常量文件。
- 复用 QueryProcess 和进程级 HTTPX 连接池。新增接口运行 `python manage.py checkgraphql`，有官方 Schema 时加 `--schema 文件路径` 做完整校验。

## 时限与取消

- RPC 默认总时限 60 秒，连接/连接池各 5 秒、读/写各 15 秒，均允许环境变量配置且必须为有限正数。有效预算取服务端总时限与客户端剩余 deadline 的较小值，预留 0.25 秒用于应答；HTTP 各阶段不超过剩余预算。
- 总预算到期时取消本地 HTTP 等待并尽量返回 code=504；客户端取消或通道 deadline 已到时遵循 gRPC 状态，不吞掉 CancelledError。取消 HTTP 不表示 ShipHero 已撤销或未执行写入，中转层不自动重试。
