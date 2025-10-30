# payments/interface/serializers.py
from rest_framework import serializers

class PaymentSerializer(serializers.Serializer):
    invoice_number = serializers.CharField()
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
    currency = serializers.CharField()
