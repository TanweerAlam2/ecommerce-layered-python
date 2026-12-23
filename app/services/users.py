from fastapi import HTTPException
from ..repositories.users import UserRepository


class UserService:
    def __init__(self, repo: UserRepository):
        self.repo = repo

    def create(self, data: dict):
        if self.repo.get_by_email(data["email"]):
            raise HTTPException(status_code=409, detail="Email already registered")
        return self.repo.create(data)

    def list(self):
        return self.repo.list()

    def get(self, user_id: int):
        user = self.repo.get(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def update(self, user_id: int, data: dict):
        user = self.get(user_id)
        if "email" in data and data["email"] != user.email:
            existing = self.repo.get_by_email(data["email"])
            if existing:
                raise HTTPException(status_code=409, detail="Email already registered")
        return self.repo.update(user, data)

    def delete(self, user_id: int):
        user = self.get(user_id)
        self.repo.delete(user)
