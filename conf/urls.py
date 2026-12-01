from django.contrib import admin                                                                        #importa painel administrativo, para manusear dados do sistema
from django.urls import path, include                                                                   #importa o path: criar rota 'associa um endereço a uma função ou página' | Include: permite incluir as rotas definidas em outro arquivo.
from core.views import index                                                                            #importa função index | core -> views.py | Responsável por definir a resposta da página inicial
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from core.views import index, cadastro

urlpatterns = [                                                                                         #lista que reúne as rotas do projeto   
    path('', index, name='index'),                                                                      #index = página inicial
    path('produto/', include('produto.urls', namespace='produto')),
    path('entrada/', include('entrada.urls', namespace='entrada')),                                     #produtos = encaminhará os enereços que começa com /produto/ -> produto/urls.py
    path('admin/', admin.site.urls),
                                                                                                                                            #admin = ao acessar /admin/ -> encaminha paara as rotas do painel administrativo
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(),name='logout'),
    path('saida/', include('saida.urls')),
    path('cadastro/', cadastro, name='cadastro'),
]

if settings.DEBUG:                                  #acessa o settings / verifica se tá no modo de desenvolvimento
    urlpatterns += static(                          #cria as rotas mídia
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT           #arquivos armazenados fisicamente
    )