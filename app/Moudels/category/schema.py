from pydantic import BaseModel

class CategoryBase(BaseModel):
     name: str
     paraent_id: int

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(BaseModel):
    name: str |None
    paraent_id: int |None


class CategoryRead(CategoryBase):
    id:int
    class config:
        from_attributes=True