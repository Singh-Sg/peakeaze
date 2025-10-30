from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import PaymentSerializer
from payments.infrastructure.repositories import PaymentRepository
from invoices.infrastructure.repositories import InvoiceRepository
from payments.application.create_payment import CreatePaymentUseCase
from payments.application.update_payment import UpdatePaymentUseCase
from payments.application.delete_payment import DeletePaymentUseCase
from payments.application.get_payments import GetPaymentsUseCase

class PaymentView(APIView):
    def post(self, request):
        serializer = PaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        use_case = CreatePaymentUseCase(InvoiceRepository())
        try:
            payment = use_case.execute(serializer.validated_data)
            return Response({"payment_id": payment.id}, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, reference):
        use_case = UpdatePaymentUseCase(InvoiceRepository())
        try:
            payment = use_case.execute(reference, request.data)
            return Response({"message": "Payment updated", "id": payment.id}, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, reference):
        use_case = DeletePaymentUseCase(InvoiceRepository())
        try:
            use_case.execute(reference)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class PaymentListView(APIView):
    def get(self, request, invoice_number):
        use_case = GetPaymentsUseCase(PaymentRepository())
        payments = use_case.execute(invoice_number)
        return Response(payments, status=status.HTTP_200_OK)
    
from payments.application.get_all_payments import GetAllPaymentsUseCase

class AllPaymentsView(APIView):
    def get(self, request):
        use_case = GetAllPaymentsUseCase(PaymentRepository())
        payments = use_case.execute()
        return Response(payments, status=status.HTTP_200_OK)
