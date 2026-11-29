from app.Moudels.category.repository import CategoryRepository
from typing import List
from sqlalchemy.orm import Session
from app.Moudels.category.model import Category
from fastapi import HTTPException,status
from app.Moudels.category.schema import CategoryRead,CategoryCreate,CategoryUpdate



class CategoryService:
    def __init__(self,db:Session)-> None:
        self.repository=CategoryRepository(db)

    def __dump_category(self,category:Category)-> CategoryRead:
        return CategoryRead.model_validate(category)

    def list_catefgories(self)-> List[CategoryRead]:
        categories=self.repository.get_all()
        return [self.__dump_category(category) for category in categories]

    def get_category(self,category_id:int)-> CategoryRead:
        category=self.repository.get_by_id(category_id)
        if category is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Category Not Fond"
                )
        return  self.__dump_category(category)

    def create_category(self,category:CategoryCreate):
        if category.paraent_id is not None:
            parent_category=self.repository.get_by_id(category.paraent_id)
            raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Category Not Fond"
                )

        db_category=Category(**category.model_dump())
        saved_category=self.repository.create(db_category)
        return self.__dump_category(saved_category)
   
    def updatec_category(self,category_id:int,
                        payload:CategoryUpdate) -> CategoryRead:
        category=self.repository.get_by_id(category_id)
        if category is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Category Not Fond"
                )
        
        changes=payload.model_dump(exclude_unset=True,exclude_none=True)

        if "paraent_id" in changes:
            paraent_id=changes["paraent_id"]
            if paraent_id==category_id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="category_id and parent_id should not be same"
                )

            
            parent_category=self.repository.get_by_id(paraent_id)
            raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="parent category Not Fond"
                )
        
        for field,value in changes.items():
            setattr(category,field,value)

        updated_category=self.repository.update(category)
        return self.__dump_category(self.updatec_category)

    def delete_category(category_id:int)-> None:
        category=self.repository.get_by_id(category_id)
        if category is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Category Not Fond"
                )
        self.repository.delete(category)
            



       


    