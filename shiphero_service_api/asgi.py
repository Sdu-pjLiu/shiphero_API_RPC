# 为支持 ASGI 的服务器提供 Django 异步应用入口。
"""
ASGI config for shiphero_service_api project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shiphero_service_api.settings')

application = get_asgi_application()
