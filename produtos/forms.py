from django import forms
from django.utils import timezone

from .models import Produto


class ProdutoForm(forms.ModelForm):
    """Formulário de cadastro de produtos, gerado a partir do modelo Produto."""

    class Meta:
        model = Produto
        fields = ["nome", "descricao", "preco", "validade"]
        widgets = {
            "nome": forms.TextInput(attrs={"placeholder": "Ex.: Apostila digital de Banco de Dados"}),
            "descricao": forms.Textarea(attrs={"rows": 3}),
            "preco": forms.NumberInput(attrs={"step": "0.01", "min": "0.01"}),
            "validade": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault("class", "form-control")

    def clean_validade(self):
        validade = self.cleaned_data["validade"]
        if validade < timezone.localdate():
            raise forms.ValidationError("A validade não pode ser uma data no passado.")
        return validade
