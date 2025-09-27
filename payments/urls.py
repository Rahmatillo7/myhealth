from django.urls import path
from .views import PaymentDeleteView, PaymentListView, PaymentUpdateView,PaymentListCreateAPI

urlpatterns = [
    path('payments/<int:pk>/delete/', PaymentDeleteView.as_view(), name='payment-delete'),
    path('payments/', PaymentListView.as_view(), name='payment-list'),
    path('payments/<int:pk>/', PaymentUpdateView.as_view(), name='payment-detail'),
    path('payments/posts/', PaymentListCreateAPI.as_view(), name='payment-update'),
]
