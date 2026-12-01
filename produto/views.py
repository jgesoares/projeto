from django.shortcuts import render, redirect, get_object_or_404                    #render: abre uma página HTML e envia dados para ela, redirect: redireciona o usuário para outra rota
from .models import Produtos                                               
from django.contrib.auth.decorators import login_required                                   
from .forms import ProdutoForm, CorForm                                                   #ProdutoForm: utiliza o formulário que você criou em forms.py
from django.db.models.deletion import ProtectedError
from django.http import FileResponse, Http404
from django.db.models import Q

@login_required
def list_produto(request):
    produtos = Produtos.objects.filter(usuario=request.user)
    template_name = 'list_produto.html'
    context = {
        'produtos': produtos,
    }
    return render(request, template_name, context)

@login_required
def new_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES, usuario=request.user)
        if form.is_valid():
            result = form.save(commit=False)
            result.usuario = request.user                                                       #verifica se os dados são válidos
            result.save()
            return redirect('index')                                                  #redireciona para a rota chamada index
    else:
        form = ProdutoForm(usuario=request.user)

    template_name = 'form_produto.html'
    context = {
        'form': form,
    }
    return render(request, template_name, context)

@login_required
def update_produto(request, pk):
    produto = get_object_or_404(
        Produtos,
        pk=pk,
        usuario=request.user
    )                                         #busca um produto específico pelo seu identificador (pk)
    if request.method == 'POST':
      form = ProdutoForm(request.POST, request.FILES, instance=produto, usuario=request.user)                          #informa que o formulário deve atualizar aquele produto existente, em vez de criar outro
      if form.is_valid():
        form.save()
        return redirect('index')
    else:
        form = ProdutoForm(instance=produto, usuario=request.user)

    template_name = 'form_produto.html'
    context = {
        'form': form,
        'pk': pk,
    }
    return render(request, template_name, context)

@login_required
def delete_produto(request, pk):            
    produto = get_object_or_404(
        Produtos,
        pk=pk,
        usuario=request.user
    )                                         #Busca o produto pelo identificador
    if request.method == 'POST':
        try:
            produto.delete()
            return redirect('index')
        
        except ProtectedError:
            erro = 'Não é possível excluir. Existem movimentações vinculadas a este veículo.'

            return render(request, 'delete_produto.html', {
                'produto': produto,
                'erro':erro
            })
    template_name = 'delete_produto.html'
    context = {
        'produto': produto
    }

    return render(request, template_name, context)

@login_required
def new_cor(request):
    if request.method == 'POST':
        form = CorForm(request.POST)

        if form.is_valid():
            result = form.save(commit=False)
            result.usuario = request.user
            result.save()
            return redirect('produto:list_produto')
    else:
        form = CorForm()

    template_name = 'form_cor.html'
    context = {
        'form': form
    }
    return render(request, template_name, context)

@login_required
def imagem_produto(request, pk):                #cada usuario tem sua imagem
    produto = get_object_or_404(
        Produtos,
        pk=pk,
        usuario=request.user
    )
    if not produto.imagem:
        raise Http404("Imagem não encontrada.")

    try:
        return FileResponse(produto.imagem.open('rb'))
    except FileNotFoundError:
        raise Http404("Imagem não encontrada.")

@login_required
def list_produto(request):
    produtos = Produtos.objects.filter(usuario=request.user)
    pesquisa = request.GET.get('pesquisa', '')
    if pesquisa:
        produtos = produtos.filter(
            Q(marca__icontains=pesquisa) |
            Q(produto__icontains=pesquisa)
        )

    template_name = 'list_produto.html'

    context = {
        'produtos': produtos,
        'pesquisa': pesquisa
    }
    return render(request, template_name, context)