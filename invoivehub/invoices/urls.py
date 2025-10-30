from django.urls import path
from .interface.views import InvoiceView, InvoiceListView

urlpatterns = [
    path('create/invoice/', InvoiceView.as_view(), name='create-invoice'),  # POST
    path("invoices/", InvoiceListView.as_view(), name="invoice-list"),
    path('<str:invoice_number>/', InvoiceView.as_view(), name='get-update-delete-invoice'),  # GET, PUT, DELETE
]
