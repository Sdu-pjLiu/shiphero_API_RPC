<!-- 中文说明：项目功能、调用链和本地开发指南。 -->
# ShipHero 查询服务

本项目向内部调用方提供 gRPC 接口，由服务端统一访问 ShipHero GraphQL。另见 [账户和计费接口及调用示例](BILLING.md) 和 [接口进度表](ShipHero_API.xlsx)。

订单模块已实现 [GetOrder 单笔订单查询](API.md) 和 [ListOrders 订单列表查询](API.md#listorders)，支持按订单 ID 查询订单信息、收货地址和商品明细，也可只估算查询复杂度。

每次调用都直接请求 ShipHero。当前不缓存、不写入数据库，不提供写入接口。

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
        S-->>C: INVALID_ARGUMENT
    else 参数有效
        S->>P: 在线程中执行 get_order 或 list_orders
        P->>H: 查询模板和变量
        H->>G: HTTPS POST 携带 Bearer 凭证
        G-->>H: JSON 响应
        H-->>P: 返回数据或抛出 ShipHeroError
        P-->>S: 整理订单、分页或错误信息
        S-->>C: 序列化为 GetOrderResponse
    end
```

## 代码位置

| 文件或目录 | 职责 |
| --- | --- |
| [项目配置](../shiphero_service_api/settings.py) | 启用异步 gRPC，指定服务注册入口，读取环境变量 |
| [服务注册](../shiphero_service_api/handlers.py) | 使用 AppHandlerRegistry 注册 ShipHeroRpcService |
| [服务实现](../shiphero_service/services/service_shiphero.py) | 声明 RPC，调用序列化器，通过 sync_to_async 执行同步业务逻辑 |
| [订单序列化器](../shiphero_service/serializers/serializer_order.py) | 按 GetOrder 和 ListOrders 分区定义请求与响应，两个接口共用嵌套订单消息 |
| [订单处理](../shiphero_service/processes/process_order.py) | 加载查询，拼装变量，保留分页、边和节点层级，映射业务错误 |
| [单笔模板](../shiphero_service/queries/order.graphql) 和 [列表模板](../shiphero_service/queries/orders.graphql) | 每个文件独立声明查询变量、分页参数和完整明细字段 |
| [公共客户端](../proj_utils/shiphero_client.py) | 添加认证头、发送 HTTP 请求、解析 JSON 和处理异常 |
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

本地测试无需真实凭证。访问真实订单时，在启动服务的终端设置环境变量，只填令牌本身。当前服务使用单一凭证，启动时读取，更新后需重启。

```powershell
$env:SHIPHERO_ACCESS_TOKEN = "替换为有效令牌"
.\.venv\Scripts\python.exe manage.py grpcrunaioserver 127.0.0.1:50051 --dev
```

另开终端，按 [API 文档](API.md) 调用。示例使用本机明文 gRPC，仅用于本地开发。不要将真实凭证、收货地址或电话提交到仓库。

## 修改字段与生成协议

单查和列查的请求、响应分别在顶层序列化器的 `Meta.proto_class` 绑定对应消息。响应直接读取嵌套字段，无需解析 JSON。

先检查查询模板是否选取目标字段，再更新业务映射和序列化器。如果 RPC 消息发生变化，运行以下命令并核对已有字段编号是否保持不变。

```powershell
.\.venv\Scripts\python.exe -X utf8 manage.py generateproto
.\.venv\Scripts\python.exe -m grpc_tools.protoc -I. --pyi_out=. shiphero_service/grpc/shiphero_service.proto
.\.venv\Scripts\python.exe manage.py test shiphero_service
```

生成命令可能覆盖生成文件的头部注释。部署时需同时包含 `queries/order.graphql` 和 `queries/orders.graphql`，业务模块在导入时会读取它。
