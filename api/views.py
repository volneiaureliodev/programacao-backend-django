from rest_framework import generics
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Usuario
from .serializers import UsuarioSerializer


class UsuarioListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/usuarios/  → lista os usuários em JSON (acesso público).
    POST /api/usuarios/  → cadastra um usuário (exige token JWT).
    """

    name = "Usuários"
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
