# payments/application/create_payment.py
from decimal import Decimal
from invoices.infrastructure.repositories import InvoiceRepository
from invoices.domain.services import InvoiceService
from payments.domain.services import PaymentService
from payments.infrastructure.models import PaymentModel
from payments.infrastructure.repositories import PaymentRepository


class CreatePaymentUseCase:
    def __init__(self, invoice_repo: InvoiceRepository):
        self.invoice_repo = invoice_repo
        self.invoice_service = InvoiceService()
        self.payment_service = PaymentService()
        self.payment_repo = PaymentRepository()

    def execute(self, data):
        invoice = self.invoice_repo.get_by_number(data["invoice_number"])
        if not invoice:
            raise ValueError("Invoice does not exist")

        payment_amount = Decimal(data["amount"])
        payment_currency = data["currency"]

        # Dummy reference until saved (for validation only)
        temp_payment = type("P", (), {
            "reference": "",
            "invoice_number": data["invoice_number"],
            "amount": payment_amount,
            "currency": payment_currency
        })
        self.payment_service.validate_payment(temp_payment, invoice)

        invoice = self.invoice_service.apply_payment(invoice, payment_amount)
        self.invoice_repo.update(invoice)

        payment = PaymentModel.objects.create(
            invoice_id=PaymentModel._meta.get_field('invoice').related_model.objects.get(
                invoice_number=data["invoice_number"]
            ).id,
            amount=payment_amount,
            currency=payment_currency
        )
        return payment
