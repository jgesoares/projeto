from django.shortcuts import render, redirect, get_object_or_404
from .models import Entradas
from .forms import EntradaForm
from django.contrib.auth.decorators import login_required 
from django.db.models import Q                                 

@login_required
def list_entrada(request):
    entradas = Entradas.objects.filter(produto__usuario=request.user)
    pesquisa = request.GET.get('pesquisa', '')                                   #obtém o valor do parâmetro de pesquisa da URL
    if pesquisa:
        entradas = entradas.filter(
            Q(produto__marca__icontains=pesquisa) | 
            Q(produto__produto__icontains=pesquisa)
        )
    template_name = 'list_entrada.html'
    context = {'entradas': entradas, 'pesquisa': pesquisa}
    return render(request, template_name, context)

@login_required
def new_entrada(request):
    if request.method == 'POST':
        form = EntradaForm(request.POST, usuario=request.user)
        if form.is_valid():
            result = form.save(commit=False)
            result.produto.quantidade = result.produto.quantidade + result.quantidade
            result.produto.preco = result.preco
            result.produto.save()
            result.save()
            return redirect('entrada:list_entrada')
    else:
        form = EntradaForm(usuario=request.user)
    template_name = 'form_entrada.html'
    context = {'form': form}
    return render(request, template_name, context)

@login_required    
def update_entrada(request, pk):
    entrada = get_object_or_404(
    Entradas,
    pk=pk,
    produto__usuario=request.user
    )                                                  #busca a entrada para ser editada
    produto_anterior = entrada.produto
    quantidade_anterior = entrada.quantidade            #guardadar o produto e a quantidade

    if request.method == 'POST':
        form = EntradaForm(request.POST, instance=entrada, usuario=request.user)          #preenchendo o form com as novas entradas
        if form.is_valid():
            result = form.save(commit=False)                    #objeto sem salvar

            if produto_anterior.pk == result.produto.pk:        #verifica se o produto é o mesmo
                quantidade = result.produto.quantidade - quantidade_anterior + result.quantidade        #retira a quantidade antiga e acrescenta a nova

                if quantidade < 0:      #impede que o estoque negative
                    form.add_error('quantidade', 'Estoque insuficiente.')

                else:
                    result.produto.quantidade = quantidade          #atualiza e salva a entrada
                    result.produto.save()
                    result.save()
                    return redirect('entrada:list_entrada')
            else:
                if produto_anterior.quantidade < quantidade_anterior:                       #verifica produto anterior
                    form.add_error('produto', 'Estoque insuficiênte no produto anterior.')
                else:
                    produto_anterior.quantidade -= quantidade_anterior                      #retira qtd produto anterior
                    produto_anterior.save()

                    result.produto.quantidade += result.quantidade                          #acrescenta ao novo produto
                    result.produto.save()
                    result.save()
                    return redirect('entrada:list_entrada')
    else:
        form = EntradaForm(instance=entrada, usuario=request.user)

    template_name = 'form_entrada.html'                                       #rederizando
    context = {'form': form}
    return render(request, template_name, context)

@login_required
def delete_entrada(request, pk):
    entrada = get_object_or_404(
    Entradas,
    pk=pk,
    produto__usuario=request.user
    )                                       #identificando a entrada

    if request.method == 'POST':
        if entrada.produto.quantidade < entrada.quantidade: #verifica estoque suficiente
            erro = 'Não é possível excluir. Estoque insuficiente.'

            return render(request, 'delete_entrada.html', {
                'entrada': entrada,
                'erro': erro
            })
        entrada.produto.quantidade -= entrada.quantidade            #retira do estoque a qtd da entrada
        entrada.produto.save()
        entrada.delete()
        return redirect('entrada:list_entrada')

    template_name = 'delete_entrada.html'
    context = {'entrada': entrada}
    return render(request, template_name, context)