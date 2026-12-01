from django.shortcuts import render, redirect                    #render: abre uma página HTML e envia dados para ela, redirect: redireciona o usuário para outra rota
from .models import Produtos                                               
from django.contrib.auth.decorators import login_required                                   
from .forms import ProdutoForm, CorForm                                                   #ProdutoForm: utiliza o formulário que você criou em forms.py
from django.db.models.deletion import ProtectedError

@login_required
def list_produto(request):
    produtos = Produtos.objects.all()
    template_name = 'list_produto.html'
    context = {
        'produtos': produtos,
    }
    return render(request, template_name, context)

@login_required
def new_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST, request.FILES)
        if form.is_valid():                                                       #verifica se os dados são válidos
            form.save()
            return redirect('index')                                                  #redireciona para a rota chamada index
    else:
        form = ProdutoForm()

    template_name = 'form_produto.html'
    context = {
        'form': form,
    }
    return render(request, template_name, context)

@login_required
def update_produto(request, pk):
    produto = Produtos.objects.get(pk=pk)                                         #busca um produto específico pelo seu identificador (pk)
    if request.method == 'POST':
      form = ProdutoForm(request.POST, request.FILES, instance=produto)                          #informa que o formulário deve atualizar aquele produto existente, em vez de criar outro
      if form.is_valid():
        form.save()
        return redirect('index')
    else:
        form = ProdutoForm(instance=produto)

    template_name = 'form_produto.html'
    context = {
        'form': form,
        'pk': pk,
    }
    return render(request, template_name, context)

@login_required
def delete_produto(request, pk):            
    produto = Produtos.objects.get(pk=pk)                                         #Busca o produto pelo identificador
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
            form.save()
            return redirect('produto:new_produto')
    else:
        form = CorForm()

    template_name = 'form_cor.html'
    context = {
        'form': form
    }
    return render(request, template_name, context)
