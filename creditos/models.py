from django.db import models

class MovimientoCredito(models.Model):
    """
    Registro de movimientos en el monedero de cada socio.
    Puede ser recarga, consumo, ajuste manual, etc.
    """
    TIPO_CHOICES = [
        ('recarga', 'Recarga'),
        ('consumo', 'Consumo'),
        ('ajuste', 'Ajuste manual'),
        ('reintegro', 'Reintegro'),
    ]

    socio = models.ForeignKey('miembros.Socio', on_delete=models.CASCADE, related_name='movimientos_credito')
    tipo = models.CharField(max_length=15, choices=TIPO_CHOICES, default='recarga')
    cantidad = models.DecimalField(max_digits=8, decimal_places=2)
    fecha = models.DateTimeField(auto_now_add=True)
    descripcion = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.socio.nombre_completo} | {self.tipo} | {self.cantidad}€ | {self.fecha.date()}"
