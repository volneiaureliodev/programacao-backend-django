import json
from pathlib import Path

from django.conf import settings
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Usuario


class UsuarioApiTests(APITestCase):
    url = reverse("api:usuario_list")

    @classmethod
    def setUpTestData(cls):
        get_user_model().objects.create_user(username="volnei", password="senha-forte-123")

    def obter_token(self):
        response = self.client.post(
            reverse("api:token_obtain_pair"),
            {"username": "volnei", "password": "senha-forte-123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        return response.data["access"]

    def test_get_retorna_o_json_da_tabela(self):
        """A API devolve exatamente o JSON documentado em docs/usuarios.json."""
        esperado = json.loads((Path(settings.BASE_DIR) / "docs" / "usuarios.json").read_text(encoding="utf-8"))
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json(), esperado)

    def test_post_sem_token_e_bloqueado(self):
        response = self.client.post(self.url, {"nome": "Ana", "email": "ana@email.com"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(Usuario.objects.filter(email="ana@email.com").exists())

    def test_post_com_token_jwt_cadastra_usuario(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.obter_token()}")
        response = self.client.post(self.url, {"nome": "Ana", "email": "ana@email.com"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Usuario.objects.filter(email="ana@email.com").exists())

    def test_token_invalido_e_rejeitado(self):
        self.client.credentials(HTTP_AUTHORIZATION="Bearer token-falso")
        response = self.client.post(self.url, {"nome": "Ana", "email": "ana@email.com"}, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
