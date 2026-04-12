from fastapi import APIRouter

router = APIRouter()

@router.get("/orders/ping")
def orders_ping() -> dict[str, str]:
    return {"message": "order route ready"}
