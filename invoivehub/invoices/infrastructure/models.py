from django.db import models

class InvoiceModel(models.Model):
    invoice_number = models.CharField(max_length=50, unique=True)
    client_name = models.CharField(max_length=100)
    currency = models.CharField(max_length=10)
    tax_rate = models.DecimalField(max_digits=5, decimal_places=2)
    total_paid = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    status = models.CharField(max_length=50, default="Issued")

# invoices/infrastructure/models.py
class InvoiceItemModel(models.Model):
    invoice = models.ForeignKey(InvoiceModel, related_name="items", on_delete=models.CASCADE)
    description = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=12, decimal_places=2)

    @property
    def total(self):
        return self.quantity * self.unit_price
