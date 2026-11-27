from django.test import TestCase
from django.urls import reverse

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
