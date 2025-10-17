from django.contrib import admin
from .models import Categoria, Producto


class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'stock', 'categoria')
    search_fields = ('nombre',)
    list_filter = ('categoria',)


admin.site.register(Categoria)
admin.site.register(Producto, ProductoAdmin)