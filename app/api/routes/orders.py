from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.repositories.order_repository import OrderRepository
from app.schemas.order import OrderResponse
from app.services.order_fetcher import OrderFetcher
from app.services.order_processor import OrderProcessor

router = APIRouter()

@router.post("/sync/orders")
def sync_orders(db: Session = Depends(get_db)) -> dict:
    fetcher = OrderFetcher()
    processor = OrderProcessor()
    repo = OrderRepository(db)

    raw_orders = fetcher.fetch()

    created = 0
    skipped = 0

    for raw in raw_orders:
        existing = repo.get_by_external_id(raw["id"])
        if existing:
            skipped += 1
            continue

        data = processor.process(raw)
        repo.create(data)
        created += 1

    return {
        "created": created,
        "skipped": skipped,
        "total": len(raw_orders),
    }

@router.get("/orders", response_model=list[OrderResponse])
def list_orders(db: Session = Depends(get_db)) -> list[OrderResponse]:
    repo = OrderRepository(db)
    return repo.list_all()

