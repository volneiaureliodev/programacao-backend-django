from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ProdutoForm
from .models import Produto


def produto_list(request):
    """Lista os produtos cadastrados."""
    produtos = Produto.objects.all()
    return render(request, "produtos/produto_list.html", {"produtos": produtos})


def produto_new(request):
    """Exibe o formulário de cadastro e grava o novo produto no banco de dados."""
    if request.method == "POST":
        form = ProdutoForm(request.POST)
        if form.is_valid():
            produto = form.save()
            messages.success(request, f"Produto “{produto.nome}” cadastrado com sucesso.")
            return redirect("produtos:produto_list")
    else:
        form = ProdutoForm()

    return render(request, "produtos/produto_form.html", {"form": form})
