from fastapi import APIRouter, Depends
from fastapi.responses import Response
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.repositories.order_repository import OrderRepository
from app.services.report_service import ReportService
from app.utils.csv_exporter import export_orders_to_csv

router = APIRouter()


@router.get("/reports/summary")
def get_summary(db: Session = Depends(get_db)) -> dict:
    service = ReportService(db)
    return service.get_summary()


@router.get("/reports/export")
def export_orders(db: Session = Depends(get_db)) -> Response:
    repo = OrderRepository(db)
    orders = repo.list_all()

    print("EXPORT ORDER COUNT:", len(orders))

    csv_data = export_orders_to_csv(orders)

    return Response(
        content=csv_data,
        media_type="text/csv",
        headers={
            "Content-Disposition": "attachment; filename=orders.csv"
        },
    )