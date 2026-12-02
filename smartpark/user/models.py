from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class ProfileData(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    full_name = models.CharField(max_length=100)
    vehicle_number = models.CharField(max_length=100, null=True, blank=True)
