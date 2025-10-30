from dataclasses import dataclass
from decimal import Decimal

@dataclass
class Payment:
    reference: str
    invoice_number: str
    amount: Decimal
    currency: str
