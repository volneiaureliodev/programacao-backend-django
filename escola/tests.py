from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from produtos.models import Produto

from .models import Aluno, Curso


class EscolaTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.python = Curso.objects.create(titulo="Python", descricao="Introdução ao Python")
        cls.django = Curso.objects.create(titulo="Django", descricao="Desenvolvimento web")
        cls.aluno = Aluno.objects.create(nome="Ana", sobrenome="Souza", email="ana@email.com")
        cls.aluno.cursos.add(cls.python, cls.django)

    def test_aluno_pode_ter_muitos_cursos(self):
        self.assertEqual(self.aluno.cursos.count(), 2)
        self.assertIn(self.aluno, self.python.alunos.all())

    def test_lista_de_alunos(self):
        response = self.client.get(reverse("escola:aluno_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "ana@email.com")
        self.assertContains(response, "Django")

    def test_lista_de_cursos(self):
        response = self.client.get(reverse("escola:curso_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Python")
        self.assertContains(response, "1 aluno matriculado")


class PopularExemplosCommandTests(TestCase):
    def test_cadastra_exemplos_sem_duplicar(self):
        call_command("popular_exemplos", stdout=StringIO())
        call_command("popular_exemplos", stdout=StringIO())  # segunda execução não duplica

        self.assertEqual(Curso.objects.count(), 3)
        self.assertEqual(Aluno.objects.count(), 3)
        self.assertEqual(Produto.objects.count(), 3)
        rafael = Aluno.objects.get(email="rafael.almeida@email.com")
        self.assertEqual(rafael.cursos.count(), 3)
