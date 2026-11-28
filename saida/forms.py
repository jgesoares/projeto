from django import forms
from .models import Saidas

class SaidaForm(forms.ModelForm):
    quantidade = forms.ItegerField(min_value=1)         #tipo inteiro, valor minimio retirado = 1
    class Meta:
        model = Saidas
        fields = ['produto', 'preco', 'quantidade']