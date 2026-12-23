from fastapi import HTTPException
from sqlalchemy.orm import Session
from ..models import Order, OrderItem
from ..repositories.carts import CartRepository
from ..repositories.orders import OrderRepository
from ..repositories.users import UserRepository


class OrderService:
    def __init__(self, db: Session):
        self.db = db
        self.carts = CartRepository(db)
        self.orders = OrderRepository(db)
        self.users = UserRepository(db)

    def checkout(self, user_id: int):
        if not self.users.get(user_id):
            raise HTTPException(status_code=404, detail="User not found")
        rows = self.carts.list_for_user(user_id)
        if not rows:
            raise HTTPException(status_code=400, detail="Cart is empty")

        # Recheck stock at checkout and persist order + inventory in one transaction.
        try:
            total = 0.0
            order = Order(user_id=user_id, total_amount=0.0, status="PLACED")
            for cart_item, product in rows:
                if cart_item.quantity > product.stock:
                    raise HTTPException(
                        status_code=400,
                        detail=f"Insufficient stock for product: {product.name}"
                    )
                total += product.price * cart_item.quantity
                order.items.append(OrderItem(
                    product_id=product.id,
                    product_name=product.name,
                    unit_price=product.price,
                    quantity=cart_item.quantity,
                ))
                product.stock -= cart_item.quantity

            order.total_amount = round(total, 2)
            self.db.add(order)
            for cart_item, _product in rows:
                self.db.delete(cart_item)
            self.db.commit()
            return self.orders.get(order.id)
        except Exception:
            self.db.rollback()
            raise

    def get(self, order_id: int):
        order = self.orders.get(order_id)
        if not order:
            raise HTTPException(status_code=404, detail="Order not found")
        return order

    def list_for_user(self, user_id: int):
        if not self.users.get(user_id):
            raise HTTPException(status_code=404, detail="User not found")
        return self.orders.list_for_user(user_id)
