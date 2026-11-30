from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Saidas
from .forms import SaidaForm


@login_required
def list_saida(request):
    saidas = Saidas.objects.all()
    template_name = 'list_saida.html'
    context = {'saidas': saidas}

    return render(request, template_name, context)


@login_required
def new_saida(request):
    if request.method == 'POST':
        form = SaidaForm(request.POST)
        if form.is_valid():
            result = form.save(commit=False)

            #verifica se existe estoque suficiente
            if result.quantidade > result.produto.quantidade:
                form.add_error(
                    'quantidade',
                    'Estoque insuficiente.'
                )
            else:
                #desconta a quantidade do estoque
                result.produto.quantidade = result.produto.quantidade - result.quantidade

                result.produto.save()
                result.save()
                return redirect('saida:list_saida')
    else:
        form = SaidaForm()

    template_name = 'new_saida.html'
    context = {'form': form}
    return render(request, template_name, context)


@login_required
def update_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)
    #guarda as informações anteriores da saida
    produto_anterior = saida.produto
    quantidade_anterior = saida.quantidade

    if request.method == 'POST':
        form = SaidaForm(request.POST, instance=saida)
        if form.is_valid():
            result = form.save(commit=False)

            quantidade_disponivel = result.produto.quantidade

            #verifica se continua sendo o mesmo produto
            if produto_anterior.pk == result.produto.pk:
                quantidade_disponivel += quantidade_anterior

            #verifica se existe estoque suficiente
            if result.quantidade > quantidade_disponivel:
                form.add_error(
                    'quantidade',
                    'Estoque insuficiente.'
                )
            else:
                if produto_anterior.pk == result.produto.pk:
                    result.produto.quantidade = quantidade_disponivel - result.quantidade
                else:
                    #devolve a quantidade ao produto anterior
                    produto_anterior.quantidade += quantidade_anterior
                    produto_anterior.save()

                    #desconta a quantidade do novo produto
                    result.produto.quantidade -= result.quantidade

                result.produto.save()
                result.save()
                return redirect('saida:list_saida')
    else:
        form = SaidaForm(instance=saida)

    template_name = 'update_saida.html'
    context = {'form': form}
    return render(request, template_name, context)


@login_required
def delete_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)

    if request.method == 'POST':

        #devolve a quantidade ao estoque
        saida.produto.quantidade = saida.produto.quantidade + saida.quantidade

        saida.produto.save()
        saida.delete()
        return redirect('saida:list_saida')

    template_name = 'delete_saida.html'
    context = {'saida': saida}
    return render(request, template_name, context)