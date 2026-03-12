from pydantic import BaseModel
from decimal import Decimal


class OrderItem(BaseModel):
    product_id: int
    quantity: int
    price: Decimal