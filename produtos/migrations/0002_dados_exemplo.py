"""
Cadastra 3 produtos de exemplo da instituição de ensino.

Roda automaticamente com `python manage.py migrate`. A validade representa o
prazo de acesso, da licença ou do voucher e é calculada a partir da data em que
a migração é executada, para estar sempre no futuro. Produtos já existentes com
o mesmo nome são mantidos, sem duplicar.
"""

from datetime import timedelta
from decimal import Decimal

from django.db import migrations
from django.utils import timezone

PRODUTOS = [
    (
        "Apostila digital: Django na prática",
        "Material de apoio do curso Programação Back-end, com acesso à plataforma.",
        "49.90",
        365,
    ),
    (
        "Voucher de certificação em Segurança da Informação",
        "Inscrição para o exame de certificação ao final do curso.",
        "299.00",
        180,
    ),
    (
        "Assinatura do laboratório virtual Mobile",
        "Acesso aos emuladores Android e iOS na nuvem para o curso Desenvolvimento Mobile.",
        "89.90",
        120,
    ),
]


def cadastrar_produtos(apps, schema_editor):
    Produto = apps.get_model("produtos", "Produto")
    hoje = timezone.localdate()
    for nome, descricao, preco, dias in PRODUTOS:
        Produto.objects.get_or_create(
            nome=nome,
            defaults={
                "descricao": descricao,
                "preco": Decimal(preco),
                "validade": hoje + timedelta(days=dias),
            },
        )


def remover_produtos(apps, schema_editor):
    Produto = apps.get_model("produtos", "Produto")
    Produto.objects.filter(nome__in=[nome for nome, *_ in PRODUTOS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("produtos", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(cadastrar_produtos, remover_produtos),
    ]
