from fastapi import HTTPException
from ..repositories.products import ProductRepository


class ProductService:
    def __init__(self, repo: ProductRepository):
        self.repo = repo

    def create(self, data: dict):
        return self.repo.create(data)

    def list(self):
        return self.repo.list()

    def get(self, product_id: int):
        product = self.repo.get(product_id)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product

    def update(self, product_id: int, data: dict):
        return self.repo.update(self.get(product_id), data)

    def delete(self, product_id: int):
        self.repo.delete(self.get(product_id))
