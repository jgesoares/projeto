from django.contrib import admin
from .models import Saidas

@admin.register(Saidas)
class SaidasAdmin(admin.ModelAdmin):
    list_display = ('produto', 'preco', 'quantidade', 'criado')
    search_fields = ('produto__nome',)
    list_filter = ('criado',)

# Register your models here.
