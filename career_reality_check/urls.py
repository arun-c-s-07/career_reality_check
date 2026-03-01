"""
URL configuration for career_reality_check project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('careers.urls')),
]
