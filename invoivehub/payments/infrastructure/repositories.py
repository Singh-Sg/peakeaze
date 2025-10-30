from payments.infrastructure.models import PaymentModel
from payments.infrastructure.mappers import PaymentMapper
from django.core.exceptions import ObjectDoesNotExist

class PaymentRepository:
    def get_by_reference(self, reference):
        try:
            model = PaymentModel.objects.select_related("invoice").get(reference=reference)
            return PaymentMapper.to_domain(model)
        except ObjectDoesNotExist:
            return None

    def list_by_invoice(self, invoice_number):
        models = PaymentModel.objects.select_related("invoice").filter(invoice__invoice_number=invoice_number)
        return [PaymentMapper.to_domain(p) for p in models]

    def create(self, payment_model: PaymentModel):
        return payment_model

    def delete(self, reference):
        PaymentModel.objects.filter(reference=reference).delete()
            
    def list_all(self):
        models = PaymentModel.objects.select_related("invoice").all().order_by("-created_at")
        return [PaymentMapper.to_domain(p) for p in models]
