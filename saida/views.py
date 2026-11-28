from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Saidas
from .forms import SaidaForm

@login_required
def list_saida(request):
    saidas = Saidas.objects.all()

    return render(request, 'list_saida.html', {
        'saidas': saidas
    })

# Create your views here.
