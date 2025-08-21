from django.shortcuts import render
from django.urls import path

from DjangoProject.pizza.models import Pizza
from . import views

# Create your views here.
def all_pizzas(request):
    pizzas = Pizza.objects.all()
    return render(request, 'pizza/all_pizzas.html', {'pizzas': pizzas})

urlpatterns = [
    path('', views.all_pizzas, name='all_pizzas'),
]