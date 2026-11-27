from datetime import timedelta
from decimal import Decimal

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .forms import ProdutoForm
from .models import Produto


class ProdutoNewViewTests(TestCase):
    url = reverse("produtos:produto_new")

    def dados_validos(self, **extra):
        dados = {
            "nome": "Kit de laboratório de Redes",
            "descricao": "Acesso ao laboratório virtual por 6 meses",
            "preco": "18.90",
            "validade": (timezone.localdate() + timedelta(days=180)).isoformat(),
        }
        dados.update(extra)
        return dados

    def test_get_exibe_formulario(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.context["form"], ProdutoForm)
        self.assertTemplateUsed(response, "base.html")

    def test_post_valido_grava_no_banco_e_redireciona(self):
        response = self.client.post(self.url, self.dados_validos())
        self.assertRedirects(response, reverse("produtos:produto_list"))
        produto = Produto.objects.get(nome="Kit de laboratório de Redes")
        self.assertEqual(produto.preco, Decimal("18.90"))

    def test_post_invalido_nao_grava(self):
        total_antes = Produto.objects.count()
        response = self.client.post(self.url, self.dados_validos(nome="", preco="0"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Produto.objects.count(), total_antes)
        self.assertIn("nome", response.context["form"].errors)
        self.assertIn("preco", response.context["form"].errors)

    def test_validade_no_passado_e_rejeitada(self):
        ontem = (timezone.localdate() - timedelta(days=1)).isoformat()
        response = self.client.post(self.url, self.dados_validos(validade=ontem))
        self.assertFalse(Produto.objects.filter(nome="Kit de laboratório de Redes").exists())
        self.assertIn("validade", response.context["form"].errors)
