import csv
import io
from typing import List

from app.db.models import Order

def export_orders_to_csv(orders: List[Order]) -> str:
    output = io.StringIO()
    writer = csv.writer(output)

    # header
    writer.writerow([
        "id",
        "external_id",
        "customer_name",
        "status",
        "amount",
        "currency",
        "created_at",
    ])

    # rows
    for o in orders:
        writer.writerow([
            o.id,
            o.external_id,
            o.customer_name,
            o.status,
            o.amount,
            o.currency,
            o.created_at.isoformat(),
        ])
    
    return output.getvalue()