from decimal import Decimal
from payments.infrastructure.models import PaymentModel
from invoices.infrastructure.repositories import InvoiceRepository
from invoices.domain.services import InvoiceService

class UpdatePaymentUseCase:
    def __init__(self, invoice_repo: InvoiceRepository):
        self.invoice_repo = invoice_repo
        self.invoice_service = InvoiceService()

    def execute(self, reference, data):
        try:
            payment = PaymentModel.objects.select_related("invoice").get(reference=reference)
        except PaymentModel.DoesNotExist:
            raise ValueError("Payment not found")

        invoice = self.invoice_repo.get_by_number(payment.invoice.invoice_number)

        # Reverse old amount
        invoice = self.invoice_service.reverse_payment(invoice, payment.amount)

        # Apply new payment
        new_amount = Decimal(data.get("amount", payment.amount))
        if new_amount <= 0:
            raise ValueError("Invalid payment amount")

        invoice = self.invoice_service.apply_payment(invoice, new_amount)
        self.invoice_repo.update(invoice)

        # Update payment record
        payment.amount = new_amount
        payment.currency = data.get("currency", payment.currency)
        payment.save()
        return payment
