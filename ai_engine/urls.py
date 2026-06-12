from django.urls import path
from .views import generate_tasks, generate_sprints

urlpatterns = [
    path('generate-tasks/', generate_tasks),
    path('generate-sprints/', generate_sprints),
]