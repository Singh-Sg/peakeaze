# payments/application/get_all_payments.py
from payments.infrastructure.repositories import PaymentRepository

class GetAllPaymentsUseCase:
    def __init__(self, repo: PaymentRepository):
        self.repo = repo

    def execute(self):
        payments = self.repo.list_all()
        return [
            {
                "reference": p.reference,
                "invoice_number": p.invoice_number,
                "amount": float(p.amount),
                "currency": p.currency,
            }
            for p in payments
        ]
