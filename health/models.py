
from django.conf import settings
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class HealthLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2)  # kg
    height = models.DecimalField(max_digits=5, decimal_places=2)  # sm
    bmi = models.DecimalField(max_digits=4, decimal_places=2, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.height and self.height > 0 and self.weight:
            bmi_value = self.weight / ((self.height / 100) ** 2)
            self.bmi = round(bmi_value, 2)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.email or self.user.username} - {self.date}"



class Goals(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    target_weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    target_bmi = models.FloatField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.email} Goals"
