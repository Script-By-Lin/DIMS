"""Routes package — aggregates all API routers."""

from fastapi import APIRouter

from backend.api.routes.auth_routes import router as auth_router
from backend.api.routes.user_routes import router as user_router
from backend.api.routes.product_routes import router as product_router
from backend.api.routes.category_routes import router as category_router
from backend.api.routes.supplier_routes import router as supplier_router
from backend.api.routes.warehouse_routes import router as warehouse_router
from backend.api.routes.stock_movement_routes import router as stock_movement_router
from backend.api.routes.dashboard_routes import router as dashboard_router

api_router = APIRouter()

api_router.include_router(auth_router, prefix="/auth", tags=["Authentication"])
api_router.include_router(user_router, prefix="/users", tags=["Users"])
api_router.include_router(product_router, prefix="/products", tags=["Products"])
api_router.include_router(category_router, prefix="/categories", tags=["Categories"])
api_router.include_router(supplier_router, prefix="/suppliers", tags=["Suppliers"])
api_router.include_router(warehouse_router, prefix="/warehouses", tags=["Warehouses"])
api_router.include_router(stock_movement_router, prefix="/stock-movements", tags=["Stock Movements"])
api_router.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])

__all__ = ["api_router"]
