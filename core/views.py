from django.shortcuts import render                                             #responsável por abrir uma página HTML e enviar uma mensagem para ela
from produto.models import Produtos
from entrada.models import Entradas
from saida.models import Saidas
from django.contrib.auth.decorators import login_required

@login_required
def index(request):                                                             #cria função index
    produtos = Produtos.objects.all()
    entradas = Entradas.objects.all()                                           #lista
    saidas = Saidas.objects.all()

    total_veiculos = sum(p.quantidade for p in produtos)
    total_entradas = sum(e.quantidade for e in entradas)                        #sum() soma as quantidades
    total_saidas = sum(s.quantidade for s in saidas)
    valor_estoque = sum(p.precoQuantidade() for p in produtos)


    template_name = 'index.html'                                                #define qual arquivo HTML será exibido '...'
    context = {
        'mensagem': 'Bem vindo ao sistema de estoque de veículos',                          #dicionário em python, que envia informações para HTML, 'mensagem': pode ser usada no HTML
        'produtos': produtos,
        'total_veiculos': total_veiculos,
        'total_entradas': total_entradas,
        'total_saidas': total_saidas,
        'valor_estoque': valor_estoque,
    }
    return render(request, template_name, context)                              #request: requisição recebida, template_name: o HTML que seá carregado, context: os dados que serão enviados ao HTML
