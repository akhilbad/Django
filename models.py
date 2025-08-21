from django.db import models
from django.utils import timezone
# Create your models here.
class Pizza(models.Model):
    PIZZA_TYPE_CHOICE = [
        ('VE', 'Vegetarian'),
        ('NV', 'Non-Vegetarian'),
        ('VG', 'Vegan'),
    ]
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='pizza_images/')
    description = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)
    type = models.CharField(max_length=2, choices=PIZZA_TYPE_CHOICE)

    def __str__(self):
        return self.name
