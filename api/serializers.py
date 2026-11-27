from rest_framework import serializers

from .models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    """Converte objetos Usuario em JSON (e JSON em Usuario, no cadastro)."""

    class Meta:
        model = Usuario
        fields = ["nome", "email"]
