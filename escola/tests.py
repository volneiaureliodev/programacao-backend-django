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


class DadosExemploTests(TestCase):
    """Os dados de exemplo são carregados pelas migrações (python manage.py migrate)."""

    def test_migracoes_cadastram_cursos_alunos_e_produtos(self):
        self.assertEqual(Curso.objects.count(), 6)
        self.assertEqual(Aluno.objects.count(), 6)
        self.assertEqual(Produto.objects.count(), 3)

    def test_aluno_de_exemplo_matriculado_em_varios_cursos(self):
        rafael = Aluno.objects.get(email="rafael.almeida@email.com")
        self.assertEqual(rafael.cursos.count(), 3)
