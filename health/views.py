from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import HealthLog, Goals
from .serializers import HealthLogSerializer, GoalsSerializer

class HealthLogAPI(APIView):
    def get(self, request):
        logs = HealthLog.objects.all()
        data = [{"user": log.user.email, "weight": log.weight, "height": log.height} for log in logs]
        return Response(data)

class GoalsAPI(APIView):
    def get(self, request):
        goals = Goals.objects.all()
        data = [{"user": goal.user.email, "target_weight": goal.target_weight} for goal in goals]
        return Response(data)



# HealthLog CRUD
class HealthLogListCreateAPI(generics.ListCreateAPIView):
    queryset = HealthLog.objects.all()
    serializer_class = HealthLogSerializer

class HealthLogRetrieveUpdateDestroyAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = HealthLog.objects.all()
    serializer_class = HealthLogSerializer

# Goals CRUD
class GoalsListCreateAPI(generics.ListCreateAPIView):
    queryset = Goals.objects.all()
    serializer_class = GoalsSerializer

class GoalsRetrieveUpdateDestroyAPI(generics.RetrieveUpdateDestroyAPIView):
    queryset = Goals.objects.all()
    serializer_class = GoalsSerializer
