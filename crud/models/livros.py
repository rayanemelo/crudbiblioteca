from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class Livro(models.Model):
    titulo = models.CharField("Título", max_length=200)
    autor = models.CharField("Autor", max_length=150)
    editora = models.CharField("Editora", max_length=150, blank=True)
    ano_publicacao = models.PositiveIntegerField(
        "Ano de publicação",
        blank=True,
        null=True,
        validators=[MinValueValidator(1400), MaxValueValidator(2100)],
    )
    paginas = models.PositiveIntegerField("Páginas", blank=True, null=True)
    resumo = models.TextField("Resumo", blank=True)

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
