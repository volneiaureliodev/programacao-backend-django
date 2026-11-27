from django.urls import path

from . import views

app_name = "produtos"

urlpatterns = [
    path("", views.produto_list, name="produto_list"),
    path("novo/", views.produto_new, name="produto_new"),
]
