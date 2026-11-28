from django.db import models
from produto.models import Produtos


class Saidas(models.Model):
    produto = models.ForeignKey(
        Produtos,
        on_delete=models.PROTECT,
        verbose_name='Produto'
    )
    preco = models.FloatField('Preço', default=0)
    quantidade = models.PositiveIntegerField('Quantidade', default=1)
    criado = models.DateTimeField('Criado em', auto_now_add=True)
    modificado = models.DateTimeField('Modificado em', auto_now=True)