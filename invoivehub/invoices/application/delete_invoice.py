from payments.infrastructure.models import PaymentModel
from invoices.infrastructure.repositories import InvoiceRepository

class DeleteInvoiceUseCase:
    def __init__(self, repo: InvoiceRepository):
        self.repo = repo

    def execute(self, invoice_number):
        if PaymentModel.objects.filter(invoice__invoice_number=invoice_number).exists():
            raise ValueError("Cannot delete invoice with payments")
        self.repo.delete(invoice_number)
