from sqlalchemy import String, Numeric, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from decimal import Decimal

from .base import Base


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    description: Mapped[str | None] = mapped_column(String(500))
    discount: Mapped[float] = mapped_column(Float, default=0.0)

    items: Mapped[list["OrderItem"]] = relationship(back_populates="order")
