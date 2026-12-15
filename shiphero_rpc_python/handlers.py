# 将 ShipHero 业务服务注册到 gRPC 服务器。
from django_socio_grpc.services.app_handler_registry import AppHandlerRegistry

from shiphero_service.services.service_shiphero import ShipHeroRpcService


def grpc_handlers(server):
    registry = AppHandlerRegistry("shiphero_service", server)
    registry.register(ShipHeroRpcService)
