# Módulo: Inventario y Gestión de Stock

## 🧭 Descripción General

Este módulo controla todos los productos físicos del club, asociación o centro, incluyendo:

- Altas, bajas y edición de productos con fichas completas
- Control de stock por almacenes, proveedores y ubicación física
- Alertas por stock bajo mínimo
- Entradas/salidas justificadas (manuales o automatizadas)
- Relación directa con tareas (reparaciones, incidencias), miembros (dispensas) y contabilidad
- Control activo de dispensas por gramos — especialmente vinculado a productos sensibles y socios
- Registro histórico de movimientos, por producto o por usuario que los genera
- Automatización de avisos, bloqueos y propuestas de reposición

---

## 📦 Estructura de ficha de producto

| Campo                         | Tipo          | Editable por | Descripción                                                |
|------------------------------|---------------|--------------|------------------------------------------------------------|
| Nombre del producto          | Texto         | Admin        | Nombre común                                               |
| Código interno o SKU         | Texto/Num     | Admin        | Único por producto                                         |
| Unidad de medida             | g / ml / unidades | Admin    | Afecta cálculo de stock y reglas de control                |
| Stock actual                 | Numérico      | Sistema      | Calculado automáticamente por entradas/salidas             |
| Stock mínimo                 | Numérico      | Admin        | Alerta si se alcanza o baja el nivel                       |
| Tipo de control              | Enum          | Admin        | Libre / Controlado por gramos                              |
| Almacén asignado             | Texto         | Admin        | Para gestión multiubicación                                |
| Documentos asociados         | Archivos      | Admin        | Fichas técnicas, fichas de seguridad, manuales, etc.       |
| Estado                       | Activo/Inactivo | Admin     | Controla si se puede usar en operaciones                   |

---

## 🧪 Productos controlados por gramos

Nuevo sistema para controlar la cantidad máxima dispensada a cada socio por producto o por grupo de productos críticos.

- Campo específico en cada producto:  
  `¿Este producto está sujeto a control por gramos?` → ✅ toggle activo
- Requiere unidad de medida en gramos y cantidad por unidad definida con exactitud (ej: 1 unidad = 2,3g)
- Se integra con la ficha del socio, sumando cada consumo mensual individual

---

## 💡 Operaciones disponibles

| Operación                                | Desde interfaz         | Vincula con                         |
|------------------------------------------|-------------------------|-------------------------------------|
| Entrada de producto                      | Formulario              | Proveedor, responsable, documento   |
| Salida manual                            | Formulario              | Socio (opcional), razón, adjunto    |
| Dispensa a socio (modo directo)          | Desde ficha del socio   | Movimiento registrado + control     |
| Asignación a tarea/incidencia            | Desde tarea             | Producto sale del stock             |
| Propuesta de compra                      | Automática/manualmente  | Generada si stock < mínimo          |

---

## 🔄 Integración con Socios

Si un producto está marcado como “controlado por gramos”:

- El sistema verifica en tiempo real, al dispensarlo, cuánto ha consumido el socio ese mes
- Interrumpe la operación si supera el límite configurado en `MIEMBROS.md`
- Registro completo del movimiento: usuario, grams, fecha, producto, motivo
- Notificación automática si el intento es rechazado
- Vista por almacén y por persona de uso acumulado

---

## ⚙️ Toggles de configuración desde UI

| Función                                             | Estado   | Configurable desde UI |
|-----------------------------------------------------|----------|------------------------|
| Activar alertas de stock bajo                       | ✅       | ✅ Toggle por producto |
| Marcar producto como “controlado por gramos”        | ✅       | ✅ Toggle por producto |
| Permitir dispensas a socios desde su ficha          | ✅       | ✅ Toggle general       |
| Habilitar bloqueo al superar límites mensuales      | ✅       | ✅ Global               |
| Validación de identificador (socio obligatorio)     | ✅       | ✅ Según producto       |

---

## 📊 Informes y exportación

| Informe                                | Detalles incluidos                                                 |
|----------------------------------------|---------------------------------------------------------------------|
| Movimiento completo                    | Fecha, producto, tipo, cantidad, origen/destino, usuario           |
| Stock real por almacén                 | Inventario actual + histórico mensual                              |
| Productos bajo mínimo                  | Productos que requieren reposición urgente                         |
| Registro de dispensas por socio       | Gramos por producto / por mes, filtrable por fecha o usuario        |
| Informe de uso interno por tarea      | Productos usados en incidencias, mantenimiento, consumos internos   |

Todos exportables en formatos CSV, XLSX y PDF.

---

## 🤖 Automatizaciones sugeridas

| Evento                                                  | Acción automática                                                             |
|----------------------------------------------------------|--------------------------------------------------------------------------------|
| Stock < mínimo                                           | Notificación a compras + propuesta de compra incluida                         |
| Producto dispensado controlado → límite superado         | Bloqueo + aviso a gestión y al socio                                          |
| Nuevo producto añadido                                   | Plantilla de protocolo de etiquetado + notificación al personal de almacén   |
| Producto usado por tarea                                 | Descuento automático + anotación en tarea finalizada                         |

---

## 🔐 Permisos por rol

| Acción                                  | Rol mínimo             | Notas                                                  |
|-----------------------------------------|------------------------|--------------------------------------------------------|
| Ver todos los productos y su stock     | Operador / Admin       | Por almacén si se quiere aplicar segmentación física   |
| Editar productos (ficha, stock)        | Admin / Personal compras | Por tipo de producto (ajustable desde seguridad)       |
| Registrar entregas a socios            | Operador               | Requiere identificación positiva del receptor          |
| Aprobar reposiciones masivas           | Admin / Dirección      | En integración con módulo de compras                   |

---

## 🧪 Ejemplo de uso

> El producto “Flor A” está marcado como controlado por gramos. Cada unidad equivale a 0,8g.  
> El socio “Lucas Martínez” se acerca al mostrador y solicita 10 unidades.  
> El sistema calcula: 0,8g × 10 = 8g  
> Si Lucas lleva 45g acumulados este mes y su tope es 50g, se autoriza la dispensación.  
> Si el pedido fuera de 10g o más, el sistema bloquearía la acción y lanzaría aviso.

---

## 🛠 Recomendaciones

- Habilitar campo editable “equivalencia unidad → gramos” para todos los productos controlados
- Incluir lector de identificador socio (manual, NFC o QR) en interfaz de entrega
- Separar almacén de productos libres vs. controlados si se requiere trazabilidad legal
- Aplicar validación forzada de stock antes de cada operación

---