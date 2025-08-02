# Módulo: Créditos Internos (Monedero Virtual)

## 🧭 Descripción General

Este módulo permite a cada socio disponer de un “monedero interno” con saldo en euros, independiente del sistema contable general (función virtual) y útil para:

- Controlar consumos internos voluntarios o automatizados
- Realizar cobros menores por productos, actividades, dispensas u otros servicios
- Evitar el uso de efectivo en instalaciones
- Vincular transacciones a fichas personales con trazabilidad
- Descontar automáticamente productos o reservas sin emitir factura externa

No sustituye la contabilidad real, pero se puede relacionar con ella para registrar recargas como ingresos formales.

---

## 🎫 Estructura de Créditos en la ficha del socio

| Campo                        | Tipo     | Acceso desde UI   | Notas                                                      |
|-----------------------------|----------|-------------------|-------------------------------------------------------------|
| Saldo actual (Créditos)     | Numérico (€) | Visible para admin y socio (si autorizado) | Se actualiza en tiempo real con recargas y consumos         |
| Histórico de movimientos    | Registro | Detallado por evento | Fecha, importe, concepto, tipo (recarga / consumo)         |
| Última recarga              | Fecha/numérico | Visible para admins  | Permite control de regularidad                            |
| Fuente de recarga           | Manual/API/TPV | Registradocomo origen | Define si fue manual, automática o ligada a pago externo   |

---

## 💸 Tipos de movimiento

| Tipo       | Cómo se genera                         | Procesamiento      |
|------------|----------------------------------------|--------------------|
| Recarga    | Admin, evento automatizado, plataforma externa | Sumado al saldo    |
| Consumo    | Descuento por actividad, producto o gasto | Restado del saldo  |
| Anulación  | Ajuste manual                          | Solo por admin     |
| Transferencia (futuro) | Entre socios permitidos (opcional) | Preparado para futura versión |

---

## ✅ Lógica de uso

- El monedero se puede activar o desactivar completamente (toggle general)
- Los consumos ajustan el saldo directamente cuando:
  - Se dispense un producto del inventario (si vinculado).
  - Se preocese un servicio desde otro módulo (ej. reserva de pista).
  - Se aplique manualmente desde ficha de usuario.
- Si el saldo no alcanza el importe ➜ operación bloqueada automáticamente.
- La recarga puede:
  - Añadirse desde el panel admin.
  - Llegar vía automatización (pago externo, evento de bienvenida).
  - Ser visible para el socio si el rol lo permite.

---

## ⚙️ Toggles de configuración global

| Función                                                  | Estado Inicial | Editable desde UI | Notas                                    |
|----------------------------------------------------------|----------------|-------------------|------------------------------------------|
| Activar sistema de créditos internos                     | ✅ Activo      | ✅ Intake admin   | Habilita funcionalidades asociadas        |
| Mostrar saldo al socio desde su panel personal           | ✅ Activo      | ✅ Toggle por rol | Se puede ocultar a ciertos perfiles       |
| Bloquear consumo si saldo insuficiente                   | ✅ Activo      | ✅ Global         | Totalmente automático                     |
| Permitir recarga sólo por admin (no auto/externa)        | ✅ Restringido | ✅                | Preparado para conexión con pagos externos |
| Notificar recarga/consumo al socio por email/notif       | 🔄 Opcional    | ✅                | Configurable por tipo de movimiento       |

---

## 🧾 Automatizaciones propuestas

| Evento                                  | Acción                                                  |
|-----------------------------------------|----------------------------------------------------------|
| Saldo < cantidad mínima (ej. 5 €)       | Enviar alerta automática al socio                       |
| Recarga de X €                          | Genera movimiento contable si activado en CONTABILIDAD.md |
| Socio nuevo ➜ crédito de bienvenida     | Activable como regalo automatizado                      |
| Consumo de producto asociado a dispensas| Descuento automático desde créditos si aplica           |

---

## 📊 Informes y reportes

| Informe                                | Contenido clave                                          | Exportable |
|----------------------------------------|-----------------------------------------------------------|------------|
| Movimiento de créditos por socio       | Recargas/consumos, fecha, tipo, cantidad                  | ✅ CSV/PDF |
| Socios con saldo bajo/agotado          | Filtro por umbral configurado                             | ✅          |
| Consumos de créditos por producto      | Si hay relación con inventario                            | ✅          |
| Estadística mensual por tipo de uso    | Actividad media / top consumidores                        | ✅          |

---

## 🔐 Permisos

| Acción                               | Roles autorizados     | Configurable |
|--------------------------------------|------------------------|--------------|
| Visualizar todos los saldos         | Admin / Economía       | ✅            |
| Ver el propio saldo y movimientos   | Socio con permisos     | ✅            |
| Realizar recarga manual             | Admin                  | ✅            |
| Borrar o corregir movimientos       | Solo admins superiores | ⚠️ Siempre logueado |
| Integración con contabilidad        | Contabilidad / Admin   | Según regla       |

---

## 🧪 Ejemplo de uso

> Juan Pérez tiene 13,50 € de crédito. Al dispensarse 4 unidades de “Producto A”, con coste de 2€/ud, el sistema descuenta 8 € de su monedero.  
> Su saldo final baja a 5,50€. Cuando llega a 3,00€, se le envía una notificación automática con sugerencia de recarga.  
> El reporte mensual incluye su historial completo.

---

## 📎 Conexiones con otros módulos

- Con Inventario: cada consumo puede originar un movimiento económico si hay precio asignado.
- Con Automatizaciones: puede disparar avisos, desbloqueos o restricciones.
- Con Tareas: registrar consumos derivados de tareas internas o técnicas.
- Con API (futuro): conexión con pasarela de pago externa para recarga automática.

---

## 🛠 Recomendaciones

- Mostrar advertencia visual al operador si el socio tiene crédito crítico.
- Incorporar botón de “recargar ahora” desde ficha con log automático.
- Aplicar IVA u otros ajustes si se convierte en reporte fiscal a futuro.
- Controlar saldo máximo permitido por socio (para prevenir excedente no razonable).

---