from django.urls import path

from . import views

app_name = "escola"

urlpatterns = [
    path("alunos/", views.aluno_list, name="aluno_list"),
    path("cursos/", views.curso_list, name="curso_list"),
]
