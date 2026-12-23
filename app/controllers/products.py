from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..repositories.products import ProductRepository
from ..schemas import ProductCreate, ProductOut, ProductUpdate
from ..services.products import ProductService

router = APIRouter(prefix="/products", tags=["Products"])


def service(db: Session):
    return ProductService(ProductRepository(db))


@router.post("/", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(payload: ProductCreate, db: Session = Depends(get_db)):
    return service(db).create(payload.model_dump())


@router.get("/", response_model=list[ProductOut])
def list_products(db: Session = Depends(get_db)):
    return service(db).list()


@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    return service(db).get(product_id)


@router.patch("/{product_id}", response_model=ProductOut)
def update_product(product_id: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    return service(db).update(product_id, payload.model_dump(exclude_unset=True))


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    service(db).delete(product_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
