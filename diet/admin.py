# diet/admin.py

from django.contrib import admin
from .models import Recipe, DietPlan, DietRecommendation

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('name', 'calories')

@admin.register(DietPlan)
class DietPlanAdmin(admin.ModelAdmin):
    list_display = ('user', 'date', 'recipe', 'meal_type')

@admin.register(DietRecommendation)
class DietRecommendationAdmin(admin.ModelAdmin):
    list_display = ('user', 'recommended_calories', 'recommended_protein', 'recommended_fat', 'recommended_carbs')
