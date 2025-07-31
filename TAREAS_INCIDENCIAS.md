# Módulo: Gestión de Tareas e Incidencias

## 🧭 Descripción general

Este módulo gestiona toda la actividad operativa interna relacionada con:

- Asignación de tareas a personas o áreas
- Registro de incidencias detectadas por socios o personal
- Control del estado, prioridad, vencimiento y responsabilidades
- Relación directa con otros módulos como inventario, documentos, empleados o socios
- Cierre automatizado o mediante validación manual
- Logs completos de actividad con seguimiento en tiempo real
- Permisos y visibilidad adaptada al tipo de tarea y perfil del usuario

---

## 📝 Tipos de registros

| Tipo            | Quién los crea            | Visibilidad                       | Atributos comunes                                        |
|-----------------|---------------------------|------------------------------------|----------------------------------------------------------|
| Tarea interna   | Admin o responsable        | Según rol/categoría funcional      | Estado, fecha límite, asignado, subtareas, etc.          |
| Incidencia      | Cualquier usuario (opcional) | Privada/pública según origen       | Descripción, foto opcional, lugar, módulo afectado       |
| Recordatorios   | Generados por sistema      | Solo admins/responsables           | Tareas programadas tipo mantenimiento preventivo         |

---

## 🧱 Estructura de cada elemento

| Campo                     | Obligatorio | Editable por         | Descripción                                               |
|--------------------------|-------------|-----------------------|-----------------------------------------------------------|
| Título                   | ✅          | Creador/responsable   | Descripción corta del punto a tratar                      |
| Descripción completa     | ❌          | Sí                    | Detalles y contexto                                       |
| Tipo (tarea/incidencia)  | ✅          | Automático            | Define comportamiento interno y permisos                  |
| Fecha de creación        | ✅          | Sistema               | Queda registrada automáticamente                          |
| Estado                   | ✅          | Responsable/Admin     | Abierta / En curso / Bloqueada / Cerrada                 |
| Prioridad                | ✅          | Editable              | Baja / Media / Alta / Crítica                             |
| Responsable(s)           | ✅          | Admin / Coordinador   | Un usuario o equipo                                       |
| Fecha límite             | ❌          | Configurable          | Usada para alertas e informes                             |
| Producto vinculado       | ❌          | Inventario / Manual   | Puede extraerse de stock automáticamente                  |
| Documentos asociados     | ❌          | Creador / Responsable | Manuales, fotos, protocolos…                              |
| Módulo relacionado       | ✅          | Automático / Manual   | Se indica si afecta a inventario, socio, espacio, etc.    |

---

## 🔁 Flujos generales

1. Creación de tarea/incidencia.
2. Se notifica al responsable o equipo.
3. Actualizaciones de estado, documentos o comentarios incluidos en log.
4. Cierre con resultado detallado + opcional validación por supervisor.
5. Vista completa desde filtros, calendario o dashboard.

---

## ⚙️ Toggles generales

| Función                                             | Estado inicial | Editable desde UI | Notas                                                      |
|-----------------------------------------------------|----------------|-------------------|------------------------------------------------------------|
| Permitir reportar incidencias desde la app/panel    | ✅             | ✅                | Opción para socios o ciertos perfiles                      |
| Activar cierre automático por vencimiento           | 🔄 Opcional    | ✅                | Se marca como cerrada si pasa fecha límite                |
| Enlace directo con productos usados (Inventario)    | ✅             | ✅                | Puede extraer piezas automáticamente                      |
| Activar checklist de resolución                     | 🔄 Preparado   | ✅                | Usar paso a paso obligatorio para tareas críticas          |
| Enviar resumen diario/semanal de tareas activas     | ✅             | ✅                | Email o notificación automatizada, personalizable          |

---

## 🔐 Permisos por perfil

| Acción                                     | Rol mínimo por defecto | Configurable | Descripción                                                   |
|--------------------------------------------|-------------------------|--------------|---------------------------------------------------------------|
| Crear tarea                                | Admin / Responsable     | ✅           | Por módulo o categoría (RRHH, IT, limpieza…)                  |
| Crear incidencia                           | Cualquier usuario       | ✅           | Se puede limitar a socios autenticados                        |
| Ver tareas asignadas a otros               | Responsable              | ✅           | Visible según estructura organizativa                         |
| Marcar como completada                     | Responsable / Asignado  | ✅           | Guarda nombre + fecha + comentario final                      |
| Reabrir tarea cerrada                      | Admin                   | ✅           | Siempre dejar registro completo del cambio                    |
| Editar prioridad o fecha límite            | Admin / Responsable     | ✅           | Puede usarse para escalar una tarea más rápido                |

---

## 📲 Notificaciones automáticas

| Evento                                 | Destinatarios                       | Canal                       |
|----------------------------------------|-------------------------------------|-----------------------------|
| Nueva tarea asignada                   | Responsable/s                       | Email + notificación interna |
| Incidencia marcada como crítica        | Admin + segmento de mantenimiento   | Inmediata, según módulo      |
| Tarea vencida sin cerrar               | Responsable                         | Aviso diario configurable    |
| Cierre confirmado                      | Creador original + supervisor       | Opcional                     |

---

## 🔄 Automatizaciones sugeridas

| Condición                              | Acción automatizada                                    |
|----------------------------------------|--------------------------------------------------------|
| Tarea abierta sin movimiento en 7 días | Enviar recordatorio al responsable                    |
| Incidencia sin asignar + prioridad alta| Escalar automáticamente a equipo superior             |
| Uso de producto controlado (inventario)| Aplicar registro y ajustar stock automáticamente       |
| Cierre de tarea crítica                | Disparar encuesta interna de calidad (preparado)       |
| Reincidencia de mismo tipo              | Alertar gestión y recomendar auditoría                 |

---

## 📊 Informes

| Informe                                       | Contenido principal                                       | Exportable |
|-----------------------------------------------|------------------------------------------------------------|------------|
| Tareas abiertas por estado + prioridad         | Numero total, responsables y módulo vinculado              | ✅ CSV     |
| Tiempo medio de resolución por categoría       | Útil para control de eficiencia                            | ✅ XLS     |
| Incidencias por origen (socio / sistema / staff)| Identifica fallos estructurales recurrentes                | ✅ PDF     |
| Tareas finalizadas + materiales utilizados     | Incluye consumo de inventario si está relacionado          | ✅ Excel   |

---

## 🧪 Ejemplo de uso

> Martín, socio, reporta desde su app una incidencia con una puerta dañada.  
> Se clasifica como “Mantenimiento” y se marca como “prioridad alta”.  
> El responsable de instalaciones la recibe y asigna como tarea a un técnico.  
> Éste extrae dos bisagras del almacén al intervenir (producto registrado).  
> Una vez resuelta, sube una foto del resultado y marca la tarea como cerrada.  
> El sistema emite un cierre con todo el histórico técnico aplicado.  

---

## 🧩 Recomendaciones técnicas

- Permitir apertura de una tarea desde cualquier otro módulo (botón contextual “crear tarea”) con auto-relación
- Activar vista calendario para supervisores (día/semana/mes)
- Registrar tiempo estimado y real de ejecución para análisis

---