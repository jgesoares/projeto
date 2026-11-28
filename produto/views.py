from django.shortcuts import render, redirect                                     #render: abre uma página HTML e envia dados para ela, redirect: redireciona o usuário para outra rota
from .models import Produtos                                                      #Produtos: permite consultar, editar e excluir produtos
from .forms import ProdutoForm                                                    #ProdutoForm: utiliza o formulário que você criou em forms.py

def list_produto(request):
    produtos = Produtos.objects.all()
    template_name = 'list_produto.html'
    context = {
        'produtos': produtos,
    }
    return render(request, template_name, context)

def new_produto(request):
    if request.method == 'POST':
        form = ProdutoForm(request.POST)
        if form.is_valid():                                                       #verifica se os dados são válidos
            form.save()
        return redirect('index')                                                  #redireciona para a rota chamada index
    else:
        template_name = 'form_produto.html'
        context = {
            'form': ProdutoForm(),
        }
        return render(request, template_name, context)

def update_produto(request, pk):
    produto = Produtos.objects.get(pk=pk)                                         #busca um produto específico pelo seu identificador (pk)
    if request.method == 'POST':
      form = ProdutoForm(request.POST, instance=produto)                          #informa que o formulário deve atualizar aquele produto existente, em vez de criar outro
      if form.is_valid():
        form.save()
      return redirect('index')
    else:
        template_name = 'form_produto.html'
        context = {
            'form': ProdutoForm(instance=produto),
            'pk': pk,
        }
        return render(request, template_name, context)

def delete_produto(request, pk):            
    produto = Produtos.objects.get(pk=pk)                                         #Busca o produto pelo identificador
    produto.delete()
    return redirect('index')


