from django.contrib import admin
from django.urls import include, path
from django.views.generic import RedirectView

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="escola:aluno_list", permanent=False)),
    path("admin/", admin.site.urls),
    path("", include("escola.urls")),
    path("produtos/", include("produtos.urls")),
    path("api/", include("api.urls")),
]
