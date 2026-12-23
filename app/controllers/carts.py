from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..repositories.carts import CartRepository
from ..schemas import CartItemCreate, CartItemOut, CartOut
from ..services.carts import CartService

router = APIRouter(prefix="/carts", tags=["Carts"])


def service(db: Session):
    return CartService(db, CartRepository(db))


@router.post("/items", response_model=CartItemOut, status_code=status.HTTP_201_CREATED)
def add_cart_item(payload: CartItemCreate, db: Session = Depends(get_db)):
    return service(db).add_item(payload.model_dump())


@router.get("/{user_id}", response_model=CartOut)
def get_cart(user_id: int, db: Session = Depends(get_db)):
    return service(db).get_cart(user_id)


@router.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_cart_item(item_id: int, db: Session = Depends(get_db)):
    service(db).remove_item(item_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
