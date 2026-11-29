from typing import List
from sqlalchemy.orm import Session
from app.Moudels.users.model import User
from app.Moudels.users.repository import UserRepository
from fastapi import HTTPException,status
from app.core.security import hash_password
from app.Moudels.users.schema import UserRead,UserUpdate,UserRole

class UserService:
    def __init__(self,db:Session):
        self.repository=UserRepository(db)


    def _dump_user(self,user:User) -> dict:
        return UserRead.model_validate(user).model_dump()

    def list_users(self)-> List[UserRead]:
        users=self.repository.get_all()
        result=[self._dump_user(user) for user in users]
        return result

    def get_user(self,user_id:int)->UserRead:
        user=self.repository.get_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        return self._dump_user(user)

    def get_current_user(self,user:User)-> UserRead:
        return self._dump_user(user)

    def update_user(self,user_id:int,payload:UserUpdate)-> UserRead:
        user=self.repository.get_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User Not Found"
            )
        changes=payload.model_dump(exclude_unset=True)
        if "full_name" in changes:
            user.full_name=changes["full_name"]
        db_user=self.repository.update(user)
        return self._dump_user(db_user)


    def delete_user(self,user_id:int)->None:
        user=self.repository.get_by_id(user_id)
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User Not Found"
            )
        self.repository.delete(user)

    def ensure_admin_user(self)->None:
        admin_email="Jashwanthk0702@gmail.com"
        admin_password="Jashwanth@2002"

        existing_admin=self.repository.get_by_email(admin_email)
        if existing_admin is not None:
            return
        
        admin_user=User(
            full_name="JashwanthAdmin",
            email=admin_email,
            password_hash=hash_password(admin_password),
            is_active=True,
            role=UserRole.ADMIN.value
        )
        self.repository.create(admin_user)