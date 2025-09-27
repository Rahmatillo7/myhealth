from django.shortcuts import render
# Create your views here.
from rest_framework import generics, permissions
from .models import TransactionHistory
from .serializers import TransactionHistorySerializer

class TransactionHistoryListCreateAPI(generics.ListCreateAPIView):
    serializer_class = TransactionHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return TransactionHistory.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionHistoryDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TransactionHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return TransactionHistory.objects.filter(user=self.request.user)


from rest_framework import generics, permissions
from .models import TransactionHistory
from .serializers import TransactionHistorySerializer

class TransactionHistoryListCreateAPIView(generics.ListCreateAPIView):
    queryset = TransactionHistory.objects.all()
    serializer_class = TransactionHistorySerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TransactionHistoryDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = TransactionHistory.objects.all()
    serializer_class = TransactionHistorySerializer
    permission_classes = [permissions.IsAuthenticated]