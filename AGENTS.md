# ShipHero RPC 开发规范

每次开发前先读本文，再对照现有 `GetOrder`、`ListOrders` 的完整调用链。直接修改当前项目，只实现本次指定的 API，默认不打包。

## 分层与命名

- 本服务负责将内部 gRPC 请求转换为 ShipHero GraphQL 调用。订单流转、库存计算等业务逻辑留给调用方。
- `services/` 负责 RPC 注册、入参校验和响应转换。`processes/` 负责组织变量、调用接口和映射数据。`serializers/` 定义请求、响应及嵌套对象。Process 和 Serializer 文件按业务模块划分。
- 单查用 `GetOrder / get_order`，列查用 `ListOrders / list_orders`。核心方法用中文文档字符串说明用途、查询条件或分页范围。
- 仅在需要持久化或 ORM 查询时创建 Model。无需求时不创建 models、filters 或空占位模块。

## 接口实现

- 对照官方 Schema 和示例检查参数、返回类型、列表和可空性。每个 API 在 `queries/` 独立维护完整的 `.graphql` 文件。单查、列查分别维护字段，不拼接查询语句，不跨文件共享字段片段。
- 核对上游参数、类型和分页层级。`order` 顶层不传 `after`。明细游标只传给 `line_items`，与 `orders.data` 主列表游标分开。列查默认每次返回一页，保留游标、下一页标志及可用的总数。
- 请求先调用 `is_valid(raise_exception=True)`，仅用 `validated_data` 发起查询。保留有效的 `False` 和 `0`。写入接口须区分未传、显式 `null`、空字符串和空列表。
- 统一复用 `ShipHeroClient` 和公共异常处理。异步 Service 调用同步 HTTP 逻辑时使用 `sync_to_async`，避免阻塞事件循环。
- 处理 HTTP、GraphQL、JSON 解析异常和必要的结构错误。响应使用 `ResponseSerializer(instance=result).amessage` 并等待结果，不额外调用响应的 `is_valid()`。
## 序列化与应答

- 按业务模块组织序列化器，单查、列查用 region 分区。每个字段写中文注释，默认 required=False、allow_null=True，仍须在发出请求前校验上游必填条件。顶层请求和应答绑定 Meta.proto_class，普通 ProtoSerializer 不写 fields="__all__" 或空 Meta。
- 按 GraphQL 选择集定义强类型嵌套应答。同构片段共用序列化器，关联对象按选中的字段有限展开。对象数组用 many=True，标量数组用 ListField。动态 JSON 标量用 google.protobuf.Value，注意数字精度，legacy_id 使用 int64。
- data 直接返回消息对象，不编码成 JSON 文本，不保留旧客户端兼容字段。外层 code、msg 表示调用结果，顶层 request_id 用于错误追踪。成功时 request_id、complexity 保留在查询根节点下，analyze 模式允许业务数据缺省。
- 订单单查路径为 data.order.data，列查为 data.orders.data.edges[].node。原样保留 line_items.edges[].node、cursor、pageInfo、hasNextPage 等名称和层级，不平铺或填充分页默认值。订单接口当前不暴露 first、after。
- Protobuf 可选字段用 HasField 区分缺省与 0、false、空字符串。普通 null 映射为缺省，repeated 不区分缺失和空列表。新增查询字段时同步更新协议，不能依赖未知字段透传。

## 提交前检查

- 对照两份查询及所有片段核对字段名、类型、层级和列表基数。开发阶段不维护旧协议副本。协议有变化时按 docs/README.md 重新生成 .proto、_pb2.py、_pb2_grpc.py 和 _pb2.pyi，执行 generateproto --check。
- 同步更新 docs/ 和调用示例。测试覆盖请求校验、单查列查、多层明细、空值、分页、大整数、复杂度分析、异常以及查询与协议的一致性。说明未验证项。
