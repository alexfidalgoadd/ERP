from django.db import models, transaction

# Modelo Socio: representa a cada miembro socio o usuario del club/comunidad
from django.db import models, transaction

class Socio(models.Model):
    nombre_completo = models.CharField(max_length=150, blank=True, null=True, default="Sin Nombre")
    id_socio = models.CharField(max_length=30, unique=True, blank=True, null=True, default=None)  # Nuevo: identificador único personalizado
    documento = models.CharField(max_length=50, unique=True, blank=True, null=True, default="SIN_DNI")
    archivo_documento = models.FileField(upload_to='docs_socios/', blank=True, null=True, default=None)  # Nuevo: PDF escaneado de DNI/NIF
    telefono = models.CharField(max_length=50, blank=True, null=True, default="")    # Nuevo: Teléfono del socio
    email = models.EmailField(blank=True, null=True, default="")                     # Nuevo: Email
    direccion = models.TextField(blank=True, null=True, default="")                  # Nuevo: Dirección completa
    estado = models.CharField(
        max_length=15,
        choices=[
            ('activo', 'Activo'),
            ('inactivo', 'Inactivo'),
            ('moroso', 'Moroso'),
            ('suspendido', 'Suspendido'),
            ('archivado', 'Archivado'),
        ],
        default='activo'
    )
    fecha_alta = models.DateField(auto_now_add=True, blank=True, null=True)
    codigo_nfc = models.CharField(max_length=64, unique=True, blank=True, null=True, default=None)
    creditos = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    limite_dispensa_mensual = models.DecimalField(max_digits=6, decimal_places=2, default=0, blank=True, null=True)
    dispensa_acumulada_mes = models.DecimalField(max_digits=6, decimal_places=2, default=0, blank=True, null=True)
    grupo = models.CharField(max_length=64, blank=True, null=True, default="")

    def __str__(self):
        return self.nombre_completo or "Socio sin nombre"


# Registro de cada dispensa realizada a un socio
class Dispensa(models.Model):
    socio = models.ForeignKey('Socio', on_delete=models.CASCADE, related_name='dispensas')
    producto = models.ForeignKey('inventario.Producto', on_delete=models.CASCADE, related_name='dispensas')
    cantidad_gramos = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    fecha = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        from creditos.models import MovimientoCredito  # Importación interna para evitar circulares
        # Solo hacer el descuento si es una nueva dispensa (no al editar una ya existente)
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new:
            precio = self.producto.precio_gramo
            cantidad_descuento = precio * self.cantidad_gramos

            # Operación atómica para seguridad de datos (crédito y registro de movimiento)
            with transaction.atomic():
                socio = self.socio
                if socio.creditos >= cantidad_descuento:
                    socio.creditos -= cantidad_descuento
                    socio.save()

                    # Registrar el movimiento de crédito
                    MovimientoCredito.objects.create(
                        socio=socio,
                        tipo='consumo',
                        cantidad=-cantidad_descuento,
                        descripcion=f'Dispensa de {self.cantidad_gramos}g de {self.producto.nombre} (auto)'
                    )
                else:
                    # Si no hay saldo suficiente, bloquea la operación.
                    raise ValueError('El socio no tiene suficientes créditos para esta dispensa.')

# Documentos asociados al socio
class DocumentoSocio(models.Model):
    socio = models.ForeignKey(Socio, on_delete=models.CASCADE, related_name='documentos')
    archivo = models.FileField(upload_to='docs_socios/')
    tipo = models.CharField(max_length=30, blank=True, null=True, default="")
    fecha_caducidad = models.DateField(null=True, blank=True)
    subido_por = models.CharField(max_length=60, blank=True, null=True, default="")
