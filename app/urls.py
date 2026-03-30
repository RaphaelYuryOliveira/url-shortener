from django.urls import path
from .views.create_url_view import create_url
from .views.url_redirect_view import url_redirect

urlpatterns = [
    path('create', create_url, name='url-create'),
    path('<str:short_code>', url_redirect, name="url-redirect")
]