from django.db import models
from django.contrib.auth.models import User

class Device(models.Model):
    DEVICE_TYPES = [
        ('CAM', 'Camera'),
        ('SEN', 'Sensor'),
    ]

    name = models.CharField(max_length=100)
    device_type = models.CharField(max_length=3, choices=DEVICE_TYPES)
    location = models.CharField(max_length=100, blank=True, null=True)
    is_active = models.BooleanField(default=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='devices')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.device_type})"
