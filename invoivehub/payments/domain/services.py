class PaymentService:
    def validate_payment(self, payment, invoice):
        if payment.currency != invoice.currency:
            raise ValueError("Currency mismatch")

        if payment.amount <= 0:
            raise ValueError("Payment amount must be positive")

        if payment.amount > invoice.remaining_balance():
            raise ValueError("Payment exceeds remaining invoice balance")
