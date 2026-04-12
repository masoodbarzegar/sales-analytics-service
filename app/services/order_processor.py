from datetime import datetime
from typing import Dict

class OrderProcessor:
    def process(self, raw: Dict) -> Dict:
        return{
                "external_id": raw["id"],
                "customer_name": raw["customer"],
                "status": raw["status"],
                "amount": float(raw["amount"]),
                "currency": raw.get("currency", "USD"),
                "created_at": datetime.fromisoformat(raw["created_at"]),
        }
