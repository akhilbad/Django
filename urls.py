from django.urls import path
from . import views

urlpatterns = [
    path('', views.all_pizza, name='all_pizza'),
]
from django.shortcuts import render
