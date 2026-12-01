from django.forms import ModelForm
from .models import Produtos, Cores
from django import forms

class ProdutoForm(ModelForm):                       #cria um formulário chamado ProdutoForm e herda as funções de ModelForm
    class Meta:
        model = Produtos                            #informa de qual modelo o formulário será criado
        fields = [
            'produto',
            'marca',
            'ano',
            'cor',
            'cambio',
            'combustivel', 
            'descricao',
            'imagem'
            ]    #define quais campos aparecerão no formulário

class CorForm(ModelForm):
    class Meta:
        model = Cores
        fields = ['cor']
        widgets = {
            'cor': forms.TextInput(attrs={
                'class': 'input',
                'placeholder': 'Ex.: Azul metálico'
            })
        }