# health/urls.py
from django.urls import path
from .views import (
    HealthLogListCreateAPI, HealthLogRetrieveUpdateDestroyAPI,
    GoalsListCreateAPI, GoalsRetrieveUpdateDestroyAPI
)

urlpatterns = [
    # HealthLog
    path('logs/', HealthLogListCreateAPI.as_view(), name='healthlog_list_create'),
    path('logs/<int:pk>/', HealthLogRetrieveUpdateDestroyAPI.as_view(), name='healthlog_rud'),

    # Goals
    path('goals/', GoalsListCreateAPI.as_view(), name='goals_list_create'),
    path('goals/<int:pk>/', GoalsRetrieveUpdateDestroyAPI.as_view(), name='goals_rud'),
]
