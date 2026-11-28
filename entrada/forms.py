from django.forms import ModelForm
from django import forms
from .models import Entradas

class EntradaForm(ModelForm):
    class Meta:
        model = Entradas
        fields = ['produto', 'quantidade', 'preco']
        widgets = {
            'produto': forms.Select(
                attrs={
                'class':'form-control',
            }
        ),
        'quantidade': forms.NumberInput(
                        attrs={
                        'class':'form-control',
                    }
                ),

        'preco': forms.NumberInput(
                        attrs={
                        'class':'form-control',
                    }
                ),
        
    }