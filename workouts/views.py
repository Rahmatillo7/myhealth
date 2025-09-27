from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Workout, WorkoutPlan, Progress
from drf_yasg.utils import swagger_auto_schema
from .models import Category
from .serializers import CategorySerializer
from rest_framework import generics, permissions
from rest_framework.authentication import TokenAuthentication
from .models import Workout
from .serializers import WorkoutSerializer



class WorkoutDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Workout.objects.none()  # Swagger uchun bo‘sh queryset
        return Workout.objects.filter(user=self.request.user)


class ProgressAPI(APIView):
    permission_classes = [permissions.IsAuthenticated]
    @swagger_auto_schema(tags=["Workouts"])

    def get(self, request):
        progresses = Progress.objects.filter(user=request.user)
        data = [
            {"user": p.user.email, "workout": p.workout.name, "completed": p.completed}
            for p in progresses
        ]
        return Response(data)


class WorkoutListCreateAPI(generics.ListCreateAPIView):
    serializer_class = WorkoutSerializer
    permission_classes = [permissions.IsAuthenticated]
    @swagger_auto_schema(tags=["Workouts"])

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class WorkoutDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = WorkoutSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if getattr(self, 'swagger_fake_view', False):
            return Workout.objects.none()
        return Workout.objects.filter(user=self.request.user)


class WorkoutListView(generics.ListAPIView):
    serializer_class = WorkoutSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Workout.objects.filter(user=self.request.user)

    @swagger_auto_schema(tags=["Workouts"])
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)


class CategoryListCreateAPI(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class CategoryDetailAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.IsAuthenticated]
