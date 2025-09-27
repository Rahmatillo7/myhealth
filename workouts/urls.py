from django.urls import path
from . import views
from .views import WorkoutListCreateAPI, WorkoutDetailAPI
from .views import CategoryListCreateAPI, CategoryDetailAPI

urlpatterns = [
    path('progress/', views.ProgressAPI.as_view(), name='progress'),
    path('workouts/', WorkoutListCreateAPI.as_view(), name='workout-list-create'),
    path('workouts/<int:pk>/', WorkoutDetailAPI.as_view(), name='workout-detail'),
    path('categories/', CategoryListCreateAPI.as_view(), name='category-list-create'),
    path('categories/<int:pk>/', CategoryDetailAPI.as_view(), name='category-detail'),

]
