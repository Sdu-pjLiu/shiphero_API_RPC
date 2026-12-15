from typing import Any

from shiphero_service.processes.process_query import (
    QueryProcess,
    load_query,
)


LOT_ASSIGN_TO_LOCATION_QUERY = load_query("lot_assign_to_location")
LOCATION_UPDATE_QUERY = load_query("location_update")
LOCATION_DELETE_QUERY = load_query("location_delete")
LOCATION_CREATE_QUERY = load_query("location_create")
ITEM_LOCATION_DELETE_QUERY = load_query("item_location_delete")
INVENTORY_TRANSFER_QUERY = load_query("inventory_transfer")
INVENTORY_SYNC_ABORT_QUERY = load_query("inventory_sync_abort")
INVENTORY_SYNC_QUERY = load_query("inventory_sync")
INVENTORY_SUBTRACT_QUERY = load_query("inventory_subtract")
INVENTORY_REPLACE_QUERY = load_query("inventory_replace")
INVENTORY_REMOVE_QUERY = load_query("inventory_remove")
INVENTORY_ADD_QUERY = load_query("inventory_add")
INVENTORY_SYNC_ITEMS_STATUS_QUERY = load_query("inventory_sync_items_status")
INVENTORY_SYNC_STATUS_QUERY = load_query("inventory_sync_status")
INVENTORY_SYNC_STATUSES_QUERY = load_query("inventory_sync_statuses")
EXPIRATION_LOTS_QUERY = load_query("expiration_lots")
INVENTORY_CHANGES_QUERY = load_query("inventory_changes")
INVENTORY_SNAPSHOT_QUERY = load_query("inventory_snapshot")
INVENTORY_SNAPSHOTS_QUERY = load_query("inventory_snapshots")
ITEM_LOCATIONS_QUERY = load_query("item_locations")
LOCATION_QUERY = load_query("location")
LOCATIONS_QUERY = load_query("locations")
VENDORS_QUERY = load_query("vendors")
WAREHOUSE_PRODUCTS_QUERY = load_query("warehouse_products")
INVENTORY_ABORT_SNAPSHOT_QUERY = load_query("inventory_abort_snapshot")
INVENTORY_GENERATE_SNAPSHOT_QUERY = load_query("inventory_generate_snapshot")
LOT_CREATE_QUERY = load_query("lot_create")
LOT_DELETE_QUERY = load_query("lot_delete")
LOT_UPDATE_QUERY = load_query("lot_update")
LOTS_UPDATE_QUERY = load_query("lots_update")
VENDOR_ADD_PRODUCT_QUERY = load_query("vendor_add_product")
VENDOR_CREATE_QUERY = load_query("vendor_create")
VENDOR_DELETE_QUERY = load_query("vendor_delete")
VENDOR_REMOVE_PRODUCT_QUERY = load_query("vendor_remove_product")


LOCATION_BULK_CREATE_QUERY = load_query("location_bulk_create")


