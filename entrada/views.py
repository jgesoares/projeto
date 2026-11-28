from django.shortcuts import render, redirect
from .models import Entradas
from .forms import EntradaForm
from django.contrib.auth.decorators import login_required                                   

@login_required
def list_entrada(request):
    entradas = Entradas.objects.all()
    template_name = 'list_entrada.html'
    context = {'entradas': entradas,}
    return render(request, template_name, context)

@login_required
def new_entrada(request):
    if request.method == 'POST':
        form = EntradaForm(request.POST)
        if form.is_valid():
            result = form.save(commit=False)
            result.produto.quantidade = result.produto.quantidade + result.quantidade
            result.produto.preco = result.preco
            result.produto.save()
            result.save()
            return redirect('entrada:list_entrada')
    else:
        template_name = 'form_entrada.html'
        context = {'form': EntradaForm()}
        return render(request, template_name, context)

@login_required    
def update_entrada(request, pk):
    entrada = Entradas.objects.get(id=pk)
    quantidade = entrada.quantidade
    if request.method == 'POST':
        form = EntradaForm(request.POST, instance=entrada)
        if form.is_valid():
            result = form.save(commit=False)
            result.produto.quantidade = result.produto.quantidade - quantidade + result.quantidade
            result.produto.save()
            result.save()
            return redirect('entrada:list_entrada')
    else:
        template_name = 'form_entrada.html'
        context = {'form': EntradaForm(instance=entrada)}
        return render(request, template_name, context)

@login_required
def delete_entrada(request, pk):
    entrada = Entradas.objects.get(pk=pk)
    entrada.produto.quantidade = entrada.produto.quantidade - entrada.quantidade
    entrada.produto.save()
    entrada.delete()
    return redirect('entrada:list_entrada')