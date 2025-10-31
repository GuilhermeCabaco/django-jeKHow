from django.urls import path
from . import views

urlpatterns = [
    path("", views.list_clients, name="list_clients"),
    path("add/", views.add_client, name="add_client"),
]
