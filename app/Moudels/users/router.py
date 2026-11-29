from fastapi import APIRouter,Depends,HTTPException,status
from sqlalchemy.orm import Session
from app.common.dependencies import get_db,get_current_user
from app.Moudels.users.schema import UserRead,UserUpdate,UserRole
from app.Moudels.users.service import UserService
from typing import List
from app.Moudels.users.model import User

user_router=APIRouter()

@user_router.get("/",response_model=List[UserRead])
def list_users(current_user:User=Depends(get_current_user),
               db:Session=Depends(get_db)):

    #if current_user.role!=UserRole.ADMIN.value:
     #   raise HTTPException(
    #        status_code=status.HTTP_401_UNAUTHORIZED,
     #       detail="Only Admin Can Access this Data"
     #   )
    service=UserService(db)
    users=service.list_users()
    return users

@user_router.get("/profile",response_model=UserRead)
def get_current_user_profile(
        current_user:User=Depends(get_current_user),
        db:Session=Depends(get_db)):
    service=UserService(db)
    user=service.get_current_user(current_user)
    return user

@user_router.get("/{user_id}", response_model=UserRead)
def get_user(user_id:int, db:Session=Depends(get_db)):
    service=UserService(db)
    user=service.get_user(user_id)
    return user

@user_router.put("/{user_id}",response_model=UserRead)
def update_user(
        user_id:int,
        payload:UserUpdate,
        db:Session=Depends(get_db)):
    service=UserService(db)
    user=service.update_user(user_id,payload)
    return user

@user_router.delete("/{user_id}")
def delete_user(user_id:int,
            current_user:User =Depends(get_current_user),
          db:Session=Depends(get_db)):
    service=UserService(db)
    service.delete_user(user_id)
    return {"message":"User deleted successfully"}