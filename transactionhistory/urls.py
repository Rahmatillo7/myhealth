from django.urls import path
from . import views

urlpatterns = [
    path('', views.TransactionHistoryListCreateAPIView.as_view(), name='transaction-list-create'),
    path('<int:pk>/', views.TransactionHistoryDetailAPIView.as_view(), name='transaction-detail'),
]
