from django.urls import path
from .views import list_produto, new_produto, update_produto, delete_produto, new_cor, imagem_produto

app_name = 'produto'                                                                    #define o namespace do aplicativo

urlpatterns =[                                                                         #cada path possui o caminho da URL, a função que será chamada e o nome da rota
    path('list_produto/', list_produto, name='list_produto'),
    path('new_produto/', new_produto, name='new_produto'),
    path('update_produto/<int:pk>/', update_produto, name='update_produto'),            #pk é o nome do parâmetro que receberá esse número 'primary key'
    path('delete_produto/<int:pk>/', delete_produto, name='delete_produto'),            #delete_produto/5/
    path('new_cor/', new_cor, name='new_cor'),
    path('imagem/<int:pk>/', imagem_produto, name='imagem_produto'),
]