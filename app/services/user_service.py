from fastapi import HTTPException
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository


class UserService:

    def __init__(self):
        self.repository = UserRepository()

    def create_user(self, db: Session, user_data: dict):
        existing_user = self.repository.get_by_email(db, user_data["email"])
        if existing_user:
            raise HTTPException(status_code=400, detail="Email already registered")

        return self.repository.create(db, user_data)

    def get_users(self, db: Session):
        return self.repository.get_all(db)

    def get_user_by_id(self, db: Session, user_id: int):
        user = self.repository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return user

    def update_user(self, db: Session, user_id: int, user_data: dict):
        user = self.repository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        existing_user = self.repository.get_by_email(db, user_data["email"])
        if existing_user and existing_user.id != user_id:
            raise HTTPException(status_code=400, detail="Email already registered")

        return self.repository.update(db, user, user_data)

    def delete_user(self, db: Session, user_id: int):
        user = self.repository.get_by_id(db, user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")

        self.repository.delete(db, user)
