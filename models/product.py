from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import List
from decimal import Decimal


class Product(BaseModel):
    id: int
    name: str
    description: str | None = None
    colors: List[str]
    price: Decimal
    user_id: int
    status: str
    created_at: datetime
    updated_at: datetime
    is_deleted: bool = False

    @field_validator('status')
    @classmethod
    def check_status(cls, v: str) -> str:
        v = v.upper()
        allowed_status = ['PREPARING', 'READY', 'COMPLETED']
        if v not in allowed_status:
            raise ValueError(f"Allowed statuses: {', '.join(allowed_status)}")
        return v