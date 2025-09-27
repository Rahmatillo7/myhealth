from rest_framework.views import APIView
from rest_framework.response import Response
from .models import UserProgress, WorkoutStats, DietStats
from rest_framework import generics, permissions
from .models import UserProgress
from .serializers import UserProgressSerializer
from drf_yasg.utils import swagger_auto_schema

class UserProgressAPI(APIView):
    @swagger_auto_schema(tags=["Workouts"])

    def get(self, request):
        progresses = UserProgress.objects.all()
        data = [{"user": p.user.email, "bmi": p.bmi, "weight": p.weight} for p in progresses]
        return Response(data)

class WorkoutStatsAPI(APIView):
    @swagger_auto_schema(tags=["Workouts"])

    def get(self, request):
        stats = WorkoutStats.objects.all()
        data = [{"workout": s.workout.name, "total_done": s.total_done} for s in stats]
        return Response(data)

class DietStatsAPI(APIView):
    @swagger_auto_schema(tags=["Workouts"])

    def get(self, request):
        stats = DietStats.objects.all()
        data = [{"diet_plan": s.diet_plan.id, "adherence": s.adherence_percentage} for s in stats]
        return Response(data)



class UserProgressListCreateAPI(generics.ListCreateAPIView):
    queryset = UserProgress.objects.all()
    serializer_class = UserProgressSerializer
    permission_classes = [permissions.IsAuthenticated]
    @swagger_auto_schema(tags=["Workouts"])

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class UserProgressDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProgress.objects.all()
    serializer_class = UserProgressSerializer
    permission_classes = [permissions.IsAuthenticated]
