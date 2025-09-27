from .views import RegisterAPI, ProfileAPI
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import ProfileListCreateAPI,ProfileDetailAPI

app_name = "accounts"

urlpatterns = [
    path('register/', RegisterAPI.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profiles/', ProfileListCreateAPI.as_view(), name='profiles-list-create'),
    path('profiles/<int:pk>/', ProfileDetailAPI.as_view(), name='profile-detail'),
]
