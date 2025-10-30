from invoices.infrastructure.repositories import InvoiceRepository

class GetInvoiceUseCase:
    def __init__(self, repo: InvoiceRepository):
        self.repo = repo

    def execute(self, invoice_number):
        invoice = self.repo.get_by_number(invoice_number)
        if not invoice:
            raise ValueError("Invoice not found")
        return {
            "invoice_number": invoice.invoice_number,
            "client_name": invoice.client_name,
            "currency": invoice.currency,
            "total_amount": float(invoice.total_amount()),
            "amount_paid": float(invoice.total_paid),
            "remaining_balance": float(invoice.remaining_balance()),
            "status": invoice.status.value,
        }
