from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=128)
    sku = models.CharField(max_length=32, unique=True, blank=True, null=True, default="")
    unidad_medida = models.CharField(
        max_length=10,
        choices=[('g', 'Gramos'), ('ml', 'Mililitros'), ('u', 'Unidades')],
        default='g'
    )
    precio_gramo = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    stock_actual = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    stock_minimo = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    tipo_control = models.CharField(
        max_length=25,
        choices=[('libre', 'Libre'), ('gramos', 'Controlado por gramos')],
        default='libre'
    )
    almacen = models.CharField(max_length=64, blank=True, null=True, default="")
    estado = models.CharField(
        max_length=12,
        choices=[('activo', 'Activo'), ('inactivo', 'Inactivo')],
        default='activo'
    )

    def __str__(self):
        return self.nombre

class MovimientoInventario(models.Model):
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    tipo = models.CharField(
        max_length=16,
        choices=[
            ('entrada', 'Entrada'),
            ('salida', 'Salida'),
            ('dispensa', 'Dispensa'),
            ('tarea', 'Uso en tarea')
        ],
        default='entrada'
    )
    cantidad = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    fecha = models.DateTimeField(auto_now_add=True)
    socio = models.ForeignKey('miembros.Socio', null=True, blank=True, on_delete=models.SET_NULL)
    comentario = models.TextField(blank=True, null=True, default="")

    def __str__(self):
        return f"{self.tipo} - {self.cantidad} {self.producto.nombre} ({self.fecha.date()})"
