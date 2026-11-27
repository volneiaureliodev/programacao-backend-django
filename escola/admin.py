from django.contrib import admin

from .models import Aluno, Curso


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "total_alunos")
    search_fields = ("titulo", "descricao")

    @admin.display(description="alunos matriculados")
    def total_alunos(self, obj):
        return obj.alunos.count()


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("nome", "sobrenome", "email", "lista_cursos")
    search_fields = ("nome", "sobrenome", "email")
    list_filter = ("cursos",)
    filter_horizontal = ("cursos",)

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("cursos")

    @admin.display(description="cursos")
    def lista_cursos(self, obj):
        return ", ".join(curso.titulo for curso in obj.cursos.all()) or "—"
