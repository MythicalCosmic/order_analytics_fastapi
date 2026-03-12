from pydantic import BaseModel, Field
from typing import List, Annotated
from decimal import Decimal
from .order_item import OrderItem


class Order(BaseModel):
    id: int
    items: List[OrderItem]
    price: Decimal
    description: str | None = None
    discount: Annotated[float, Field(ge=0, le=100, description="0-100 discount field")] = 0.0

    class Config:
        from_attributes = True