from django.urls import path
from .views import hello

urlpatterns = [
    path('greetings/', hello),
    path('hello/', hello),
]