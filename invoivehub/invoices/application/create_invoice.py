from invoices.domain.models import Invoice, InvoiceItem
from invoices.infrastructure.repositories import InvoiceRepository

class CreateInvoiceUseCase:
    def __init__(self, repo: InvoiceRepository):
        self.repo = repo

    def execute(self, data):
        if self.repo.get_by_number(data["invoice_number"]):
            raise ValueError("Duplicate invoice number not allowed")

        items = [InvoiceItem(**i) for i in data.pop("items")]
        invoice = Invoice(**data, items=items)
        invoice.update_status()
        return self.repo.save(invoice)
