from sqlalchemy.orm import Session
from app.Moudels.users.repository import UserRepository
from fastapi import HTTPException,status
from  app.Moudels.auth.schema import  RegisterRequest,LoginRequest
from app.Moudels.users.model import User
from app.Moudels.users.schema import UserRole,UserRead
from app.core.security import hash_password,create_access_token,verify_password

class AuthService:
    def __init__(self,db:Session):
        self.user_repository=UserRepository(db)

    def dump_user(self,user:User) -> dict:
        return UserRead.model_validate(user).model_dump()


    ## Payload as given by the  client

    def register(self, Payload:RegisterRequest)-> dict:
        existing_user=self.user_repository.get_by_email(Payload.email)

        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with email already exists."

            )  

        user=User(
            full_name=Payload.full_name,
            email=Payload.email,
            password_hash=hash_password(Payload.password),
            is_active=True,
            role=UserRole.CUSTOMER.value
        )

        db_user=self.user_repository.create(user)
        created_user=self.dump_user(db_user)


        ## we need to create a token
        access_token=create_access_token(
            str(db_user.id),
            db_user.role
        )
        return {
            "access_token": access_token,
            "user": created_user
        }
        
    def login(self,payload:LoginRequest)-> dict:
        user=self.user_repository.get_by_email(payload.email)
        if user is None or not user.is_active:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if not verify_password(payload.password,user.password_hash):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        access_token=create_access_token(str(user.id),user.role)

        created_user=self.dump_user(user)

        return{
            "access_token":access_token,
            "user": created_user
        }
