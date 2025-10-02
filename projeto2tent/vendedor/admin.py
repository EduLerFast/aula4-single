from django.contrib import admin
from .models import tabela
# Register your models here.

@admin.register(tabela)
class tabelaadmin(admin.ModelAdmin):
    list_display=('nome','email')
    
    search_fields=('nome','email')
