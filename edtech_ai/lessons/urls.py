from django.urls import path
from .views import get_lessons

urlpatterns = [
    path("lessons/", get_lessons),
]
