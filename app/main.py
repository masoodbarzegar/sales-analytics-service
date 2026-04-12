from fastapi import FastAPI
from app.api.router import api_router

app = FastAPI(title="Sales Analytics Service")

app.include_router(api_router) 

@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok"}
