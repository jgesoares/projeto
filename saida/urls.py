from django.urls import path
from . import views

app_name = 'saida'

urlpatterns = [
    path('list_saida/', views.list_saida, name='list_saida'),
    path('new_saida/', views.new_saida, name='new_saida'),
    path('update_saida/<int:pk>/', views.update_saida, name='update_saida'),
    path('delete_saida/<int:pk>/', views.delete_saida, name='delete_saida'),
]
