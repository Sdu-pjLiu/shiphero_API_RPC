# 声明 ShipHero 业务应用在 Django 中的注册名称。
from django.apps import AppConfig


class ShipHeroServiceConfig(AppConfig):
    name = "shiphero_service"

    def ready(self):
        """启动时校验超时配置，避免错误配置到请求阶段才暴露。"""
        from proj_utils.shiphero_timeouts import timeout_policy

        timeout_policy()
