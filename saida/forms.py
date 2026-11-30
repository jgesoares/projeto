from django import forms
from .models import Saidas

class SaidaForm(forms.ModelForm):
    quantidade = forms.IntegerField(
            min_value=1,
            widget=forms.NumberInput(
            attrs={'class':'input'}
            )
    )   #tipo inteiro, valor minimio retirado = 1

    preco = forms.FloatField(
        min_value=0,
        widget=forms.NumberInput(
            attrs={'class': 'input'}
        )
    )   #nao deixa preços negativos

    class Meta:
        model = Saidas
        fields = ['produto', 'preco', 'quantidade']

        widgets = {
            #seleção dos produtos
            'produto': forms.Select(),
        }