class InventoryProcess(QueryProcess):

    async def list_expiration_lots(self, **params: Any) -> dict[str, Any]:
        """按SKU或采购单公开编号查询有效期批次首页。"""
        return await self._query('expiration_lots', EXPIRATION_LOTS_QUERY, params)

    async def list_inventory_changes(self, **params: Any) -> dict[str, Any]:
        """按商品、仓库、库位和时间范围查询库存变更首页。"""
        return await self._query('inventory_changes', INVENTORY_CHANGES_QUERY, params)

    async def get_inventory_snapshot(self, **params: Any) -> dict[str, Any]:
        """按快照编号查询库存快照。"""
        return await self._query("inventory_snapshot", INVENTORY_SNAPSHOT_QUERY, params)

    async def list_inventory_snapshots(self, **params: Any) -> dict[str, Any]:
        """按仓库、客户和状态查询库存快照首页。"""
        return await self._query('inventory_snapshots', INVENTORY_SNAPSHOTS_QUERY, params)

    async def list_item_locations(self, **params: Any) -> dict[str, Any]:
        """根据商品和库位筛选库存关联记录首页。"""
        return await self._query('item_locations', ITEM_LOCATIONS_QUERY, params)

    async def get_location(self, **params: Any) -> dict[str, Any]:
        """按公开编号或名称查询库位。"""
        return await self._query('location', LOCATION_QUERY, params)

    async def list_locations(self, **params: Any) -> dict[str, Any]:
        """按库位编号、仓库、商品、名称、类型及可用状态查询库位首页。"""
        return await self._query('locations', LOCATIONS_QUERY, params)

    async def list_vendors(self, **params: Any) -> dict[str, Any]:
        """查询供应商首页及地址。"""
        return await self._query('vendors', VENDORS_QUERY, params)

    async def list_warehouse_products(self, **params: Any) -> dict[str, Any]:
        """按仓库、商品、客户及变更时间查询仓库商品首页。"""
        return await self._query('warehouse_products', WAREHOUSE_PRODUCTS_QUERY, params)

    async def abort_inventory_snapshot(self, **params: Any) -> dict[str, Any]:
        """取消生成中的库存快照。"""
        return await self._query('inventory_abort_snapshot', INVENTORY_ABORT_SNAPSHOT_QUERY, params)

    async def generate_inventory_snapshot(self, **params: Any) -> dict[str, Any]:
        """提交库存快照生成任务。"""
        return await self._query('inventory_generate_snapshot', INVENTORY_GENERATE_SNAPSHOT_QUERY, params)

    async def create_lot(self, **params: Any) -> dict[str, Any]:
        """按商品编码创建批次。"""
        return await self._query('lot_create', LOT_CREATE_QUERY, params)

    async def delete_lot(self, **params: Any) -> dict[str, Any]:
        """按公开编号删除批次。"""
        return await self._query('lot_delete', LOT_DELETE_QUERY, params)

    async def update_lot(self, **params: Any) -> dict[str, Any]:
        """按公开编号更新批次。"""
        return await self._query('lot_update', LOT_UPDATE_QUERY, params)

    async def update_lots(self, **params: Any) -> dict[str, Any]:
        """批量更新批次启用状态。"""
        return await self._query('lots_update', LOTS_UPDATE_QUERY, params)

    async def add_vendor_product(self, **params: Any) -> dict[str, Any]:
        """为供应商关联商品。"""
        return await self._query('vendor_add_product', VENDOR_ADD_PRODUCT_QUERY, params)

    async def create_vendor(self, **params: Any) -> dict[str, Any]:
        """创建供应商。"""
        return await self._query('vendor_create', VENDOR_CREATE_QUERY, params)

    async def delete_vendor(self, **params: Any) -> dict[str, Any]:
        """按编号删除供应商。"""
        return await self._query('vendor_delete', VENDOR_DELETE_QUERY, params)

    async def remove_vendor_product(self, **params: Any) -> dict[str, Any]:
        """解除供应商和商品关联。"""
        return await self._query('vendor_remove_product', VENDOR_REMOVE_PRODUCT_QUERY, params)

    async def list_inventory_sync_items_status(self, **params: Any) -> dict[str, Any]:
        """按同步任务和状态查询官方默认大小的一页明细。"""
        return await self._query('inventory_sync_items_status', INVENTORY_SYNC_ITEMS_STATUS_QUERY, params)

    async def get_inventory_sync_status(self, **params: Any) -> dict[str, Any]:
        """按可选任务编号查询同步进度。"""
        return await self._query("inventory_sync_status", INVENTORY_SYNC_STATUS_QUERY, params)

    async def list_inventory_sync_statuses(self, **params: Any) -> dict[str, Any]:
        """按仓库、客户和状态查询同步任务默认大小的一页。"""
        return await self._query('inventory_sync_statuses', INVENTORY_SYNC_STATUSES_QUERY, params)

    async def add_inventory(self, **params: Any) -> dict[str, Any]:
        """向库位或物流容器增加库存。"""
        return await self._query('inventory_add', INVENTORY_ADD_QUERY, params)

    async def remove_inventory(self, **params: Any) -> dict[str, Any]:
        """从库位或物流容器移除库存。"""
        return await self._query('inventory_remove', INVENTORY_REMOVE_QUERY, params)

    async def replace_inventory(self, **params: Any) -> dict[str, Any]:
        """替换库位或物流容器的库存数量。"""
        return await self._query('inventory_replace', INVENTORY_REPLACE_QUERY, params)

    async def subtract_inventory(self, **params: Any) -> dict[str, Any]:
        """扣减库位或物流容器库存。"""
        return await self._query('inventory_subtract', INVENTORY_SUBTRACT_QUERY, params)

    async def sync_inventory(self, **params: Any) -> dict[str, Any]:
        """从文件地址启动后台库存同步。"""
        return await self._query('inventory_sync', INVENTORY_SYNC_QUERY, params)

    async def abort_inventory_sync(self, **params: Any) -> dict[str, Any]:
        """中止待处理或执行中的库存同步。"""
        return await self._query('inventory_sync_abort', INVENTORY_SYNC_ABORT_QUERY, params)

    async def transfer_inventory(self, **params: Any) -> dict[str, Any]:
        """在同一仓库的库位或物流容器间转移库存。"""
        return await self._query('inventory_transfer', INVENTORY_TRANSFER_QUERY, params)

    async def delete_item_locations(self, **params: Any) -> dict[str, Any]:
        """删除库存数量为零的商品库位关联。"""
        return await self._query('item_location_delete', ITEM_LOCATION_DELETE_QUERY, params)

    async def create_location(self, **params: Any) -> dict[str, Any]:
        """创建仓库库位。"""
        return await self._query('location_create', LOCATION_CREATE_QUERY, params)

    async def delete_location(self, **params: Any) -> dict[str, Any]:
        """删除未存放商品的库位。"""
        return await self._query('location_delete', LOCATION_DELETE_QUERY, params)

    async def update_location(self, **params: Any) -> dict[str, Any]:
        """更新库位属性与尺寸。"""
        return await self._query('location_update', LOCATION_UPDATE_QUERY, params)

    async def assign_lot_to_location(self, **params: Any) -> dict[str, Any]:
        """将批次分配给库位。"""
        return await self._query('lot_assign_to_location', LOT_ASSIGN_TO_LOCATION_QUERY, params)

    async def bulk_create_locations(self, **params: Any) -> dict[str, Any]:
        """批量创建库位，仅转发本次明确提供的参数。"""
        return await self._query('location_bulk_create', LOCATION_BULK_CREATE_QUERY, params)
