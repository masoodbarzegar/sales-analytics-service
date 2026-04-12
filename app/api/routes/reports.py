from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.services.report_service import ReportService

router = APIRouter()


@router.get("/reports/summary")
def get_summary(db: Session = Depends(get_db)) -> dict:
    service = ReportService(db)
    return service.get_summary()
