from django.contrib import admin
from django.urls import path, include
from dashboard.views import dashboard
from dashboard.views import *

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/tasks/', include('tasks.urls')),

    # JWT Authentication
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('dashboard/',dashboard),

     path('', home),

    path('dashboard/', dashboard),

    path('projects/', projects),

    path('tasks/', tasks),

    path('teams/', teams),

    path('ai/', ai),

    path('login/', login_page),

    path('register/', register_page),

    path('api/tasks/', include('tasks.urls')),

    path('dashboard/', dashboard, name='dashboard'),

    path('api/ai/', include('ai_engine.urls')),

    path('api/projects/', include('projects.urls')),
]