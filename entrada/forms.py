from django.forms import ModelForm
from django import forms
from .models import Entradas
from produto.models import Produtos


class EntradaForm(ModelForm):

    def __init__(self, *args, usuario=None, **kwargs):                  #restringe
        super().__init__(*args, **kwargs)

        if usuario is not None:
            self.fields['produto'].queryset = Produtos.objects.filter(usuario=usuario)
        else:
            self.fields['produto'].queryset = Produtos.objects.none()

    quantidade = forms.IntegerField(
        min_value=1,
        widget=forms.NumberInput(attrs={'class': 'input'})
    )

    preco = forms.FloatField(
        min_value=0,
        widget=forms.TextInput(attrs={
            'class': 'input moeda',
            'placeholder': 'R$ 0,00',
            'inputmode': 'numeric'
        })
    )

    class Meta:
        model = Entradas
        fields = ['produto', 'quantidade', 'preco']

        widgets = {
            'produto': forms.Select()
        }