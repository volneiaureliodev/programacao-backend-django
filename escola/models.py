from django.db import models


class Curso(models.Model):
    """Curso oferecido pela instituição."""

    titulo = models.CharField("título", max_length=150, unique=True)
    descricao = models.TextField("descrição", blank=True)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "curso"
        verbose_name_plural = "cursos"

    def __str__(self):
        return self.titulo


class Aluno(models.Model):
    """Aluno da instituição. Um aluno pode estar matriculado em muitos cursos."""

    nome = models.CharField(max_length=100)
    sobrenome = models.CharField(max_length=150)
    email = models.EmailField("e-mail", unique=True)
    cursos = models.ManyToManyField(
        Curso,
        related_name="alunos",
        blank=True,
        verbose_name="cursos matriculados",
    )

    class Meta:
        ordering = ["nome", "sobrenome"]
        verbose_name = "aluno"
        verbose_name_plural = "alunos"

    def __str__(self):
        return self.nome_completo

    @property
    def nome_completo(self):
        return f"{self.nome} {self.sobrenome}"
