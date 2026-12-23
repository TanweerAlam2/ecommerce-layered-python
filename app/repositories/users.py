from sqlalchemy import select
from sqlalchemy.orm import Session
from ..models import User


class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, user_id: int):
        return self.db.get(User, user_id)

    def get_by_email(self, email: str):
        return self.db.scalar(select(User).where(User.email == email))

    def list(self):
        return list(self.db.scalars(select(User).order_by(User.id)))

    def create(self, data: dict):
        obj = User(**data)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def update(self, obj: User, data: dict):
        for key, value in data.items():
            setattr(obj, key, value)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def delete(self, obj: User):
        self.db.delete(obj)
        self.db.commit()
