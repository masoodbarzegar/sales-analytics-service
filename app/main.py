from fastapi import FastAPI

from app.api.router import api_router
from app.db.init_db import init_db

app = FastAPI(title="Sales Analytics Service")

@app.on_event("startup")
def on_startup() -> None:
    init_db()

app.include_router(api_router) 

@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
