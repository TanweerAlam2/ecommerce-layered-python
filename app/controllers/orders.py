from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..schemas import OrderOut
from ..services.orders import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/checkout/{user_id}", response_model=OrderOut)
def checkout(user_id: int, db: Session = Depends(get_db)):
    return OrderService(db).checkout(user_id)


@router.get("/{order_id}", response_model=OrderOut)
def get_order(order_id: int, db: Session = Depends(get_db)):
    return OrderService(db).get(order_id)


@router.get("/user/{user_id}", response_model=list[OrderOut])
def list_user_orders(user_id: int, db: Session = Depends(get_db)):
    return OrderService(db).list_for_user(user_id)
