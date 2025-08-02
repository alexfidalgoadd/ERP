# Módulo: Miembros y Accesos (Socios)

## 🧭 Descripción General

Este módulo permite gestionar la relación completa con los socios o miembros de una entidad, incluyendo:

- Alta, baja y modificación con trazabilidad completa.
- Acceso al recinto mediante NFC (tarjeta, pulsera, llavero).
- Control de estado: activo, moroso, suspendido, inactivo.
- Gestión de créditos internos (tipo monedero).
- Asociación de documentos, grupos y actividades.
- Control de límite mensual de productos dispensados (por gramos).
- Vinculación con stock inventariado para trazabilidad de consumos.
- Automatización total de bloqueos, avisos y cambios de estado.

---

## 🧾 Estructura de Ficha del Socio

| Campo                         | Tipo        | Editable por | Descripción                                                                 |
|------------------------------|-------------|---------------|------------------------------------------------------------------------------|
| Nombre completo              | Texto       | Admin         | Identificación principal del socio   
| ID             | Texto       | Admin         | Identificación principal del socio                                        |
| DNI/NIF                     | Texto       | Admin         | Asociado a un archivo pdf del dni escaneado                                      |
| Teléfono            | Texto       | Admin                  |  teléfono, dirección (notificaciones y avisos)
| Email            | Texto       | Admin                  |  Email
| Dirección            | Texto       | Admin                  |  Dirección
| Estado pagos                      | Enum        | Admin/Sistema | Activo / Suspendido / Inactivo / Moroso                                     |
| Fecha de alta                | Fecha       | Sistema       | Se marca en el momento del alta                                              |
| NFC asignado                 | Código/NFC  | Admin         | Usado para control de accesos físicos                                       |
| Créditos internos            | Numérico    | Sistema       | Saldo disponible en caso de activar monedero                                |
| Límite mensual de dispensa   | Numérico (g)| Admin         | Máximo de productos a dispensar por mes (por socio)                         |
| Dispensa acumulada (mensual) | Numérico (g)| Sistema       | Gramos ya utilizados ese mes                                                |
| Historial de dispensas       | Registro    | Sistema       | Listado con fechas, cantidades y productos receptados                       |
| Documentos adjuntos          | Archivo     | Admin         | Contrato, ficha médica, consentimiento, etc.                                |
| Grupo/Categoría asociada     | Texto       | Admin         | Permite segmentar por actividad, edad, beneficio, etc.                      |

---

## 🎚️ Controles por Toggle (desde UI)


| Función                                         | Estado   | Configurable desde UI/Panel | Comentario                                |
|------------------------------------------------|----------|------------------------------|------------------------------------------|
| Activación de NFC para acceso físico           | ✅ Activa | ✅ Toggle global y por persona | Restringible por zona horaria             |
| Control de bloqueo automático por impago       | ✅ Activa | ✅                            | Según regla de saldo/crédito o cuota      |
| Activación del sistema de créditos internos    | ✅ Activa | ✅                            | Control de recargas y consumos            |
| Control de límite de dispensa por gramos/mes   | ✅ Activa | ✅                            | Por defecto global, editable por socio    |
| Aviso al alcanzar % del límite de consumo      | ✅ Activa | ✅                            | Ej. 80% y 100%, definidos por admin        |
| Bloqueo de consumo si se supera el límite      | ✅ Activa | ✅                            | Con mensaje visible para el socio/admin   |
| Subida de documentos a ficha                   | ✅ Activa | ✅                            | Visible solo a roles autorizados          |
| Logs visibles para responsables (acciones)     | ✅ Activa | ⚙️ Sólo perfiles gestión       | Historial completo de movimientos/fichas  |

---

## 🟢 Estados del Socio y Lógica

| Estado       | Descripción                                       | Automático | Acción del sistema al cambiar              |
|--------------|---------------------------------------------------|------------|--------------------------------------------|
| Activo       | Puede acceder y operar normalmente                | ✅         | NFC habilitado, visible en tareas/eventos  |
| Inactivo     | No registra actividad en X días                   | ✅         | Puede configurarse mensaje de reactivación |
| Moroso       | Impago detectado                                  | ✅         | Bloqueo por NFC y aviso al socio/admin     |
| Suspendido   | Manual por motivo administrativo/disciplina       | ❌         | Acceso denegado, fichaje y compras bloqueadas |
| Archivado    | Soft delete (ficha conservada)                    | ✅         | Ficha ya no operativa, para referencia      |

---

## 🏪 Integración con Dispensa de Inventario (por gramos)

Nueva funcionalidad integrada directamente con el módulo de inventario:

- Se pueden marcar ciertos productos como “controlados por gramos”.
- Cada socio tiene un límite mensual, por defecto (global) o individual.
- Cada operación de entrega suma la cantidad en gramos usada ese mes.
- El sistema bloquea la operación si supera el límite.

🔁 Reinicio del consumo mensual: primer día calendario de cada mes.

💬 Posibles extensiones:
- Límite diferenciable por tipo de producto [🟡 Preparado]
- Cambio automático del límite por grupo/rol tras X visitas [🟡 Preparado]

---

## ⚙️ Automatizaciones disponibles

| Evento                                                  | Automatización sugerida                                       |
|----------------------------------------------------------|----------------------------------------------------------------|
| Socio supera el 80% de dispensa mensual                 | Notificación al socio y al staff                              |
| Socio supera al 100% → intento de compra bloqueada      | Mensaje automático y log en la ficha + alerta a administración |
| Nuevo socio creado                                      | Se asigna límite mensual por defecto                          |
| Cambia el grupo del socio                               | Se puede actualizar su límite con base en la nueva categoría  |
| Crítico documental (caducidad)                          | Se bloquea temporalmente el acceso                           |

---

## 📊 Informes y Exportación

- Informe mensual por socio: consumo en gramos y % del límite.
- Listados completos:
  - Socios bloqueados por exceso de consumo mensual.
  - Total por producto / categoría.
  - Exportación en CSV, XLS y PDF.

---

## 🔐 Permisos

| Acción                                      | Rol mínimo requerido        | Notas                                   |
|---------------------------------------------|------------------------------|------------------------------------------|
| Ver y editar límites de gramos              | Admin / RRHH / Área salud    | Rol configurable por política interna    |
| Consultar consumo propio                    | Socio                        | Desde panel personal (visual y gráfico)  |
| Editar historial o resetear consumo         | Admin                        | Con log y justificación visible          |
| Consultar historial de dispensas por socio  | Admin / Regulador            | Por fiscalización o control externo      |

---

## 🧪 Ejemplo de Uso

> María es socia activa. Su límite mensual de dispensa es 50g.  
> El 7 de julio ha recibido productos por un total de 32g.  
> El día 15 vuelve a solicitar 25g. El sistema bloquea la acción porque excede su umbral.  
> Se registra el intento y el sistema lanza un aviso tanto a ella como al responsable de atención.  
> El contador se reinicia el 1 de agosto.

---

## 📎 Recomendaciones técnicas

- El consumo mensual debe vincularse con inventario (en estado “entregado”).
- Los productos deben poder clasificarse como “control de gramos” (toggle en producto).
- El sistema debe mostrar al operador cuánto ha consumido el socio antes de confirmar.
- Aplicar redondeo estandarizado (ej. 0,25g mínimo) si se requiere.

---
