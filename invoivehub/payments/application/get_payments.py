from payments.infrastructure.repositories import PaymentRepository

class GetPaymentsUseCase:
    def __init__(self, repo: PaymentRepository):
        self.repo = repo

    def execute(self, invoice_number):
        payments = self.repo.list_by_invoice(invoice_number)
        return [
            {
                "reference": p.reference,
                "invoice_number": p.invoice_number,
                "amount": float(p.amount),
                "currency": p.currency
            }
            for p in payments
        ]
