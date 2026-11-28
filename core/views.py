from django.shortcuts import render                                             #responsável por abrir uma página HTML e enviar uma mensagem para ela

def index(request):                                                             #cria função index
    template_name = 'index.html'                                                #define qual arquivo HTML será exibido '...'
    context = {
        'mensagem': 'Bem vindo à aplicação estoqueWeb'                          #dicionário em python, que envia informações para HTML, 'mensagem': pode ser usada no HTML
    }
    return render(request, template_name, context)                              #request: requisição recebida, template_name: o HTML que seá carregado, context: os dados que serão enviados ao HTML
