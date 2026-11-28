from django.contrib import admin                            #o arquivo permite configurar como os produtos e as cores aparecem no painel administrativo do Django
from .models import Produtos, Cores

class ProdutosAdmin(admin.ModelAdmin):                      #personalizar como os produtos serão apresentados no painel administrativo
    list_display = [
        'produto',
        'cor',
        'preco',
        'quantidade',
    ]

admin.site.register(Produtos, ProdutosAdmin)
admin.site.register(Cores)


