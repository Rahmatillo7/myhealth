from django.contrib import admin
from .models import TransactionHistory

@admin.register(TransactionHistory)
class TransactionHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'status', 'created_at', 'description')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'description')
    ordering = ('-created_at',)
