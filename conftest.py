"""让 pytest 与 manage.py test 使用相同的 Django 配置。"""

import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "shiphero_rpc_python.settings")
django.setup()
