from sqlalchemy import select
from sqlalchemy.orm import Session
from ..models import CartItem, Product


class CartRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_item(self, item_id: int):
        return self.db.get(CartItem, item_id)

    def get_user_item(self, user_id: int, product_id: int):
        return self.db.scalar(select(CartItem).where(
            CartItem.user_id == user_id, CartItem.product_id == product_id
        ))

    def list_for_user(self, user_id: int):
        rows = self.db.execute(
            select(CartItem, Product)
            .join(Product, Product.id == CartItem.product_id)
            .where(CartItem.user_id == user_id)
            .order_by(CartItem.id)
        ).all()
        return rows

    def add_or_update(self, user_id: int, product_id: int, quantity: int):
        item = self.get_user_item(user_id, product_id)
        if item:
            item.quantity += quantity
        else:
            item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
            self.db.add(item)
        self.db.commit()
        self.db.refresh(item)
        return item

    def delete(self, item: CartItem):
        self.db.delete(item)
        self.db.commit()

    def clear(self, user_id: int):
        for item in list(self.db.scalars(select(CartItem).where(CartItem.user_id == user_id))):
            self.db.delete(item)
        self.db.commit()
