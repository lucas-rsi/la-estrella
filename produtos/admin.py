from django.contrib import admin
from.models import Produto

# Register your mmodels here
@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ('nome','preco','estoque','criado_em')
    search_fields= ('nome','preco','estoque','criado_em')
