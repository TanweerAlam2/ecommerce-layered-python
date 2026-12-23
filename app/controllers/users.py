from fastapi import APIRouter, Depends, Response, status
from sqlalchemy.orm import Session
from ..database import get_db
from ..repositories.users import UserRepository
from ..schemas import UserCreate, UserOut, UserUpdate
from ..services.users import UserService

router = APIRouter(prefix="/users", tags=["Users"])


def service(db: Session):
    return UserService(UserRepository(db))


@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    return service(db).create(payload.model_dump())


@router.get("/", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    return service(db).list()


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return service(db).get(user_id)


@router.patch("/{user_id}", response_model=UserOut)
def update_user(user_id: int, payload: UserUpdate, db: Session = Depends(get_db)):
    return service(db).update(user_id, payload.model_dump(exclude_unset=True))


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, db: Session = Depends(get_db)):
    service(db).delete(user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
