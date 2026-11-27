"""
Cadastra dados fictícios de exemplo: 3 cursos, 3 alunos e 3 produtos.

O comando pode ser executado várias vezes sem duplicar registros: cada item é
buscado pelo seu campo único (título, e-mail ou nome) e só é criado se ainda não
existir. Registros já cadastrados pelo usuário não são alterados.

Uso:
    python manage.py popular_exemplos
"""

from datetime import timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from escola.models import Aluno, Curso
from produtos.models import Produto

CURSOS = [
    {"titulo": "Desenvolvimento Mobile", "descricao": "Criação de aplicativos para Android e iOS."},
    {"titulo": "Segurança da Informação", "descricao": "Proteção de dados, redes e sistemas."},
    {"titulo": "Engenharia de Software", "descricao": "Processos, requisitos, testes e qualidade de software."},
]

ALUNOS = [
    {
        "nome": "Lucas",
        "sobrenome": "Ferreira",
        "email": "lucas.ferreira@email.com",
        "cursos": ["Desenvolvimento Mobile", "Engenharia de Software"],
    },
    {
        "nome": "Beatriz",
        "sobrenome": "Costa",
        "email": "beatriz.costa@email.com",
        "cursos": ["Segurança da Informação"],
    },
    {
        "nome": "Rafael",
        "sobrenome": "Almeida",
        "email": "rafael.almeida@email.com",
        "cursos": ["Desenvolvimento Mobile", "Segurança da Informação", "Engenharia de Software"],
    },
]

PRODUTOS = [
    {"nome": "Feijão carioca 1 kg", "descricao": "Feijão tipo 1, grãos selecionados", "preco": "8.79", "dias": 300},
    {"nome": "Azeite extra virgem 500 ml", "descricao": "Acidez máxima de 0,5%", "preco": "32.90", "dias": 540},
    {"nome": "Biscoito integral 200 g", "descricao": "Sem adição de açúcar", "preco": "4.59", "dias": 120},
]


class Command(BaseCommand):
    help = "Cadastra 3 cursos, 3 alunos e 3 produtos fictícios (sem duplicar registros)."

    @transaction.atomic
    def handle(self, *args, **options):
        criados = {"cursos": 0, "alunos": 0, "produtos": 0}

        cursos = {}
        for dados in CURSOS:
            curso, criado = Curso.objects.get_or_create(
                titulo=dados["titulo"], defaults={"descricao": dados["descricao"]}
            )
            cursos[curso.titulo] = curso
            criados["cursos"] += criado

        for dados in ALUNOS:
            aluno, criado = Aluno.objects.get_or_create(
                email=dados["email"],
                defaults={"nome": dados["nome"], "sobrenome": dados["sobrenome"]},
            )
            if criado:
                aluno.cursos.set(cursos[titulo] for titulo in dados["cursos"])
            criados["alunos"] += criado

        hoje = timezone.localdate()
        for dados in PRODUTOS:
            _, criado = Produto.objects.get_or_create(
                nome=dados["nome"],
                defaults={
                    "descricao": dados["descricao"],
                    "preco": Decimal(dados["preco"]),
                    "validade": hoje + timedelta(days=dados["dias"]),
                },
            )
            criados["produtos"] += criado

        self.stdout.write(
            self.style.SUCCESS(
                "Exemplos cadastrados: "
                f"{criados['cursos']} curso(s), {criados['alunos']} aluno(s) e {criados['produtos']} produto(s) novos."
            )
        )
