from sqlalchemy import select
from sqlalchemy.orm import Session
from ..models import Product


class ProductRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, product_id: int):
        return self.db.get(Product, product_id)

    def list(self):
        return list(self.db.scalars(select(Product).order_by(Product.id)))

    def create(self, data: dict):
        obj = Product(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, obj: Product, data: dict):
        for key, value in data.items():
            setattr(obj, key, value)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, obj: Product):
        self.db.delete(obj)
        self.db.commit()
