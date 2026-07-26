"""
urls.py — URL routes for the Sentiment App

Routes:
  /               → index view (main page)
  /clear/         → clear history
  /api/analyze/   → AJAX endpoint for live analysis
"""

from django.urls import path
from . import views

urlpatterns = [
    path('',               views.index,       name='index'),
    path('clear/',         views.clear_history, name='clear_history'),
    path('api/analyze/',   views.api_analyze, name='api_analyze'),
]
