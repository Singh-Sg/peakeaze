from dataclasses import dataclass
from decimal import Decimal
from enum import Enum
from typing import List

class InvoiceStatus(Enum):
    ISSUED = "Issued"
    PARTIALLY_PAID = "Partially Paid"
    PAID = "Paid"

@dataclass
class InvoiceItem:
    description: str
    quantity: int
    unit_price: Decimal

    def total(self):
        return self.quantity * self.unit_price

@dataclass
class Invoice:
    invoice_number: str
    client_name: str
    currency: str
    items: List[InvoiceItem]
    tax_rate: Decimal
    total_paid: Decimal = Decimal("0.00")
    status: InvoiceStatus = InvoiceStatus.ISSUED

    def total_amount(self):
        subtotal = sum(item.total() for item in self.items)
        return subtotal + (subtotal * self.tax_rate / 100)

    def remaining_balance(self):
        return self.total_amount() - self.total_paid

    def update_status(self):
        if self.total_paid == 0:
            self.status = InvoiceStatus.ISSUED
        elif self.total_paid < self.total_amount():
            self.status = InvoiceStatus.PARTIALLY_PAID
        else:
            self.status = InvoiceStatus.PAID

    def remaining_balance(self):
        return self.total_amount() - self.total_paid

