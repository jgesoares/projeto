from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Saidas
from .forms import SaidaForm
from produto.models import Produtos
from django.db import transaction
from django.db.models import F

@login_required
def list_saida(request):
    saidas = Saidas.objects.all()

    return render(request, 'list_saida.html', {
        'saidas': saidas
    })

@login_required
def new_saida(request):
    if request.method == 'POST':
        form = SaidaForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                saida = form.save(commit=False)                                     #cria objeto saida, verifica se tem estoque suficiente antes de registrar a saída

                atualizados = Produtos.objects.filter(
                    pk = saida.produto_id,                                          #produto selecionado
                    quantidade_gte=saida.quatidade                                  #maior ou igual a quantidade solicitada                      #o bloco verifica a quantidade atual disponivel
                ).update(
                    quantidade=F('quantidade') - saida.quantidade                   #desconta do estoque o 'F()' permite que use a quantidade atual vinda do banco de dados
                )

                if atualizados == 0:                                                #bloco de verificação da operação, caso contrário exibe o add_error
                    form.add_error(
                        'quantidade',
                        'Estoque insuficiente.'
                    )
                else:
                    saida.save()
                    return redirect('saida:list_saida') #redirecionamento
        else:
            form = SaidaForm()

        return render(request, 'new_saida.html', {
            'form':form
        })

@login_required
def update_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)                #busca a saída pela pk, caso contrário 404

    if request.method == 'POST':
        produto_anterior = saida.produto_id                 #guarda as informções que precisamos, qtd e o produto
        quantidade_anterior = saida.quantidade

        form = SaidaForm(request.POST, instance=saida)      #informa ao django que iremos editar

        if form.is_valid():
            with transaction.atomic():
                nova_saida = form.save(commit=False)

                Produtos.objects.filter(                    #devolve ao estoque a quantidade que foi retirada anteriormente
                    pk=produto_anterior
                ).update(
                    quantidade=F('quantidade') + quantidade_anterior
                )

                atualizados = Produtos.objects.filter(      #descontando a nova quantidade, verifica a qtd no estoque e realiza o desconto
                    pk=nova_saida.produto_id,
                    quantidade_gte=nova_saida.quantidade
                ).update(
                    quantidade=F('quantidade') - nova_saida.quantidade
                )

                if atualizados == 0:
                    transaction.set_rollback(True)          #desfazer caso a nova saida não tenha estoque suficiente, devolve o estoque como estava antes

                    form.add_error(
                        'quantidade',
                        'Estoque insuficiente.'
                    )
                else:
                    nova_saida.save()
                    return redirect('saida:list_saida')
        else:
            form = SaidaForm(instance=saida)

        return render(request, 'update_saida.html', {
            'form': form
        })

@login_required
def delete_saida(request, pk):
    saida = get_object_or_404(Saidas, pk=pk)                       #busca a saída que será excluida

    if request.method == 'POST':                                    #verifica requisição
            with transaction.atomic():
                Produtos.objects.filter(                            #localiza o produto, recupera a quantidade e soma, no final atualiza o estoque
                    pk=saida.produto_id
                ).update(
                    quantidade=F('quatidade') + saida.quantidade
                )
                saida.delete                                        #exclui saída

            return redirect('saida:list_saida')
    return render(request, 'delete_saida.html', {                   #confirmação
        'saida':saida
    })

# Create your views here.
