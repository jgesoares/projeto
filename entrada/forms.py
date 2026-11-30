from django.forms import ModelForm
from django import forms
from .models import Entradas

class EntradaForm(ModelForm):
    quantidade = forms.IntegerField(
        min_value=1,                                    #nao deixa quantidades negativas ou iguais a zero
        widget=forms.NumberInput(
            attrs={'class':'input'}
        )
    )

    
    preco = forms.FloatField(               #nao deixa preços negativos
        min_value=0,
        widget=forms.NumberInput(
            attrs={'class': 'input'}
        )
    )

    class Meta:
        model = Entradas                                     #model entrada
        fields = ['produto', 'quantidade', 'preco']          #campos
        widgets = {
            'produto': forms.Select(),                
    }