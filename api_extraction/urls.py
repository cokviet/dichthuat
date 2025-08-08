# api_extraction/urls.py

from django.urls import path,include
from . import views

urlpatterns = [
    path('translate/', views.translate_text, name='translate_text'),
]
