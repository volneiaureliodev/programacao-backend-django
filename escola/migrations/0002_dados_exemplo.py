"""
Cadastra os dados de exemplo da escola: 6 cursos e 6 alunos.

Roda automaticamente com `python manage.py migrate`, para que o sistema já
abra com informações para avaliação. Registros já existentes (mesmo título ou
mesmo e-mail) são mantidos, sem duplicar.
"""

from django.db import migrations

CURSOS = [
    ("Análise e Desenvolvimento de Sistemas", "Curso tecnólogo voltado ao desenvolvimento de software."),
    ("Programação Back-end", "Desenvolvimento de aplicações web com Python e Django."),
    ("Banco de Dados", "Modelagem relacional e linguagem SQL."),
    ("Desenvolvimento Mobile", "Criação de aplicativos para Android e iOS."),
    ("Segurança da Informação", "Proteção de dados, redes e sistemas."),
    ("Engenharia de Software", "Processos, requisitos, testes e qualidade de software."),
]

ALUNOS = [
    ("Maria", "Oliveira", "maria.oliveira@email.com", ["Análise e Desenvolvimento de Sistemas", "Programação Back-end"]),
    ("Pedro", "Santos", "pedro.santos@email.com", ["Programação Back-end", "Banco de Dados"]),
    ("Juliana", "Lima", "juliana.lima@email.com", ["Análise e Desenvolvimento de Sistemas"]),
    ("Lucas", "Ferreira", "lucas.ferreira@email.com", ["Desenvolvimento Mobile", "Engenharia de Software"]),
    ("Beatriz", "Costa", "beatriz.costa@email.com", ["Segurança da Informação"]),
    (
        "Rafael",
        "Almeida",
        "rafael.almeida@email.com",
        ["Desenvolvimento Mobile", "Segurança da Informação", "Engenharia de Software"],
    ),
]


def cadastrar_exemplos(apps, schema_editor):
    Curso = apps.get_model("escola", "Curso")
    Aluno = apps.get_model("escola", "Aluno")

    cursos = {}
    for titulo, descricao in CURSOS:
        cursos[titulo], _ = Curso.objects.get_or_create(titulo=titulo, defaults={"descricao": descricao})

    for nome, sobrenome, email, titulos in ALUNOS:
        aluno, criado = Aluno.objects.get_or_create(
            email=email, defaults={"nome": nome, "sobrenome": sobrenome}
        )
        if criado:
            aluno.cursos.set(cursos[titulo] for titulo in titulos)


def remover_exemplos(apps, schema_editor):
    Curso = apps.get_model("escola", "Curso")
    Aluno = apps.get_model("escola", "Aluno")
    Aluno.objects.filter(email__in=[email for _, _, email, _ in ALUNOS]).delete()
    Curso.objects.filter(titulo__in=[titulo for titulo, _ in CURSOS]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("escola", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(cadastrar_exemplos, remover_exemplos),
    ]
