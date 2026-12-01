from django.db import models
from django.contrib.auth.models import User

class Cores(models.Model):
    usuario = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
    )                                                                  #classe cores: define um campo de texto curto, 'Cor': rótulo legível
    cor = models.CharField('Cor', max_length=200)

    def __str__(self):                                                                      #define como objeto será representado em texto
        return self.cor

class Produtos(models.Model):                                                               #cria modelo produtos. 'Apresenta os produtos cadstrados no estoque'
    usuario = models.ForeignKey(
        User,
        on_delete=models.PROTECT,
    )
    produto = models.CharField('Modelo do veículo', max_length=200)
    cor = models.ForeignKey(Cores, on_delete=models.PROTECT, verbose_name='Cor')            #verbose_name='Cor', define o rótulo apresentado para esse campo | #Django impede a exclusão da cor se estiver associada a algum produto, por causa de on_delete=models.PROTECT
    descricao = models.TextField('Descrição', blank=True)
    preco = models.FloatField('Preço', default=0)
    quantidade = models.IntegerField('Quantidade', default=0)
    criado = models.DateTimeField('Criado em', auto_now_add=True)                           #auto_now_add=True, registra a data e hora da criação do registro
    modificado = models.DateTimeField('Modificado em', auto_now=True)                       #auto_now=True, atualiza a data e hora quando o registro é salvo novamente
    marca = models.CharField('Marca', max_length=200, blank=True)
    cambio = models.CharField('Câmbio', max_length=50, blank=True)
    combustivel = models.CharField('Combustível', max_length=50, blank=True)
    imagem = models.ImageField('Imagem', upload_to='veiculo/', blank=True)
    ano = models.PositiveIntegerField('Ano', null=True, blank=True)

    def __str__(self):
        return self.produto
    
    def precoQuantidade(self):
        return self.preco * self.quantidade                                                 #calcula o valor do estoque, preço x quantidade
    
    class Meta:                                                                             #configurações adicionais para o modelo
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['-produto'] 