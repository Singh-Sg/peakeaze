from payments.infrastructure.models import PaymentModel
from invoices.infrastructure.repositories import InvoiceRepository
from invoices.domain.services import InvoiceService

class DeletePaymentUseCase:
    def __init__(self, invoice_repo: InvoiceRepository):
        self.invoice_repo = invoice_repo
        self.invoice_service = InvoiceService()

    def execute(self, reference):
        try:
            payment = PaymentModel.objects.select_related("invoice").get(reference=reference)
        except PaymentModel.DoesNotExist:
            raise ValueError("Payment not found")

        invoice = self.invoice_repo.get_by_number(payment.invoice.invoice_number)
        invoice = self.invoice_service.reverse_payment(invoice, payment.amount)
        self.invoice_repo.update(invoice)
        payment.delete()
