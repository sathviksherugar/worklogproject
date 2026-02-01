from django.urls import path
from .views import dashboard, add_log

urlpatterns = [
    path('', dashboard, name='dashboard'),
    path('add/', add_log, name='add_log'),
]
