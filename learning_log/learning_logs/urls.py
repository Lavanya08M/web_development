""" Defines URL patterns for learning_logs."""

from django.urls import path

app_name = "learning_logs"

urlpatterns = [
    # Home page
    path('', views.index, name='index'),
]