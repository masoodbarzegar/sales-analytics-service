from collections import defaultdict
from sqlalchemy.orm import Session

from app.db.models import Order


class ReportService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_summary(self) -> dict:
        orders = self.db.query(Order).all()

        total_orders = len(orders)
        total_revenue = sum(o.amount for o in orders)
        avg_order_value = total_revenue / total_orders if total_orders else 0

        revenue_by_status = defaultdict(float)

        for o in orders:
            if o.status == "paid":
                revenue_by_status[o.status] += o.amount

        return {
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "average_order_value": avg_order_value,
            "revenue_by_status": dict(revenue_by_status),
        }
