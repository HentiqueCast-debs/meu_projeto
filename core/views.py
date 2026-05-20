from django.shortcuts import render

# Create your views here.

from django.urls import path
from . import views

from django.http import HttpResponse


def home(request):
    return render(request, 'core/home.html')

def sobre(request):
    return render(request, 'core/sobre.html')
