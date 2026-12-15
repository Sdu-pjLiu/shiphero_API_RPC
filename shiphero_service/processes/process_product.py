from typing import Any

from shiphero_service.processes.process_query import QueryProcess, load_query
KIT_REMOVE_COMPONENTS_QUERY = load_query("kit_remove_components")
KIT_CLEAR_QUERY = load_query("kit_clear")
KIT_BUILD_QUERY = load_query("kit_build")
ASSEMBLY_UPDATE_COMPONENTS_QUERY = load_query("assembly_update_components")
ASSEMBLY_REMOVE_COMPONENTS_QUERY = load_query("assembly_remove_components")
ASSEMBLY_CLEAR_COMPONENTS_QUERY = load_query("assembly_clear_components")
ASSEMBLY_ADD_COMPONENTS_QUERY = load_query("assembly_add_components")
PRODUCT_QUERY = load_query("product")
PRODUCT_PROFILES_QUERY = load_query("product_profiles")
PRODUCT_STORES_QUERY = load_query("product_stores")
PRODUCTS_QUERY = load_query("products")
PRODUCT_ADD_TO_WAREHOUSE_QUERY = load_query("product_add_to_warehouse")
PRODUCT_CREATE_QUERY = load_query("product_create")
PRODUCT_DELETE_QUERY = load_query("product_delete")
PRODUCT_DELETE_IMAGE_QUERY = load_query("product_delete_image")
PRODUCT_UPDATE_QUERY = load_query("product_update")
WAREHOUSE_PRODUCT_UPDATE_QUERY = load_query("warehouse_product_update")


class ProductProcess(QueryProcess):

    async def get_product(self, **params: Any) -> dict[str, Any]:
        """按商品编号、商品编码或条码查询商品。"""
        return await self._query("product", PRODUCT_QUERY, params)

    async def list_product_profiles(self, **params: Any) -> dict[str, Any]:
        """查询商品计费分类首页。"""
        return await self._query('product_profiles', PRODUCT_PROFILES_QUERY, params)

    async def list_product_stores(self, **params: Any) -> dict[str, Any]:
        """按商品编码查询已关联店铺首页。"""
        return await self._query('product_stores', PRODUCT_STORES_QUERY, params)

    async def list_products(self, **params: Any) -> dict[str, Any]:
        """按商品、时间、客户和标签查询商品首页。"""
        return await self._query('products', PRODUCTS_QUERY, params)

    async def add_product_to_warehouse(self, **params: Any) -> dict[str, Any]:
        """为已有商品关联仓库。"""
        return await self._query('product_add_to_warehouse', PRODUCT_ADD_TO_WAREHOUSE_QUERY, params)

    async def create_product(self, **params: Any) -> dict[str, Any]:
        """创建商品并关联仓库。"""
        return await self._query('product_create', PRODUCT_CREATE_QUERY, params)

    async def delete_product(self, **params: Any) -> dict[str, Any]:
        """删除商品并从所有仓库移除。"""
        return await self._query('product_delete', PRODUCT_DELETE_QUERY, params)

    async def delete_product_image(self, **params: Any) -> dict[str, Any]:
        """按商品编码和图片路径删除单张图片。"""
        return await self._query('product_delete_image', PRODUCT_DELETE_IMAGE_QUERY, params)

    async def update_product(self, **params: Any) -> dict[str, Any]:
        """按商品编码更新商品资料。"""
        return await self._query('product_update', PRODUCT_UPDATE_QUERY, params)

    async def update_warehouse_product(self, **params: Any) -> dict[str, Any]:
        """更新单个仓库中的商品配置。"""
        return await self._query('warehouse_product_update', WAREHOUSE_PRODUCT_UPDATE_QUERY, params)

    async def add_assembly_components(self, **params: Any) -> dict[str, Any]:
        """为组装商品添加一个或多个组件。"""
        return await self._query('assembly_add_components', ASSEMBLY_ADD_COMPONENTS_QUERY, params)

    async def clear_assembly_components(self, **params: Any) -> dict[str, Any]:
        """清空组装商品组件。"""
        return await self._query('assembly_clear_components', ASSEMBLY_CLEAR_COMPONENTS_QUERY, params)

    async def remove_assembly_components(self, **params: Any) -> dict[str, Any]:
        """移除指定组装组件。"""
        return await self._query('assembly_remove_components', ASSEMBLY_REMOVE_COMPONENTS_QUERY, params)

    async def update_assembly_components(self, **params: Any) -> dict[str, Any]:
        """更新组装组件数量。"""
        return await self._query('assembly_update_components', ASSEMBLY_UPDATE_COMPONENTS_QUERY, params)

    async def build_kit(self, **params: Any) -> dict[str, Any]:
        """为已有商品添加组合商品组件。"""
        return await self._query('kit_build', KIT_BUILD_QUERY, params)

    async def clear_kit(self, **params: Any) -> dict[str, Any]:
        """清空组合商品在所有仓库中的组件。"""
        return await self._query('kit_clear', KIT_CLEAR_QUERY, params)

    async def remove_kit_components(self, **params: Any) -> dict[str, Any]:
        """移除组合商品的指定组件。"""
        return await self._query('kit_remove_components', KIT_REMOVE_COMPONENTS_QUERY, params)
