# invoices/infrastructure/repositories.py
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction
from .models import InvoiceModel, InvoiceItemModel
from .mappers import InvoiceMapper


class InvoiceRepository:
    def get_by_number(self, invoice_number):
        try:
            model = InvoiceModel.objects.prefetch_related("items").get(invoice_number=invoice_number)
            return InvoiceMapper.to_domain(model)
        except ObjectDoesNotExist:
            return None

    def save(self, invoice):
        invoice_model = InvoiceMapper.to_model(invoice)
        invoice_model.save()
        for item in invoice.items:
            InvoiceItemModel.objects.create(
                invoice=invoice_model,
                description=item.description,
                quantity=item.quantity,
                unit_price=item.unit_price
            )
        return invoice_model

    @transaction.atomic
    def update(self, invoice_domain):
        """
        Updates an invoice and its items in the database.
        Supports both InvoiceItem domain objects and dicts.
        """
        model = InvoiceModel.objects.get(invoice_number=invoice_domain.invoice_number)

        # --- Update main invoice fields ---
        model.client_name = invoice_domain.client_name
        model.currency = invoice_domain.currency
        model.tax_rate = invoice_domain.tax_rate

        # Preserve total_paid if present
        if hasattr(invoice_domain, "total_paid"):
            model.total_paid = invoice_domain.total_paid

        # Properly save enum values (avoid InvoiceStatus.ISSUED strings)
        if hasattr(invoice_domain, "status"):
            model.status = (
                invoice_domain.status.value
                if hasattr(invoice_domain.status, "value")
                else invoice_domain.status
            )

        model.save()

        # --- Update child items ---
        model.items.all().delete()

        invoice_item_objs = []
        for item in getattr(invoice_domain, "items", []):
            # Handle both dicts and InvoiceItem objects
            if isinstance(item, dict):
                description = item["description"]
                quantity = item["quantity"]
                unit_price = item["unit_price"]
            else:  # domain object
                description = item.description
                quantity = item.quantity
                unit_price = item.unit_price

            invoice_item_objs.append(
                InvoiceItemModel(
                    invoice=model,
                    description=description,
                    quantity=quantity,
                    unit_price=unit_price,
                )
            )

        InvoiceItemModel.objects.bulk_create(invoice_item_objs)
        return model

    def delete(self, invoice_number):
        InvoiceModel.objects.filter(invoice_number=invoice_number).delete()

    def list_all(self):
        models = InvoiceModel.objects.all().prefetch_related("items")
        return [InvoiceMapper.to_domain(m) for m in models]
