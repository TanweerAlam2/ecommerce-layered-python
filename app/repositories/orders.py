from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload
from ..models import Order


class OrderRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, order: Order):
        self.db.add(order)
        self.db.commit()
        self.db.refresh(order)
        return order

    def get(self, order_id: int):
        stmt = select(Order).options(selectinload(Order.items)).where(Order.id == order_id)
        return self.db.scalar(stmt)

    def list_for_user(self, user_id: int):
        stmt = (
            select(Order).options(selectinload(Order.items))
            .where(Order.user_id == user_id).order_by(Order.id.desc())
        )
        return list(self.db.scalars(stmt))
