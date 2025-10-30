# invoices/application/update_invoice.py
from django.db import transaction
from invoices.domain.models import InvoiceItem
from invoices.infrastructure.repositories import InvoiceRepository


class UpdateInvoiceUseCase:
    def __init__(self, invoice_repo: InvoiceRepository):
        self.invoice_repo = invoice_repo

    @transaction.atomic
    def execute(self, invoice_number: str, data: dict):
        """
        Updates an existing invoice and its items.
        - Updates client_name, currency, tax_rate, and items.
        - Recalculates totals and updates status.
        """
        invoice = self.invoice_repo.get_by_number(invoice_number)
        if not invoice:
            raise ValueError("Invoice not found")

        # Update main invoice fields
        invoice.client_name = data.get("client_name", invoice.client_name)
        invoice.currency = data.get("currency", invoice.currency)
        invoice.tax_rate = data.get("tax_rate", invoice.tax_rate)

        # Convert item dicts to InvoiceItem domain objects
        items_data = data.get("items", [])
        invoice.items = [InvoiceItem(**i) for i in items_data]

        # Recalculate totals and update status
        invoice.update_status()

        # Persist changes
        updated_model = self.invoice_repo.update(invoice)
        return updated_model
