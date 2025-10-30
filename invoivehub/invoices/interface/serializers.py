from rest_framework import serializers

class InvoiceItemSerializer(serializers.Serializer):
    description = serializers.CharField()
    quantity = serializers.IntegerField()
    unit_price = serializers.DecimalField(max_digits=12, decimal_places=2)

class InvoiceSerializer(serializers.Serializer):
    invoice_number = serializers.CharField()
    client_name = serializers.CharField()
    currency = serializers.CharField()
    tax_rate = serializers.DecimalField(max_digits=5, decimal_places=2)
    items = InvoiceItemSerializer(many=True)
