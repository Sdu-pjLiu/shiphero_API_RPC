# 为支持 WSGI 的服务器提供 Django 同步应用入口。
"""
WSGI config for shiphero_service_api project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shiphero_service_api.settings')

application = get_wsgi_application()
