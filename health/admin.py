# health/admin.py

from django.contrib import admin
from .models import HealthLog, Goals

@admin.register(HealthLog)
class HealthLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'weight', 'height', 'bmi', 'date')

@admin.register(Goals)
class GoalsAdmin(admin.ModelAdmin):
    list_display = ('user', 'target_weight', 'target_bmi', 'deadline')
