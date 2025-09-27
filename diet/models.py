from django.db import models
from django.conf import settings

MEAL_CHOICES = (
    ('breakfast', 'Breakfast'),
    ('lunch', 'Lunch'),
    ('dinner', 'Dinner'),
    ('snack', 'Snack'),
)

class Recipe(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    ingredients = models.TextField()
    calories = models.FloatField()
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)

    def __str__(self):
        return self.name

class Meal(models.Model):
    MEAL_TYPES = (
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='meals')
    date = models.DateField(auto_now_add=True)
    meal_type = models.CharField(max_length=20, choices=MEAL_TYPES)
    description = models.TextField()
    calories = models.FloatField()

    def __str__(self):
        return f"{self.user.username} - {self.meal_type} on {self.date}"

class DietPlan(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField()
    recipe = models.ForeignKey(Recipe, on_delete=models.CASCADE, related_name='diet_plans')
    meal_type = models.CharField(max_length=20, choices=MEAL_CHOICES)

    def __str__(self):
        return f"{self.user.email} - {self.date} - {self.meal_type}"


class DietRecommendation(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    recommended_calories = models.FloatField()
    recommended_protein = models.FloatField()
    recommended_fat = models.FloatField()
    recommended_carbs = models.FloatField()

    def __str__(self):
        return f"{self.user.email} Recommendation"
