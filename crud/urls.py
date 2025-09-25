from django.urls import path
from crud import views

app_name = "crud"

urlpatterns = [
    path("", views.listar_livros, name="listar_livros"),
    path("livro/<int:livro_id>/", views.detalhes_livro, name="detalhes_livro"),
    path("livro/<int:livro_id>/editar/", views.editar_livro, name="editar_livro"),
    path("livro/<int:livro_id>/deletar/", views.deletar_livro, name="deletar_livro"),
    path("livro/novo/", views.novo_livro, name="novo_livro"),
]
