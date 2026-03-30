from django.urls import path
from .views.create_url_view import create_url

urlpatterns = [
    path('create', create_url, name='url-create'),
]