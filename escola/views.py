from django.shortcuts import render

from .models import Aluno, Curso


def aluno_list(request):
    """Lista os alunos cadastrados com os cursos em que estão matriculados."""
    alunos = Aluno.objects.prefetch_related("cursos")
    return render(request, "escola/aluno_list.html", {"alunos": alunos})


def curso_list(request):
    """Lista os cursos cadastrados com a quantidade de alunos matriculados."""
    cursos = Curso.objects.prefetch_related("alunos")
    return render(request, "escola/curso_list.html", {"cursos": cursos})
