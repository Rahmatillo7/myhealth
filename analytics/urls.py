
from . import views
from django.urls import path
from .views import UserProgressListCreateAPI, UserProgressDetailAPI
urlpatterns = [
    path('user-progress/', views.UserProgressAPI.as_view(), name='user_progress'),
    path('workout-stats/', views.WorkoutStatsAPI.as_view(), name='workout_stats'),
    path('diet-stats/', views.DietStatsAPI.as_view(), name='diet_stats'),
    path('progress/', UserProgressListCreateAPI.as_view(), name='user-progress-list-create'),
    path('progress/<int:pk>/', UserProgressDetailAPI.as_view(), name='user-progress-detail'),


]
