from pydantic import BaseModel, field_validator
from typing import List
from datetime import datetime
from .product import Product


class Category(BaseModel):
    id: int
    name: str
    description: str | None = None
    color: List[str]
    products: List[Product] = []
    class Config:
        from_attributes = True
    created_at: datetime
    updated_at: datetime
    is_deleted: bool = False

    @field_validator('name')
    @classmethod
    def check_name(cls, v: str) -> str:
        if len(v) < 3:
            return ValueError("must be longer than 3 characters")
