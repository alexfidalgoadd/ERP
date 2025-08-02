from django.contrib import admin
from .models import Socio, Dispensa, DocumentoSocio

@admin.register(Socio)
class SocioAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre_completo', 'documento', 'estado', 'fecha_alta', 'creditos')
    search_fields = ('nombre_completo', 'documento', 'contacto')
    list_filter = ('estado', 'grupo')

@admin.register(Dispensa)
class DispensaAdmin(admin.ModelAdmin):
    list_display = ('id', 'socio', 'producto', 'cantidad_gramos', 'fecha')
    search_fields = ('producto',)
    list_filter = ('fecha',)

@admin.register(DocumentoSocio)
class DocumentoSocioAdmin(admin.ModelAdmin):
    list_display = ('id', 'socio', 'tipo', 'fecha_caducidad', 'subido_por')
    search_fields = ('tipo', 'subido_por')
    list_filter = ('tipo', 'fecha_caducidad')
