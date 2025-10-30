# invoices/infrastructure/mappers.py
from decimal import Decimal
from invoices.domain.models import Invoice, InvoiceItem, InvoiceStatus
from .models import InvoiceModel, InvoiceItemModel


class InvoiceMapper:
    @staticmethod
    def to_domain(invoice_model: InvoiceModel):
        """
        Convert Django ORM InvoiceModel to domain Invoice object.
        Handles inconsistent status strings like 'InvoiceStatus.ISSUED'.
        """
        items = [
            InvoiceItem(
                description=item.description,
                quantity=item.quantity,
                unit_price=Decimal(item.unit_price)
            )
            for item in invoice_model.items.all()
        ]

        # --- Clean up status string ---
        raw_status = str(invoice_model.status)

        # Handle weird DB values like "InvoiceStatus.ISSUED"
        if raw_status.startswith("InvoiceStatus."):
            raw_status = raw_status.split(".")[-1]

        # Normalize (ISSUED → Issued)
        raw_status = raw_status.replace("_", " ").capitalize()

        # Try to map to Enum safely
        try:
            status = InvoiceStatus(raw_status)
        except ValueError:
            status = InvoiceStatus.ISSUED  # default fallback

        return Invoice(
            invoice_number=invoice_model.invoice_number,
            client_name=invoice_model.client_name,
            currency=invoice_model.currency,
            items=items,
            tax_rate=Decimal(invoice_model.tax_rate),
            total_paid=Decimal(invoice_model.total_paid),
            status=status,
        )

    @staticmethod
    def to_model(invoice: Invoice):
        """
        Convert domain Invoice object to Django ORM InvoiceModel.
        Ensures correct enum string is saved.
        """
        return InvoiceModel(
            invoice_number=invoice.invoice_number,
            client_name=invoice.client_name,
            currency=invoice.currency,
            tax_rate=invoice.tax_rate,
            total_paid=invoice.total_paid,
            status=invoice.status.value if hasattr(invoice.status, "value") else invoice.status,
        )
