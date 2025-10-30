from django.urls import path
from .interface.views import PaymentView, PaymentListView, AllPaymentsView

urlpatterns = [
    path("all/payments/", AllPaymentsView.as_view(), name="get_all_payments"),
    path('create/payment/', PaymentView.as_view(), name='create-payment'),
    path('<str:reference>/', PaymentView.as_view(), name='update-delete-payment'),
    path('invoice/<str:invoice_number>/', PaymentListView.as_view(), name='list-payments'),
]
