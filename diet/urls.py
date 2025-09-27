# diet/urls.py
from django.urls import path
from . import views
from .views import MealListCreateAPI, MealDetailAPI

urlpatterns = [
    path('plans/', views.DietPlanAPI.as_view(), name='diet_plans'),
    path('recipes/', views.RecipeAPI.as_view(), name='recipes'),
    path('meals/', MealListCreateAPI.as_view(), name='meal-list-create'),
    path('meals/<int:pk>/', MealDetailAPI.as_view(), name='meal-detail'),
]
