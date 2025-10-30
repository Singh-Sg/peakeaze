from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import InvoiceSerializer
from invoices.infrastructure.repositories import InvoiceRepository
from invoices.application.create_invoice import CreateInvoiceUseCase
from invoices.application.delete_invoice import DeleteInvoiceUseCase
from invoices.application.get_invoice import GetInvoiceUseCase
from invoices.application.update_invoice import UpdateInvoiceUseCase
from invoices.application.get_all_invoices import GetAllInvoicesUseCase


class InvoiceView(APIView):
    def post(self, request):
        serializer = InvoiceSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        use_case = CreateInvoiceUseCase(InvoiceRepository())
        try:
            invoice = use_case.execute(serializer.validated_data)
            return Response({"invoice_id": invoice.id}, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request, invoice_number):
        use_case = GetInvoiceUseCase(InvoiceRepository())
        try:
            data = use_case.execute(invoice_number)
            return Response(data, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_404_NOT_FOUND)

    def put(self, request, invoice_number):
        use_case = UpdateInvoiceUseCase(InvoiceRepository())
        try:
            invoice = use_case.execute(invoice_number, request.data)
            return Response({"message": "Invoice updated"}, status=status.HTTP_200_OK)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, invoice_number):
        use_case = DeleteInvoiceUseCase(InvoiceRepository())
        try:
            use_case.execute(invoice_number)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

class InvoiceListView(APIView):
    def get(self, request):
        use_case = GetAllInvoicesUseCase(InvoiceRepository())
        invoices = use_case.execute()
        return Response(invoices, status=status.HTTP_200_OK)
