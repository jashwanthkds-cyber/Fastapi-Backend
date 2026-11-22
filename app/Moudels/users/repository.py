from sqlalchemy.orm import Session
from app.Moudels.users.model import User
from sqlalchemy import select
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