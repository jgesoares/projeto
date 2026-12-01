from django.forms import ModelForm
from .models import Produtos, Cores
from django import forms

class ProdutoForm(ModelForm):                       #cria um formulário chamado ProdutoForm e herda as funções de ModelForm
    def __init__(self, *args, usuario=None, **kwargs):          #retringe para o usuário
        super().__init__(*args, **kwargs)

        self.fields['cor'].queryset = Cores.objects.filter(usuario=usuario) if usuario is not None else Cores.objects.none()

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
        widgets = {
            'imagem':forms.FileInput()
        }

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