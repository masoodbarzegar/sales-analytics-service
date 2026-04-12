from datetime import datetime

from pydantic import BaseModel, ConfigDict


class OrderResponse(BaseModel):
    id: int
    external_id: str
    customer_name: str
    status: str
    amount: float
    currency: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

