from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Saidas
from .forms import SaidaForm
from django.db.models import Q


@login_required
def list_saida(request):
    saidas = Saidas.objects.filter(produto__usuario=request.user)

    pesquisa = request.GET.get('pesquisa', '')                                   #obtém o valor do parâmetro de pesquisa da URL
    if pesquisa:
        saidas = saidas.filter(
            Q(produto__marca__icontains=pesquisa) | 
            Q(produto__produto__icontains=pesquisa)
        )

    template_name = 'list_saida.html'
    context = {'saidas': saidas, 'pesquisa': pesquisa}

    return render(request, template_name, context)


@login_required
def new_saida(request):
    if request.method == 'POST':
        form = SaidaForm(request.POST, usuario=request.user)
        if form.is_valid():
            result = form.save(commit=False)
            
            if result.quantidade > result.produto.quantidade:                       #verifica se existe estoque suficiente
                form.add_error(
                    'quantidade',
                    'Estoque insuficiente.'
                )
            else:
                result.produto.quantidade = result.produto.quantidade - result.quantidade           #desconta a quantidade do estoque
                result.produto.save()
                result.save()
                return redirect('saida:list_saida')
    else:
        form = SaidaForm(usuario=request.user)

    template_name = 'new_saida.html'
    context = {'form': form}
    return render(request, template_name, context)


@login_required
def update_saida(request, pk):
    saida = get_object_or_404(
        Saidas,
        pk=pk,
        produto__usuario=request.user
    )


    
    produto_anterior = saida.produto                            #guarda as informações antes da saida
    quantidade_anterior = saida.quantidade

    if request.method == 'POST':
        form = SaidaForm(request.POST, instance=saida, usuario=request.user)
        if form.is_valid():
            result = form.save(commit=False)

            quantidade_disponivel = result.produto.quantidade

            
            if produto_anterior.pk == result.produto.pk:                    #verifica se continua sendo o mesmo produto
                quantidade_disponivel += quantidade_anterior

            
            if result.quantidade > quantidade_disponivel:                   #verifica se existe estoque suficiente
                form.add_error(
                    'quantidade',
                    'Estoque insuficiente.'
                )
            else:
                if produto_anterior.pk == result.produto.pk:
                    result.produto.quantidade = quantidade_disponivel - result.quantidade
                else:
                   
                    produto_anterior.quantidade += quantidade_anterior           #devolve a quantidade ao produto anterior
                    produto_anterior.save()

                    
                    result.produto.quantidade -= result.quantidade              #desconta a quantidade do novo produto
                result.produto.save()
                result.save()
                return redirect('saida:list_saida')
    else:
        form = SaidaForm(instance=saida, usuario=request.user)

    template_name = 'update_saida.html'
    context = {'form': form}
    return render(request, template_name, context)


@login_required
def delete_saida(request, pk):
    saida = get_object_or_404(
        Saidas,
        pk=pk,
        produto__usuario=request.user
    )

    if request.method == 'POST':
        saida.produto.quantidade = saida.produto.quantidade + saida.quantidade          #devolve a quantidade ao estoque
        saida.produto.save()
        saida.delete()
        return redirect('saida:list_saida')

    template_name = 'delete_saida.html'
    context = {'saida': saida}
    return render(request, template_name, context)