from fastapi import APIRouter

router = APIRouter()

@router.get("/reports/ping")
def reports_ping() -> dict[str, str]:
    return {"message": "reports route ready"}