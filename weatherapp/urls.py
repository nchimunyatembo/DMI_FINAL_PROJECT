from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('weather/', views.weather, name='weather'),
    path('forecast/', views.forecast, name='forecast'),
    # Add more paths as needed, for example:
    # path('forecast/', views.forecast, name='forecast'),
]