# 订单强类型应答

[请求与响应示例](API.md) · [完整消息类型和字段编号](../shiphero_service/grpc/shiphero_service.proto) · [中文字段说明](../shiphero_service/serializers/serializer_order.py)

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
