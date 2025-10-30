from django.db import models
from invoices.infrastructure.models import InvoiceModel

class PaymentModel(models.Model):
    reference = models.CharField(max_length=50, unique=True)
    invoice = models.ForeignKey(InvoiceModel, on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.reference:
            last_payment = PaymentModel.objects.order_by('-id').first()
            next_number = 1 if not last_payment else last_payment.id + 1
            self.reference = f"PAY-{self.created_at.year if self.created_at else 2025}-{next_number:04d}"
        super().save(*args, **kwargs)
