from fastapi import APIRouter,Depends,HTTPException,status
from app.Moudels.auth.schema import RegisterRequest,LoginRequest
from sqlalchemy.orm import Session
from app.common.dependencies import get_db
from app.Moudels.auth.service import AuthService

auth_router=APIRouter()

@auth_router.post("/register",status_code=status.HTTP_201_CREATED,response_model=dict)
def register(Payload:RegisterRequest,db:Session=Depends(get_db))-> dict:
    service=AuthService(db)
    return service.register(Payload)


@auth_router.post("/login",status_code=status.HTTP_200_OK,response_model=dict)
def login(Payload:LoginRequest,db:Session=Depends(get_db))-> dict:
    service=AuthService(db)
    return service.login(Payload)
