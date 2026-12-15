from typing import Any

from pathlib import Path

from django.conf import settings

from proj_utils.shiphero_client import ShipHeroClient, ShipHeroError
from proj_utils.shiphero_response import document_operation

QUERY_DIR = Path(__file__).resolve().parents[1] / "queries"


def load_query(field):
    """读取单个接口独立维护的 GraphQL 文件。"""
    return (QUERY_DIR / f"{field}.graphql").read_text("utf-8-sig")


def check_connection(connection):
    """只检查分页结构，不拆分边、节点和游标。"""
    if not isinstance(connection, dict) or not isinstance(connection.get("edges"), list):
        raise ShipHeroError(502, "ShipHero 分页结构错误")
    page_key = "pageInfo" if "pageInfo" in connection else "page_info"
    page = connection.get(page_key)
    if page is not None:
        if not isinstance(page, dict):
            raise ShipHeroError(502, "ShipHero 分页信息错误")
        page_flags = ("hasNextPage", "hasPreviousPage") if page_key == "pageInfo" else ("has_next_page", "has_previous_page")
        for key in page_flags:
            if page.get(key) is not None and not isinstance(page[key], bool):
                raise ShipHeroError(502, "ShipHero 分页标志错误")
    count = connection.get("total_count")
    if count is not None and (type(count) is not int or not 0 <= count <= 2147483647):
        raise ShipHeroError(502, "ShipHero 分页总数错误")
    for edge in connection["edges"]:
        if not isinstance(edge, dict) or not isinstance(edge.get("node"), dict):
            raise ShipHeroError(502, "ShipHero 分页节点错误")


class QueryProcess:
    def __init__(self):
        self.client = ShipHeroClient(settings.SHIPHERO_ACCESS_TOKEN)

    async def _query(self, field: str, query: str, params: dict[str, Any]) -> dict[str, Any]:
        """仅转发已校验变量，失败与部分结果同样交给调用方处理。"""
        root, _ = document_operation(query)
        if root != field:
            raise ShipHeroError(500, "静态 GraphQL 根节点与 RPC 不一致", phase="ADMISSION", kind="PROXY_CONFIG_ERROR", source="PROXY")
        return await self.client.execute(query, params)
