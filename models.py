from decimal import Decimal
from pydantic import BaseModel


class Item(BaseModel):
    description: str
    quantity: Decimal
    unit_price: Decimal


class Invoice(BaseModel):
    vendor_name: str
    invoice_number: str
    date: str
    currency: str
    items: list[Item]
    tax: Decimal
    total: Decimal
    discount: Decimal = Decimal("0.00")

    def check_total(self) -> bool:
        subtotal = sum(item.quantity * item.unit_price for item in self.items)
        total_with_discount = subtotal - self.discount
        return total_with_discount + self.tax == self.total
