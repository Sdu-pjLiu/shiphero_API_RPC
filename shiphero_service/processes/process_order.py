# 将 ShipHero 单笔和列表查询结果映射到订单 RPC 消息。
from pathlib import Path

from django.conf import settings

from proj_utils.shiphero_client import ShipHeroClient, ShipHeroError
from shiphero_service.processes.process_query import check_connection

QUERY_DIR = Path(__file__).resolve().parents[1] / "queries"
ORDER_QUERY = (QUERY_DIR / "order.graphql").read_text("utf-8-sig")
ORDERS_QUERY = (QUERY_DIR / "orders.graphql").read_text("utf-8-sig")


class OrderProcess:
    def __init__(self):
        self.client = ShipHeroClient(settings.SHIPHERO_ACCESS_TOKEN)

    def get_order(self, id, analyze=False):
        """订单单查：按 ShipHero Public API ID 查询单笔订单。"""
        variables = {"id": id, "analyze": False if analyze is None else analyze}
        return self._query("order", ORDER_QUERY, variables)

    def list_orders(self, **params):
        """订单列查：按筛选条件查询首屏订单。"""
        return self._query("orders", ORDERS_QUERY, params)

    def _query(self, field, query, variables):
        """执行订单查询并统一封装响应。analyze 为真时仅返回状态、请求 ID 和查询复杂度。"""
        try:
            # 保留显式 false，空列表和空字符串不发送。
            variables = {key: val for key, val in variables.items() if val not in (None, "", [])}
            result = self.client.execute(query, variables).get(field)
            if not isinstance(result, dict):
                raise ShipHeroError(502, f"ShipHero 未返回 {field}")
            response = {"code": 0, "msg": "success", "data": {field: result}}
            if variables.get("analyze"):
                return response
            data = result.get("data")
            if field == "order":
                if data is None:
                    return {**response, "code": 404, "msg": "未找到订单"}
                orders = (data,)
            else:
                check_connection(data)
                orders = (edge["node"] for edge in data["edges"])
            for order in orders:
                if order.get("line_items") is not None:
                    check_connection(order["line_items"])
            return response
        except ShipHeroError as exc:
            return {"code": exc.code, "msg": str(exc), "request_id": exc.request_id}
        except (AttributeError, TypeError, KeyError, IndexError):
            return {"code": 502, "msg": "ShipHero 订单响应格式错误"}
