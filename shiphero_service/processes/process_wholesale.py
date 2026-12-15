from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
WHOLESALE_SET_AS_READY_TO_PICK_QUERY = load_query("wholesale_set_as_ready_to_pick")
WHOLESALE_ORDER_UPDATE_STAGING_LOCATION_QUERY = load_query("wholesale_order_update_staging_location")
WHOLESALE_ORDER_UPDATE_PICKING_FLOW_QUERY = load_query("wholesale_order_update_picking_flow")
WHOLESALE_ORDER_TRANSFER_PICKS_TO_STAGING_QUERY = load_query("wholesale_order_transfer_picks_to_staging")
WHOLESALE_ORDER_PRINT_MANUAL_PICKING_SHEET_QUERY = load_query("wholesale_order_print_manual_picking_sheet")
WHOLESALE_ORDER_PRINT_LABELS_QUERY = load_query("wholesale_order_print_labels")
WHOLESALE_ORDER_MARK_AS_PACKED_QUERY = load_query("wholesale_order_mark_as_packed")
WHOLESALE_ORDER_IMPORT_PACKING_LAYOUT_QUERY = load_query("wholesale_order_import_packing_layout")
WHOLESALE_ORDER_FULFILL_QUERY = load_query("wholesale_order_fulfill")
WHOLESALE_ORDER_AUTO_ALLOCATE_FOR_PICKING_QUERY = load_query("wholesale_order_auto_allocate_for_picking")
WHOLESALE_STAGING_LOCATION_CANDIDATES_QUERY = load_query("wholesale_staging_location_candidates")
WHOLESALE_ORDER_QUERY = load_query("wholesale_order")
WHOLESALE_ORDERS_QUERY = load_query("wholesale_orders")
WHOLESALE_ORDER_CREATE_QUERY = load_query("wholesale_order_create")
WHOLESALE_ORDER_EDIT_OUTBOUND_SCHEDULE_QUERY = load_query("wholesale_order_edit_outbound_schedule")
WHOLESALE_ORDER_GENERATE_BOL_DOCUMENT_QUERY = load_query("wholesale_order_generate_bol_document")
WHOLESALE_ORDER_GENERATE_LABELS_QUERY = load_query("wholesale_order_generate_labels")
WHOLESALE_ORDER_PRINT_PACKING_LIST_QUERY = load_query("wholesale_order_print_packing_list")
WHOLESALE_ORDER_PRINT_PACKING_SLIP_QUERY = load_query("wholesale_order_print_packing_slip")
WHOLESALE_ORDER_UPDATE_QUERY = load_query("wholesale_order_update")


