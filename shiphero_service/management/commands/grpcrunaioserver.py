"""沿用框架服务器，并在事件循环结束前释放 ShipHero HTTP 连接。"""

from django_socio_grpc.management.commands.grpcrunaioserver import (
    Command as ServerCommand,
)

from proj_utils.shiphero_transport import close_client


class Command(ServerCommand):  # type: ignore[misc]  # 框架未提供类型声明
    async def _serve(self) -> None:
        """在正常退出或取消时关闭当前循环的上游连接池。"""
        try:
            await super()._serve()
        finally:
            await close_client()
