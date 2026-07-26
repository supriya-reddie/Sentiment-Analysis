"""
Root URL Configuration
Routes all traffic to the sentiment_app
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('sentiment_app.urls')),  # All routes handled by our app
]
