"""Carrega os usuários da tabela do Passo 2 da EA3 (Carlos e João)."""

from django.db import migrations

USUARIOS_INICIAIS = [
    {"nome": "Carlos", "email": "carlos@email.com"},
    {"nome": "João", "email": "joao@email.com"},
]


def carregar_usuarios(apps, schema_editor):
    Usuario = apps.get_model("api", "Usuario")
    for dados in USUARIOS_INICIAIS:
        Usuario.objects.get_or_create(email=dados["email"], defaults={"nome": dados["nome"]})


def remover_usuarios(apps, schema_editor):
    Usuario = apps.get_model("api", "Usuario")
    Usuario.objects.filter(email__in=[u["email"] for u in USUARIOS_INICIAIS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("api", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(carregar_usuarios, remover_usuarios),
    ]
