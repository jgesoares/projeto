from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CadastroForm(UserCreationForm):
    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2'
        ]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for campo in self.fields.values():
            campo.widget.attrs['class'] = 'input'
            campo.help_text = ''
        campos = {
    'first_name': ('Nome', 'Digite seu nome'),
    'last_name': ('Sobrenome', 'Digite seu sobrenome'),
    'username': ('Usuário', 'Digite seu usuário'),
    'email': ('E-mail', 'Digite seu e-mail'),
    'password1': ('Senha', 'Digite sua senha'),
    'password2': ('Confirmar senha', 'Confirme sua senha')
        }

        for nome, (label, placeholder) in campos.items():
            self.fields[nome].label = label
            self.fields[nome].widget.attrs['placeholder'] = placeholder