from fastapi import HTTPException
from ..repositories.carts import CartRepository
from ..repositories.users import UserRepository
from ..repositories.products import ProductRepository


class CartService:
    def __init__(self, db, cart_repo: CartRepository):
        self.db = db
        self.repo = cart_repo
        self.users = UserRepository(db)
        self.products = ProductRepository(db)

    def add_item(self, data: dict):
        if not self.users.get(data["user_id"]):
            raise HTTPException(status_code=404, detail="User not found")
        product = self.products.get(data["product_id"])
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        existing = self.repo.get_user_item(data["user_id"], data["product_id"])
        already_in_cart = existing.quantity if existing else 0
        if already_in_cart + data["quantity"] > product.stock:
            raise HTTPException(status_code=400, detail="Requested quantity exceeds available stock")
        return self.repo.add_or_update(data["user_id"], data["product_id"], data["quantity"])

    def get_cart(self, user_id: int):
        if not self.users.get(user_id):
            raise HTTPException(status_code=404, detail="User not found")
        rows = self.repo.list_for_user(user_id)
        items = []
        total = 0.0
        for cart_item, product in rows:
            line_total = round(product.price * cart_item.quantity, 2)
            total += line_total
            items.append({
                "cart_item_id": cart_item.id,
                "product_id": product.id,
                "product_name": product.name,
                "unit_price": product.price,
                "quantity": cart_item.quantity,
                "line_total": line_total,
            })
        return {"user_id": user_id, "items": items, "total": round(total, 2)}

    def remove_item(self, item_id: int):
        item = self.repo.get_item(item_id)
        if not item:
            raise HTTPException(status_code=404, detail="Cart item not found")
        self.repo.delete(item)
