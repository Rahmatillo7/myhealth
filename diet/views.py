from rest_framework import generics, permissions
from .models import Meal
from .serializers import MealSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import DietPlan, Recipe

class DietPlanAPI(APIView):
    def get(self, request):
        plans = DietPlan.objects.all()
        data = [{"user": plan.user.email, "date": plan.date} for plan in plans]
        return Response(data)

class RecipeAPI(APIView):
    def get(self, request):
        recipes = Recipe.objects.all()
        data = [{"name": r.name, "calories": r.calories} for r in recipes]
        return Response(data)



class MealListCreateAPI(generics.ListCreateAPIView):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class MealDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Meal.objects.all()
    serializer_class = MealSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)