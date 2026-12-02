from app.Moudels.category.repository import CategoryRepository
from typing import List
from sqlalchemy.orm import Session
from app.Moudels.category.model import Category
from fastapi import HTTPException, status
from app.Moudels.category.schema import CategoryRead, CategoryCreate, CategoryUpdate

class CategoryService:
    def __init__(self, db: Session) -> None:
        self.repository = CategoryRepository(db)

    def _dump_category(self, category: Category) -> CategoryRead:
        return CategoryRead.model_validate(category)

    def list_categories(self) -> List[CategoryRead]:
        categories = self.repository.get_all()
        return [self._dump_category(category) for category in categories]

    def get_category(self, category_id: int) -> CategoryRead:
        category = self.repository.get_by_id(category_id)
        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        return self._dump_category(category)

    def create_category(self, category: CategoryCreate) -> CategoryRead:
        if category.parent_id is not None:
            parent_category = self.repository.get_by_id(category.parent_id)
            if parent_category is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Parent category not found"
                )

        db_category = Category(**category.model_dump())
        saved_category = self.repository.create(db_category)
        return self._dump_category(saved_category)

    def update_category(self, category_id: int, payload: CategoryUpdate) -> CategoryRead:
        category = self.repository.get_by_id(category_id)
        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )

        changes = payload.model_dump(exclude_unset=True, exclude_none=True)

        if "parent_id" in changes:
            parent_id = changes["parent_id"]
            if parent_id == category_id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Category cannot be its own parent"
                )

            parent_category = self.repository.get_by_id(parent_id)
            if parent_category is None:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Parent category not found"
                )

        for field, value in changes.items():
            setattr(category, field, value)

        updated_category = self.repository.update(category)
        return self._dump_category(updated_category)

    def delete_category(self, category_id: int) -> None:
        category = self.repository.get_by_id(category_id)
        if category is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found"
            )
        self.repository.delete(category)
