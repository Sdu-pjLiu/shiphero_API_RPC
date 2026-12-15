from pathlib import Path

from django.conf import settings

from proj_utils.shiphero_client import ShipHeroClient, ShipHeroError

QUERY_DIR = Path(__file__).resolve().parents[1] / "queries"


def load_query(field):
    """读取单个接口独立维护的 GraphQL 文件。"""
    return (QUERY_DIR / f"{field}.graphql").read_text("utf-8-sig")


def check_connection(connection):
    """只检查分页结构，不拆分边、节点和游标。"""
    if not isinstance(connection, dict) or not isinstance(connection.get("edges"), list):
        raise ShipHeroError(502, "ShipHero 分页结构错误")
    page = connection.get("pageInfo")
    if page is not None:
        if not isinstance(page, dict):
            raise ShipHeroError(502, "ShipHero 分页信息错误")
        for key in ("hasNextPage", "hasPreviousPage"):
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

    def _query(self, field, query, params, *, paged=False, connections=()):
        """按查询根节点封装响应，并检查主列表或关联列表的分页结构。"""
        variables = {k: v for k, v in params.items() if v not in (None, "", [])}
        try:
            payload = self.client.execute(query, variables)
            result = payload.get(field) if isinstance(payload, dict) else None
            if not isinstance(result, dict):
                raise ShipHeroError(502, f"ShipHero 未返回 {field}")
            response = {"code": 0, "msg": "success", "data": {field: result}}
            if variables.get("analyze"):
                return response
            data = result.get("data")
            if paged:
                check_connection(data)
            elif "data" in result and data is None:
                return {**response, "code": 404, "msg": f"未找到 {field}"}
            elif not isinstance(data, dict):
                raise ShipHeroError(502, f"ShipHero {field} 响应格式错误")
            for key in connections:
                if data.get(key) is not None:
                    check_connection(data[key])
            if field == "account" and data.get("warehouses") is not None:
                warehouses = data["warehouses"]
                if not isinstance(warehouses, list) or not all(isinstance(w, dict) for w in warehouses):
                    raise ShipHeroError(502, "ShipHero 仓库列表格式错误")
            return response
        except ShipHeroError as exc:
            return {"code": exc.code, "msg": str(exc), "request_id": exc.request_id}
