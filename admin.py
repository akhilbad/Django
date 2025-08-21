from django.contrib import admin
from .models import Pizza

# Register your models here.
admin.site.register(Pizza)
from django.urls import path, include

def __str__(self):
    return self.name