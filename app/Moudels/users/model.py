from app.database.base import Base
from sqlalchemy.orm import Mapped,MappedColumn,Relationship
from sqlalchemy import String,Integer,Boolean,DateTime
from datetime import datetime
from sqlalchemy import func,true

class User(Base):
    __tablename__="users"

    id:Mapped[int]=MappedColumn(Integer,primary_key=True)
    full_name:Mapped[str]=MappedColumn(String(150),nullable=False)
    email:Mapped[str]=MappedColumn(String(255),nullable=False,unique=True)
    password_hash:Mapped[str]=MappedColumn(String(255))
    is_active:Mapped[bool]=MappedColumn(Boolean,default=True,nullable=False)
    role:Mapped[str]=MappedColumn(String(50), default="customer",nullable=False)
