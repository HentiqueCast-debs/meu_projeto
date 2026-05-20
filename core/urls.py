from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
]

urlpatterns = [

    path('home/', views.home),
    path('sobre/', views.sobre),
]
