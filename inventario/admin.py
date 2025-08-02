from django.contrib import admin
from .models import Producto, MovimientoInventario

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'sku', 'unidad_medida', 'stock_actual', 'stock_minimo', 'tipo_control', 'estado')
    search_fields = ('nombre', 'sku')
    list_filter = ('tipo_control', 'estado')

@admin.register(MovimientoInventario)
class MovimientoInventarioAdmin(admin.ModelAdmin):
    list_display = ('id', 'producto', 'tipo', 'cantidad', 'fecha', 'socio')
    search_fields = ('producto__nombre',)
    list_filter = ('tipo', 'fecha')