class WholesaleProcess(QueryProcess):

    async def get_wholesale_order(self, **params: Any) -> dict[str, Any]:
        """按批发单编号或订单编号查询批发单。"""
        return await self._query('wholesale_order', WHOLESALE_ORDER_QUERY, params)

    async def list_wholesale_orders(self, **params: Any) -> dict[str, Any]:
        """按客户、外部订单号和时间范围查询批发单首页。"""
        return await self._query('wholesale_orders', WHOLESALE_ORDERS_QUERY, params)

    async def create_wholesale_order(self, **params: Any) -> dict[str, Any]:
        """创建批发订单。"""
        return await self._query('wholesale_order_create', WHOLESALE_ORDER_CREATE_QUERY, params)

    async def edit_wholesale_order_outbound_schedule(self, **params: Any) -> dict[str, Any]:
        """修改批发订单出库进度与提货日期。"""
        return await self._query('wholesale_order_edit_outbound_schedule', WHOLESALE_ORDER_EDIT_OUTBOUND_SCHEDULE_QUERY, params)

    async def generate_wholesale_order_bol_document(self, **params: Any) -> dict[str, Any]:
        """生成批发订单提单并返回PDF地址。"""
        return await self._query('wholesale_order_generate_bol_document', WHOLESALE_ORDER_GENERATE_BOL_DOCUMENT_QUERY, params)

    async def generate_wholesale_order_labels(self, **params: Any) -> dict[str, Any]:
        """异步生成批发订单配送及箱标签。"""
        return await self._query('wholesale_order_generate_labels', WHOLESALE_ORDER_GENERATE_LABELS_QUERY, params)

    async def print_wholesale_order_packing_list(self, **params: Any) -> dict[str, Any]:
        """生成批发订单装箱清单。"""
        return await self._query('wholesale_order_print_packing_list', WHOLESALE_ORDER_PRINT_PACKING_LIST_QUERY, params)

    async def print_wholesale_order_packing_slip(self, **params: Any) -> dict[str, Any]:
        """生成批发订单装箱单PDF。"""
        return await self._query('wholesale_order_print_packing_slip', WHOLESALE_ORDER_PRINT_PACKING_SLIP_QUERY, params)

    async def update_wholesale_order(self, **params: Any) -> dict[str, Any]:
        """更新批发订单和明细计量单位。"""
        return await self._query('wholesale_order_update', WHOLESALE_ORDER_UPDATE_QUERY, params)

    async def list_wholesale_staging_location_candidates(self, **params: Any) -> dict[str, Any]:
        """按发货仓库和搜索条件查询候选暂存库位当前页。"""
        return await self._query('wholesale_staging_location_candidates', WHOLESALE_STAGING_LOCATION_CANDIDATES_QUERY, params)

    async def auto_allocate_wholesale_order_for_picking(self, **params: Any) -> dict[str, Any]:
        """按库位批次及库存排序自动分配批发订单拣货库存。"""
        return await self._query('wholesale_order_auto_allocate_for_picking', WHOLESALE_ORDER_AUTO_ALLOCATE_FOR_PICKING_QUERY, params)

    async def fulfill_wholesale_order(self, **params: Any) -> dict[str, Any]:
        """履约批发订单的待处理发货单。"""
        return await self._query('wholesale_order_fulfill', WHOLESALE_ORDER_FULFILL_QUERY, params)

    async def import_wholesale_order_packing_layout(self, **params: Any) -> dict[str, Any]:
        """导入批发订单托盘包裹和装箱明细结构。"""
        return await self._query('wholesale_order_import_packing_layout', WHOLESALE_ORDER_IMPORT_PACKING_LAYOUT_QUERY, params)

    async def mark_wholesale_order_as_packed(self, **params: Any) -> dict[str, Any]:
        """标记批发订单已装箱。"""
        return await self._query('wholesale_order_mark_as_packed', WHOLESALE_ORDER_MARK_AS_PACKED_QUERY, params)

    async def print_wholesale_order_labels(self, **params: Any) -> dict[str, Any]:
        """获取批发订单标签文件地址。"""
        return await self._query('wholesale_order_print_labels', WHOLESALE_ORDER_PRINT_LABELS_QUERY, params)

    async def print_wholesale_order_manual_picking_sheet(self, **params: Any) -> dict[str, Any]:
        """生成批发订单手工拣货单。"""
        return await self._query('wholesale_order_print_manual_picking_sheet', WHOLESALE_ORDER_PRINT_MANUAL_PICKING_SHEET_QUERY, params)

    async def transfer_wholesale_order_picks_to_staging(self, **params: Any) -> dict[str, Any]:
        """将批发订单已拣商品移入暂存区。"""
        return await self._query('wholesale_order_transfer_picks_to_staging', WHOLESALE_ORDER_TRANSFER_PICKS_TO_STAGING_QUERY, params)

    async def update_wholesale_order_picking_flow(self, **params: Any) -> dict[str, Any]:
        """更新批发订单拣货流程。"""
        return await self._query('wholesale_order_update_picking_flow', WHOLESALE_ORDER_UPDATE_PICKING_FLOW_QUERY, params)

    async def update_wholesale_order_staging_location(self, **params: Any) -> dict[str, Any]:
        """设置批发订单暂存库位。"""
        return await self._query('wholesale_order_update_staging_location', WHOLESALE_ORDER_UPDATE_STAGING_LOCATION_QUERY, params)

    async def set_wholesale_order_ready_to_pick(self, **params: Any) -> dict[str, Any]:
        """设置批发订单待拣货状态。"""
        return await self._query('wholesale_set_as_ready_to_pick', WHOLESALE_SET_AS_READY_TO_PICK_QUERY, params)
