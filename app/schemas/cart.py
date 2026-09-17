from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field, computed_field

from app.schemas.product import ProductOut


class CartItemAdd(BaseModel):
    product_id: int
    quantity: int = Field(default=1, ge=1)


class CartItemUpdate(BaseModel):
    quantity: int = Field(..., ge=1)


class CartItemOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    cart_id: int
    product_id: int
    quantity: int
    product: Optional[ProductOut] = None

    @computed_field
    @property
    def item_total(self) -> Decimal:
        if self.product and self.product.price is not None:
            return self.product.price * self.quantity
        return Decimal("0.00")


class CartOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    items: list[CartItemOut] = []

    @computed_field
    @property
    def total(self) -> Decimal:
        return sum((item.item_total for item in self.items), start=Decimal("0.00"))
