# Módulo: Personal y Recursos Humanos

## 🧭 Descripción General

Este módulo cubre la gestión integral del personal del club o asociación.  
Incluye:

- Fichas individuales con todos los datos laborales y personales
- Documentación oficial y privada asociada
- Control de turnos, cuadrantes, ausencias y solicitudes
- Sistema de fichaje por NFC (entrada/salida) con validación horaria
- Gestión de pausas, permisos, horas extra e incidencias de fichaje
- Firma digital mensual por parte del empleado o supervisor
- Exportación de cuadrantes y resúmenes
- Total trazabilidad y relación con otros módulos operativos

---

## 🪪 Ficha de empleado

| Campo                            | Tipo      | Editable por   | Descripción                                          |
|----------------------------------|-----------|----------------|------------------------------------------------------|
| Nombre completo                  | Texto     | Admin          | Identificación oficial                               |
| DNI                              | Texto     | Admin          | Solo visible para RRHH o admins                      |
| Contacto (email/teléfono)        | Texto     | Admin          | Uso para notificaciones                            |
| Fecha de alta                    | Fecha     | Admin / sistema| Para antigüedad y control                            |
| Rol o categoría profesional      | Select    | Admin          | Clasificación operativa (mantenimiento, contable…)  |
| NFC asignado (ID)                | Código    | Admin          | Para fichaje físico                                  |
| Estado del empleado              | Enum      | Admin/Sistema  | Activo / Suspendido / Baja                          |
| Créditos asignados (si aplica)   | Numérico  | Admin          | Link opcional con módulo de créditos                |
| Documentos asociados             | Archivos  | Admin / sistema| Contratos, reconocimientos, etc.                    |
| Turno actual                     | Select    | Sistema        | Turno asignado según planificación                  |
| Histórico de cambios             | Log       | Sistema        | Queda registrado quién modifica qué y cuándo        |

---

## 🕒 Fichaje y control de asistencia

| Tipo de fichaje                     | Disponible | Configurable | Comentario                                         |
|------------------------------------|------------|--------------|---------------------------------------------------|
| Manual (botón entrada/salida)      | ✅ Sí       | ✅ Por rol    | Puede usarse desde app o kiosko                   |
| Por NFC (entrada física)           | ✅ Sí       | ✅ Por área   | Registro automático con punto de control físico   |
| Validación por turno               | ✅ Sí       | ✅ Siempre    | Avisa si fichaje fuera de horario permitido       |
| Incidencias de fichaje             | ✅ Sí       | ✅            | Fichaje doble, olvido, fuera de rango, etc.       |
| Fichaje obligado (por rol/área)   | ✅ Sí       | ✅            | Se puede activar solo a ciertos equipos           |

---

## 📆 Planificación de turnos

| Función                                      | Estado     | Configurable desde UI | Notas                                         |
|---------------------------------------------|------------|------------------------|-----------------------------------------------|
| Asignación manual de turnos                 | ✅ Activa  | ✅ Toggle              | Por persona o por grupo/área                  |
| Turnos rotativos automáticos                | ✅ Activa  | ✅ Toggle              | Semana A/B/C, horas diferenciadas             |
| Solicitud de cambio de turno (empleado)     | ✅ Activa  | ✅ Toggle              | Requiere aprobación de supervisor             |
| Generación automática de cuadrantes         | ✅ Activa  | ✅ Toggle              | Por reglas internas o plantilla                |
| Pausas definidas dentro del turno           | ✅ Activa  | ✅ Por tipo de turno    | Ej: pausa comida obligatoria de 30 min        |
| Intercambio de turnos entre empleados       | 🟡 Preparado | ✅ Vista control futuro | Con confirmación doble o automática            |

---

## 🧾 Resumen e informes de jornada

| Elemento                            | Frecuencia  | Modo de acceso         | Exportable |
|-------------------------------------|-------------|------------------------|------------|
| Informe diario de asistencia        | Diario      | UI + email             | ✅ PDF/XLS |
| Informe mensual de horas totales    | Mensual     | Manual o automático    | ✅ PDF/XLS |
| Comparativa horas previstas vs reales| Mensual     | Auto en cierre         | ✅ XLS     |
| Atrasos/retrasos y absentismo       | Continuo    | Logs visibles           | ✅ CSV     |

Opcional: todos los informes pueden firmarse digitalmente para validación legal.

---

## 🖋 Firma digital de presencia y cuadrante

| Tipo de documento                   | Firmado por        | Modo de firma                    |
|-------------------------------------|--------------------|----------------------------------|
| Resumen horario mensual             | Empleado           | Desde panel web o kiosko         |
| Cuadrante del mes trabajado         | Supervisor/empleado| Firma con usuario/contraseña     |
| Validación de horas extra           | Supervisor          | Obligatoria si regla activa      |

Cada firma queda registrada con fecha, hora, usuario y contenido sellado.

---

## 🛠 Automatizaciones clave

| Evento                                                 | Acción disparada                                             |
|--------------------------------------------------------|---------------------------------------------------------------|
| Fichaje fuera de franja permitida                      | Incidencia + notificación inmediata                         |
| Más de X horas extra semana                            | Genera alerta a RRHH para revisión                          |
| Ausencia por más de 2 días consecutivos                | Abre ventana para registrar baja médica (opcional)          |
| Nueva asignación de turno                              | Enviar al empleado notificación interna y confirmación      |
| Cuadrante final aprobado                               | Genera resumen + prepara firma digital                      |

---

## 🔐 Permisos

| Acción                                 | Rol mínimo              | Configurable desde UI |
|----------------------------------------|--------------------------|------------------------|
| Ver resumen de asistencia propio       | Empleado                 | ✅ Sí                 |
| Editar fichajes pasados                | Admin / RRHH             | ✅ Por rango          |
| Solicitar vacaciones / ausencias       | Empleado (si activo)     | ✅ Toggle             |
| Firmar presencia o cuadrante           | Empleado o responsable   | ✅ Toggle             |
| Exportar informes mensuales            | RRHH / Dirección         | ✅                     |

---

## 🧪 Ejemplo de uso

> Carla trabaja en turno rotativo. Esta semana tiene asignada la franja de 8:00–16:00.  
> Su NFC está activo: cada vez que entra o sale, el sistema registra automático.  
> El martes ficha a las 08:23 → genera una incidencia por retraso (más de 10 min).  
> El jueves solicita cambio de turno para un evento → queda pendiente de aprobación.  
> Al final del mes, firma digitalmente su resumen de asistencia antes del día 3.  

---

## 📎 Recomendaciones técnicas

- Panel de edición visual de cuadrantes con drag & drop
- Visualización de planificación por semana, mes o personas
- Agrupación de turnos por área/función en informes resúmenes
- Notificación opcional si un trabajador olvida fichar más de una vez por semana

---