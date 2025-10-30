from decimal import Decimal

class InvoiceService:
    def apply_payment(self, invoice, amount: Decimal):
        invoice.total_paid += amount
        invoice.update_status()
        return invoice

    def reverse_payment(self, invoice, amount: Decimal):
        invoice.total_paid -= amount
        if invoice.total_paid < 0:
            invoice.total_paid = Decimal("0.00")
        invoice.update_status()
        return invoice
