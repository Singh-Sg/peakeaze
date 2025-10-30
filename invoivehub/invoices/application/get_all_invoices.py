from invoices.infrastructure.repositories import InvoiceRepository

class GetAllInvoicesUseCase:
    def __init__(self, invoice_repo: InvoiceRepository):
        self.invoice_repo = invoice_repo

    def execute(self):
        invoices = self.invoice_repo.list_all()
        return [self._to_dict(invoice) for invoice in invoices]

    def _to_dict(self, invoice):
        return {
            "invoice_number": invoice.invoice_number,
            "client_name": invoice.client_name,
            "total_amount": str(invoice.total_amount()),
            "remaining_amount": str(invoice.remaining_balance()),  # ✅ new field
            "currency": invoice.currency,
            "status": invoice.status.value if hasattr(invoice.status, "value") else invoice.status,
        }