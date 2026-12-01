from django.shortcuts import render                                             #responsável por abrir uma página HTML e enviar uma mensagem para ela
from produto.models import Produtos
from entrada.models import Entradas
from saida.models import Saidas
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import CadastroForm
from django.contrib.auth import login
from django.db.models import Q

@login_required
def index(request):                                                             #cria função index
    produtos = Produtos.objects.filter(usuario=request.user)
    entradas = Entradas.objects.filter(produto__usuario=request.user)
    saidas = Saidas.objects.filter(produto__usuario=request.user)

    total_veiculos = sum(p.quantidade for p in produtos)
    total_entradas = sum(e.quantidade for e in entradas)                        #sum() soma as quantidades
    total_saidas = sum(s.quantidade for s in saidas)
    valor_estoque = sum(p.precoQuantidade() for p in produtos)

    pesquisa = request.GET.get('pesquisa', '')                                   #obtém o valor do parâmetro de pesquisa da URL
    if pesquisa:
        produtos = produtos.filter(
            Q(marca__icontains=pesquisa) | 
            Q(produto__icontains=pesquisa)
        )


    template_name = 'index.html'                                                #define qual arquivo HTML será exibido '...'
    context = {
        'mensagem': 'Bem vindo ao sistema de estoque de veículos',                          #dicionário em python, que envia informações para HTML, 'mensagem': pode ser usada no HTML
        'produtos': produtos,
        'total_veiculos': total_veiculos,
        'total_entradas': total_entradas,
        'total_saidas': total_saidas,
        'valor_estoque': valor_estoque,
        'pesquisa': pesquisa,
    }
    return render(request, template_name, context)                              #request: requisição recebida, template_name: o HTML que seá carregado, context: os dados que serão enviados ao HTML

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)

        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('index')
    else:
        form = CadastroForm()
    template_name = 'cadastro.html'
    context = {
        'form':form
    }
    return render(request, template_name, context)

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('index')
    else:
        form = CadastroForm()

    template_name = 'cadastro.html'
    context = {
        'form': form
    }
    return render(request, template_name, context)
