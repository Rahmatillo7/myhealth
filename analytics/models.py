from django.db import models
from workouts.models import Workout
from diet.models import DietPlan
from django.conf import settings


class UserProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    weight = models.FloatField(null=True, blank=True)
    bmi = models.FloatField(null=True, blank=True)
    calories_consumed = models.FloatField(null=True, blank=True)
    calories_burned = models.FloatField(null=True, blank=True)
    notes = models.TextField(blank=True)  # shu maydon bo'lishi kerak


    def __str__(self):
        return f"{self.user.email} - {self.date}"


class WorkoutStats(models.Model):
    workout = models.ForeignKey(Workout, on_delete=models.CASCADE, related_name='stats')
    total_done = models.PositiveIntegerField(default=0)
    average_duration = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.workout.name} Stats"


class DietStats(models.Model):
    diet_plan = models.ForeignKey(DietPlan, on_delete=models.CASCADE, related_name='stats')
    adherence_percentage = models.FloatField(default=0.0)

    def __str__(self):
        return f"{self.diet_plan.user.email} Diet Stats"
