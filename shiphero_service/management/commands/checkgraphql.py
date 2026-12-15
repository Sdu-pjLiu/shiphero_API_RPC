"""只读检查查询原文，不生成或改写 GraphQL。"""
import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from shiphero_service.processes.process_query import QUERY_DIR, load_query


class Command(BaseCommand):
    help = "检查独立查询语法，可传入 ShipHero 官方 SDL 或 introspection JSON"
    requires_system_checks = []

    def add_arguments(self, parser):
        parser.add_argument("--schema", type=Path)

    def handle(self, *args, schema=None, **options):
        try:
            from graphql import GraphQLError, Source, build_client_schema, build_schema, parse, validate
            from graphql.validation import (
                KnownFragmentNamesRule, NoFragmentCyclesRule, NoUndefinedVariablesRule,
                NoUnusedFragmentsRule, NoUnusedVariablesRule, UniqueArgumentNamesRule,
                UniqueFragmentNamesRule, UniqueVariableNamesRule,
            )
        except ImportError as exc:
            raise CommandError("请先安装 graphql-core") from exc

        model = None
        if schema:
            try:
                raw = schema.read_text("utf-8-sig")
                if schema.suffix.lower() == ".json":
                    doc = json.loads(raw)
                    if not isinstance(doc, dict) or doc.get("errors"):
                        raise ValueError("无效的 introspection 响应")
                    model = build_client_schema(doc.get("data", doc))
                else:
                    model = build_schema(raw)
            except (OSError, ValueError, TypeError, KeyError, GraphQLError) as exc:
                raise CommandError(f"{schema}: {exc}") from exc

        # validate 要求传入 Schema。离线仅运行与业务类型无关的规则。
        rules = None
        if model is None:
            model = build_schema("type Query { placeholder: String }")
            rules = (
                KnownFragmentNamesRule, NoFragmentCyclesRule, NoUndefinedVariablesRule,
                NoUnusedFragmentsRule, NoUnusedVariablesRule, UniqueArgumentNamesRule,
                UniqueFragmentNamesRule, UniqueVariableNamesRule,
            )
        files = sorted(QUERY_DIR.glob("*.graphql"))
        if not files:
            raise CommandError("未找到查询文件")
        errors = []
        for path in files:
            try:
                document = parse(Source(load_query(path.stem), name=path.name))
                errors.extend(str(error) for error in validate(model, document, rules=rules))
            except (OSError, ValueError, GraphQLError, TypeError) as exc:
                errors.append(f"{path.name}: {exc}")
        if errors:
            raise CommandError("\n".join(errors))
        mode = "语法及 Schema" if schema else "语法、变量和片段，未提供官方 Schema"
        self.stdout.write(f"{len(files)} 个文件检查通过（{mode}）")
