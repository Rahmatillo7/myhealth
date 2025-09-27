# analytics/admin.py

from django.contrib import admin
from .models import UserProgress, WorkoutStats, DietStats

@admin.register(UserProgress)
class UserProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'weight', 'bmi', 'calories_consumed', 'calories_burned')

@admin.register(WorkoutStats)
class WorkoutStatsAdmin(admin.ModelAdmin):
    list_display = ('workout', 'total_done', 'average_duration')

@admin.register(DietStats)
class DietStatsAdmin(admin.ModelAdmin):
    list_display = ('diet_plan', 'adherence_percentage')
