# Fastapi-Backend

STEP-1: -Creating and Setting Up the E-Commerce Project

      create a repo github repo and clone to antgravity or vs code.
      create venv and activate it.

Then:
       Install requirement.txt and create the main.py in the app folder

       In the main.py Step-1: This lines import fastapi and create an instance of the FastAPI class.(1-16)

STEP-2: Connecting the E-Commerce Project to PostgreSQL
        
        create env file and define the database_url and more in .env file
        name:Electronic-ecommerce
        And create the db folder in app and create session.py

Then:    
        create database url and create engine in session.py Step-2 line(1-7)   

        Step-3
        create the common/dependecies.py 
        create the function get_db() line (1-8)
        create core/config.py
        and install pydantic_settings
        And line(1-10).
        In the session  import settings from config.

Then:
        create the base and in database folder.
        And  add the DeclareBase form sqlalchemy.orm
        line(1-6)
        And create the users folder in Moundels and models.py for users Line(1-15)

Then:    
        create in the database directory create model_registery.py (line1-3) define the model
        That we need to import model_registery.py into the main.py  refer main incude it main (from app.database.model_regiestry import *
        from app.database.session import engine
        from app.database.base import Base
                                         )

        We create the the  userModel
Then: Building the UserReprository
       Now Create the user Repository
       Basically the Repo are  like You can find it 
       based some of the details like email ,phone number from the customers

       In the  Modeles create the file in Repositery.py
       we need to create the this class under it

       class UserRepository:
    def __init__(self,db:Session) ->None:
        self.db=db

    def get_all(self) -> list[User]:
        statement=select(User).order_by(User.id)

        return self.db.scalars(statement).all()

    def get_by_id(self, used_id:int) ->User|None:
        return self.db.get(User,user_id)

    def get_by_email(self, email:str)->User|None:
        statement=select(User).where(User.email==email)
        return self.db.scalars(statement).one_or_none()

    def create(self,user:User)-> None:
        self.db.add(user)
        self.db.commit()
        self.db.rufresh(user)
        return user
    
    def update(self, user:User)-> None:
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def delete(self,user:User)-> None:
        self.db.delete(user)
        self.db.commit()


Then : Building the AuthService

      create auth folder in module and 
      create auth/schema.py/services.py

      In services 
      from sqlalchemy.orm import Session
from app.Moudels.users.repository import UserRepository
from fastapi import HTTPException,status
class AuthService:
    def __init__(self,db:Session):
        self.user_repository=UserRepository(db)
    ## Payload as given by the  client

    def register(self, Payload:RegisterRequest)-> dict:
        existing_user=self.user_repository.get_by_email(Payload.email)

        if existing_user is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="User with email already exists."

            )
        
        Before do things above we need to create the in moudels/auth/schema u need create a 
        RegisterRequest and LoginRequest 

        After we need to import schmeas 
         
         

        And u need create role for this u need create moudel/users/schmea.py
          
       from enum import Enum

       class UserRole(str, Enum):
         ADMIN="admin"
         CUSTOMER="customer"

       define the role in the  services.py


       user=User(
            full_name=Payload.full_name,
            email=Payload.email,
            password_has="",
            is_active=True,
            role=UserRole.CUSTOMER.value
        )

        db.user=self.user_repository.create(user)
        return db_user


        we need creae tokes access so fo for the schema.py in users

        class UserBase():
    full_name: str
    email: str

class UserRead(UserBase):
    id: int
    is_active: bool
    role: UserBase


    class config:
        from_arrtibutes=True


     and we need convert our data into dict
      def dump_user(self,user:User) -> dict:
        return UserRead.model_validation(user).model_dump()

      db.user=self.user_repository.create(user)
        create_user=self.__dump_user(db_user)


        ## we need to create a token
        return {
            "access_token": "",
            "user":create_user
        }

Then:  We need create hash the passwornd and create tokenn
       In the core/security.py
       we wrote code


       from pwdlib import PasswordHash

     password_hash=PasswordHash.recommended()


    def hash_password(Password:str)-> str:
    return password_hash(Password)

    def verify_password(password: str ,hash_password: str)-> bool:
    return password_hash.verify(password,hash_password)

    after creating this one above we define hash_password=hash_password(payload.hash_password)

    for creating a token we need install pyjwt 
    go for the app.core.security.py
     create

     
    from pwdlib import PasswordHash
import jwt
from datetime import datetime,timedelta,timezone
from app.core.config import settings
from fastapi import HTTPException,status

password_hash=PasswordHash.recommended()


def hash_password(Password:str)-> str:
    return password_hash(Password)

def verify_password(password: str ,hash_password: str)-> bool:
    return password_hash.verify(password,hash_password)

def create_access_token(subject: str ,role: str)-> str:

    expires_at= datetime.now(timezone.utc) + timedelta(minutes=60)


    Payload(
        "sub": subject,
        "role":role,
        "exp": expires_at
    )
    token=jwt.encode(
        payload,
        settings.SECRET_KEY
        algorithm=settings.ALGORITHM


    )
    return token


def decode_access_token(token:str)-> dict:
   try:
    payload=jwt.decode(token,settings.SECRET_KEY,algorithms=[settings.ALGORITHMc])

    except:jwt.ExpiredSignature as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired"

        )
    except jwt.InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )
    
