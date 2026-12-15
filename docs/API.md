<!-- 中文说明：已封装的 gRPC 接口、参数、示例及错误处理。 -->
# ShipHero 订单接口

[单笔查询](#getorder) · [列表查询](#listorders) · [全部响应字段](ORDER_FIELDS.md)

## 查询范围与成本

响应示例展示消息的逻辑层级。data 是嵌套消息，可直接访问。[字段说明](ORDER_FIELDS.md)

展开多层分页会增加查询成本。上线前用相同的筛选条件设置 `analyze=true` 估算复杂度，检查账户额度，再将其改为 false 获取数据。页大小由各自的 GraphQL 文件固定，RPC 不接收分页参数。当前每次 RPC 只发一次请求，不自动翻页，也不自动重试。详见 [ShipHero 查询额度说明](https://developer.shiphero.com/graphql-primer/)。

## GetOrder

[项目架构与启动步骤](README.md) · [Proto 定义](../shiphero_service/grpc/shiphero_service.proto) · [ShipHero 官方 order 查询](https://developer.shiphero.com/schema/queries/order.html)

完整方法路径为 `/shiphero_service_api.shiphero_service.ShipHeroRpcController/GetOrder`，请求类型为 `GetOrderRequest`，返回类型为 `GetOrderResponse`。

服务端通过 `POST https://public-api.shiphero.com/graphql` 请求上游，并自行添加 Bearer 凭证。调用方无需传递 ShipHero Token。

## 请求 GetOrderRequest

| 字段 | 类型 | 必填 | 说明 |
| --- | --- | --- | --- |
| `id` | string | 是 | ShipHero Public API 的订单 ID。不能用展示订单号 `order_number` 替代。空值或纯空白会被拒绝 |
| `analyze` | bool | 否 | 默认 false。设为 true 时仅估算查询复杂度，不返回订单 |

示例使用 Proto 原始字段名。下列 ID 和返回数据均为示例，联调时换成当前账号可访问的订单 ID。

```json
{"id": "T3JkZXI6MTIzNA=="}
```

## 响应 GetOrderResponse

本次协议变更需要同步更新客户端。RPC 保留 `code` 和 `msg`。成功时按 ShipHero 层级读取 `data.order.request_id`、`data.order.complexity` 和 `data.order.data`。上游异常的追踪 ID 仍在顶层 `request_id`。仅估算时，最内层业务数据可以缺省。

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

## Python 调用示例

启动本地服务后，在项目根目录使用以下示例查询一笔订单。请求只接受 id 和 analyze。

```python
import grpc
from shiphero_service.grpc.shiphero_service_pb2 import GetOrderRequest
from shiphero_service.grpc.shiphero_service_pb2_grpc import ShipHeroRpcControllerStub

with grpc.insecure_channel("127.0.0.1:50051") as channel:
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

## 错误处理

先检查 gRPC 调用是否成功，再检查响应中的 `code`。例如，空白 ID 会触发 gRPC 的 `INVALID_ARGUMENT`，此时没有正常的业务响应。客户端等待超时可能得到 `DEADLINE_EXCEEDED`。

| 响应 code | 触发条件 | 建议处理 |
| --- | --- | --- |
| 404 | 普通查询中上游返回了 order 对象，但其 data 为空 | 核对订单 ID 和账号可见范围 |
| 500 | 服务端未配置访问令牌 | 设置环境变量并重启 |
| 502 | 网络异常、GraphQL errors、缺少 order 对象或响应结构异常 | 结合 msg 和 request_id 排查。GraphQL 多个错误只返回第一条 |
| 504 | 请求 ShipHero 时触发超时 | 检查上游耗时，客户端设置的网络超时为 15 秒 |
| 其他上游 HTTP 错误 | 保留上游 HTTP 状态码，例如 401、403、429 | 检查令牌、权限或请求频率 |

上游 HTTP 错误保留原状态码。若响应包含 GraphQL errors，则提取首条错误的 message 和 request_id，否则返回 ShipHero HTTP 加状态码。上游 HTTP 错误可能与本地业务码重合。若 `msg` 形如 `ShipHero HTTP 404`，说明收到的是 HTTP 错误。

## ListOrders

按条件查询一页订单。完整方法路径为 `/shiphero_service_api.shiphero_service.ShipHeroRpcController/ListOrders`。对应 [ShipHero orders](https://developer.shiphero.com/schema/queries/orders.html) 和 [列表查询模板](../shiphero_service/queries/orders.graphql)。

### 请求 ListOrdersRequest

所有字段均可选。空请求查询首批 10 笔订单。未传布尔值时不筛选该属性，显式传 false 会筛选该属性为假的订单。空数组不会发送给上游。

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

### 响应 ListOrdersResponse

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

## 分页字段的缺省语义

pageInfo 缺失不能推断为最后一页。可选字段用 HasField 判断是否存在。普通 null 对应缺省，重复字段缺省时读作空列表。

## 固定查询范围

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
