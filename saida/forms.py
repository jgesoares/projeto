from django import forms
from .models import Saidas
from produto.models import Produtos

class SaidaForm(forms.ModelForm):
    def __init__(self, *args, usuario=None, **kwargs):
        super().__init__(*args, **kwargs)

        if usuario is not None:
            self.fields['produto'].queryset = Produtos.objects.filter(usuario=usuario)          #RESTRINGINDO
        else:
            self.fields['produto'].queryset = Produtos.objects.none()

    quantidade = forms.IntegerField(
            min_value=1,
            widget=forms.NumberInput(
            attrs={'class':'input'}
            )
    )   #tipo inteiro, valor minimio retirado = 1

    preco = forms.FloatField(
        min_value=0,
        widget=forms.TextInput(attrs={
        'class': 'input moeda',
        'placeholder': 'R$ 0,00',
        'inputmode': 'numeric'
    })
)   

    class Meta:
        model = Saidas
        fields = ['produto', 'preco', 'quantidade']

        widgets = {
            #seleção dos produtos
            'produto': forms.Select(),
        }