Step-3: create router method
       Moudel/auth/router.py
       
       from fastapi import APIRouter,Depends,HTTPException,status
from app.Moudels.auth.schemas import RegisterRequest ,LoginRequest
from sqlalchemy.orm import Session
from app.common.dependencies import get_db
from app.Moudels.auth.service import AuthService

router=APIRouter()

@router.post("/register",status_code=status.HTTP_201_CREATED,response_model= dict)
def register(Payload:RegisterRequest,db:Session=Depends(get_db))-> dict:

    service=AuthService(db)
    respone=service.register(Payload)


@router.post("/Login",status_code=status.HTTP_201_CREATED,response_model= LoginRequest)
def register(Payload:LoginRequest,db:Session=Depends(get_db))-> dict:

    service=AuthService(db)
    respone=service.login(Payload)

After this method:
       create directory
       app/api/routers.py

    from fastapi import APIRouter
from app.Moudels.auth.router import router as auth_router

api_router=APIRouter()

api_router.include_router(auth_router,prefix="/auth",tags=["Auth"])

and added to the main.py 
app.include_router(api_router,prefix="/api/v1")


STEP-4
Building the Userservice 
Means that:
Usermanagement services:
list of users 
guest user 
current user
update user
delete user and more
and define the user role admin or customer
In Moudel/users/service.py



from sqlalchemy.orm import Session
from app.Moudels.users.repository import UserRepository
from app.Moudels.users.model import User
from fastapi import HTTPException,status
class UserService:
    def __init__(self,db:Session):
        self.repository=UserRepository(db)


    def _dump_user(self,user:User) -> dict:
        return UserRead.model_validate(user).model_dump()

    def list_users(self)-> list[UserRead]:
        users=self.repository.get_all()
        result=[self._dump_user(user) for user in users]
        return result

    def get_user(self,user_id:int)->UserRead:
        user=self.repository.get_by_id
        if user is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )

    def get_current_user(self,user:User)-> UserRead:
        return self._dump_user(user)



    Afer that go for the Moudel/user/schmea.py 
    and create the user Update
    define in the service .py

    theen follow serivce.py and Router.py is like a CRUD Operation like that
Next: Go for the service.py
call ensure_admin_user in the main.py

see that we are using the ensume admin that for the for a access of list users and delete of users for the admin only  so we are entered
 Refe router.py


step-5 We are going to Create the Category Model:
Now create in app/Moudels/category
1. Creating the Category database model:
create Model.py

from app.database.base import Base
from sqlalchemy.orm import MappedColumn,Mapped
from sqlalchemy import Integer,Boolean,String,ForeignKey,DateTime,func
from datetime import datetime

## paraent_id is user for associsted with categoriess we can change or create or edit using parent id.
class Category(Base):
    __tablename__="Categories"
    id:Mapped[int]=MappedColumn(Integer,primary_key=True),
    name:Mapped[String]=MappedColumn(String(100), nullable=False,unique=True)
    paraent_id:Mapped[int|None]=MappedColumn(
        ForeginKey("categories.id"),
        nullable=True,
        default=None
    )
    is_active:Mapped(bool)=MappedColumn(Boolean,default=True,nullable=False)
    created_at:Mapped[datatime]=MappedColumn(
        Datetime(timezone),
        nullable=False,
        server_default=func.now(),
        onupdate=fun.now()
    )
2. Create the Category repository
create app/Moudels/category/ repository.py
from sqlalchemy.orm import Session
from sqlalchemy import Select
from app.Moudels.category import Category

class CategoryRepository:
    def __init__(self,db:Session)-> None:
        self.db=db

    def get_all(self)-> list[Category]:
        statement=Select(Category).order_by(Category.id)
        return self.db.scalars(statement).all()

    def get_by_id(self,category_id:int) -> Category|None:
        return self.db.get(Category,category_id)
    
    def create(self,category:Category)-> Category:
        self.db.add(category)
        self.db.commit()
        self.db.refresh(category)
        return category

    def update(self,category) -> Category:
        self.db.commit()
        self.db.refresh(category)
        return category
    
    def delete(self,category:Category)-> None:
        self.db.delete(category)
        self.db.commit()

3.Creating the category service
  Before categoryservice we need to create the schema
  so create app.Moudels.category.schemas.py


  Refer the service.py
4. Creating the category router
create the router.py in app/moudels/category/router.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.common.dependencies import get_db
from app.Moudels.category.schema import CategoryRead, CategoryUpdate, CategoryCreate
from app.Moudels.category.service import CategoryService
from typing import List

Category_router = APIRouter()

@Category_router.get("/", response_model=List[CategoryRead])
def list_categories(db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.list_categories()

@Category_router.get("/{category_id}", response_model=CategoryRead)
def get_category(category_id: int, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.get_category(category_id)

@Category_router.post("/", response_model=CategoryRead)
def create_category(payload: CategoryCreate, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.create_category(payload)

@Category_router.put("/{category_id}", response_model=CategoryRead)
def update_category(category_id: int, payload: CategoryUpdate, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.update_category(category_id, payload)

@Category_router.delete("/{category_id}", response_model=dict)
def delete_category(category_id: int, db: Session = Depends(get_db)):
    service = CategoryService(db)
    service.delete_category(category_id)
    return {"message": "Category deleted successfully"}


and include the category_router in api/router.py









