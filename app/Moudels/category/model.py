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
