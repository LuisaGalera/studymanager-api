from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.responses import success_response
from app.schemas.user_schema import UserCreate, UserUpdate, UserResponse
from app.services.user_service import UserService

router = APIRouter(prefix="/users", tags=["Users"])
service = UserService()


@router.post("")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = service.create_user(db, user.model_dump())
    return success_response(
        "User created successfully",
        UserResponse.model_validate(new_user).model_dump(mode="json"),
        201
    )


@router.get("")
def get_users(db: Session = Depends(get_db)):
    users = service.get_users(db)
    data = [UserResponse.model_validate(user).model_dump(mode="json") for user in users]
    return success_response("Users retrieved successfully", data)


@router.get("/{user_id}")
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = service.get_user_by_id(db, user_id)
    return success_response(
        "User retrieved successfully",
        UserResponse.model_validate(user).model_dump(mode="json")
    )


@router.put("/{user_id}")
def update_user(user_id: int, user_data: UserUpdate, db: Session = Depends(get_db)):
    updated_user = service.update_user(db, user_id, user_data.model_dump())
    return success_response(
        "User updated successfully",
        UserResponse.model_validate(updated_user).model_dump(mode="json")
    )


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    service.delete_user(db, user_id)
    return success_response("User deleted successfully", None)
