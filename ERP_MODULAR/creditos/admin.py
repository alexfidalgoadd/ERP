from django.contrib import admin
from .models import MovimientoCredito

@admin.register(MovimientoCredito)
class MovimientoCreditoAdmin(admin.ModelAdmin):
    list_display = ('id', 'socio', 'tipo', 'cantidad', 'fecha', 'descripcion')
    search_fields = ('socio__nombre_completo', 'descripcion')
    list_filter = ('tipo', 'fecha')
