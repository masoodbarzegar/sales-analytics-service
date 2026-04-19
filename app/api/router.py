from fastapi import APIRouter

from app.api.routes import orders, reports

api_router = APIRouter()

api_router.include_router(orders.router, tags=["orders"])
api_router.include_router(reports.router,tags=["reports"])
