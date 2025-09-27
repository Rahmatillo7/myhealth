from rest_framework import serializers
from .models import HealthLog, Goals

class HealthLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HealthLog
        fields = ['id', 'user', 'weight', 'height', 'bmi', 'date', 'notes']

class GoalsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Goals
        fields = ['id', 'user', 'target_weight', 'target_bmi', 'deadline']
