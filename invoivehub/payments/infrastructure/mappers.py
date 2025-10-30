from decimal import Decimal
from payments.domain.models import Payment
from .models import PaymentModel

class PaymentMapper:
    @staticmethod
    def to_domain(payment_model: PaymentModel):
        return Payment(
            reference=payment_model.reference,
            invoice_number=payment_model.invoice.invoice_number,
            amount=Decimal(payment_model.amount),
            currency=payment_model.currency,
        )
