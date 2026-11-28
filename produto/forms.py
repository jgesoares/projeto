from django.forms import ModelForm
from .models import Produtos

class ProdutoForm(ModelForm):                       #cria um formulário chamado ProdutoForm e herda as funções de ModelForm
    class Meta:
        model = Produtos                            #informa de qual modelo o formulário será criado
        fields = ['produto', 'cor', 'descricao']    #define quais campos aparecerão no formulário