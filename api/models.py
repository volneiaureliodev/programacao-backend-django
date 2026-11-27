from django.db import models


class Usuario(models.Model):
    """Usuário exposto pela API (tabela "Usuários" da EA3)."""

    nome = models.CharField(max_length=100)
    email = models.EmailField("e-mail", unique=True)

    class Meta:
        ordering = ["id"]
        verbose_name = "usuário"
        verbose_name_plural = "usuários"

    def __str__(self):
        return f"{self.nome} <{self.email}>"
