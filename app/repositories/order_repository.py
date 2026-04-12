from sqlalchemy.orm import Session

from app.db.models import Order

class OrderRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def get_by_external_id(self, external_id: str) -> Order | None:
        return self.db.query(Order).filter(Order.external_id == external_id).first()

    def create(self, order_data: dict) -> Order:
        order = Order(**order_data)
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def list_all(self) -> list[Order]:
        return self.db.query(Order).order_by(Order.created_at.desc()).all()
