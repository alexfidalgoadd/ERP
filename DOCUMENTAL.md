# Módulo: Gestión Documental

## 🧭 Descripción General

Este módulo organiza la gestión centralizada de todos los archivos o documentos digitales del sistema, tanto para usuarios internos como para tareas administrativas, legales y operativas.

Incluye:

- Subida y categorización de documentos
- Carpetas, etiquetas y metadatos definibles
- Control de permisos de visibilidad por módulo, rol o persona
- Versionado de archivos (reemplazo vs. conservación histórica)
- Alertas por expiración o renovación obligatoria
- Relación con otros módulos: socios, personal, productos, tareas…
- Automatizaciones vinculadas a fechas, estados o subidas de nuevos documentos

---

## 🗂 Tipos de documento y agrupaciones

| Tipo de documento                     | Ejemplos                                              | Visibilidad asociada          |
|--------------------------------------|-------------------------------------------------------|-------------------------------|
| Contratos                            | Contrato de servicios, de personal, de proveedores     | Solo RRHH / dirección         |
| Justificantes                        | Tiques de compra, facturas, albaranes                  | Finanzas / admins             |
| Ficha de socio                        | Consentimientos, inscripciones médicos, autorizaciones | RRHH / instructores asignados |
| Fichas técnicas                      | Productos en stock, materiales                         | Inventario / mantenimiento    |
| Documentos legales                   | Estatutos, actas, normativas                           | Dirección / miembros con rol  |
| Comunicaciones internas              | Circulares, actas, reuniones                           | Visibles según grupo/rol      |

Los tipos son configurables y ampliables desde UI.

---

## 🧩 Relación con módulos

- Permite vincular documentos directamente a:
  - Socios (MIEMBROS.md)
  - Empleados (PERSONAL.md)
  - Tareas o incidencias (TAREAS_INCIDENCIAS.md)
  - Productos (INVENTARIO.md)
  - Movimientos contables (CONTABILIDAD.md)

- Cada documento cargado incluye:
  - Contexto (a qué módulo pertenece)
  - Referencia cruzada visible desde ambos lados

---

## 📥 Subida y metadatos

| Atributo              | Tipo         | Editable desde UI | Notas                                                |
|-----------------------|--------------|-------------------|------------------------------------------------------|
| Nombre del documento  | Texto libre  | ✅                 | Renombrable en cualquier momento                    |
| Tipo/categoría        | Select       | ✅                 | Personalizable desde panel central de gestión       |
| Rol que lo subió      | Auto         | No                | Se registra automáticamente                         |
| Fecha de caducidad    | Fecha        | ✅                 | Opcional, activa alertas si se indica               |
| Visibilidad del archivo| Multi-select | ✅                 | Por módulo, perfil o persona (flexible y detallado) |
| Archivo adjunto       | PDF, JPG, DOC| ✅                 | Límite de peso configurable                         |
| Versionado activado   | Boolean      | ✅                 | Conserva versiones anteriores                       |

---

## 🚨 Alertas y vencimientos

Activación automática de alertas para:

- Archivos próximos a su vencimiento (N días antes, configurable por tipo)
- Archivos no actualizados en X meses
- Faltan documentos requeridos por perfil de socio, empleado o proceso (ejemplo: no consta ficha médica)
- Documento caducado → acción automática (ej. bloquear acceso, mostrar mensaje, abrir incidencia)

---

## ⚙️ Funciones configurables por toggle

| Función                                                   | Estado Inicial | Editable desde UI | Comentario                          |
|-----------------------------------------------------------|----------------|-------------------|--------------------------------------|
| Activar control de fecha de caducidad                     | Activo         | ✅                | Aplica a todos o solo ciertos tipos |
| Notificación por vencimiento a responsables               | Activo         | ✅                | Incluye envío por email o aviso web |
| Activar versiones anteriores (histórico)                  | Activo         | ✅                | Al reemplazar archivos              |
| Limitar visibilidad de tipo “legal/privado”               | Activo         | ✅                | Rol-based (ej. solo Dirección)      |
| Requerido para roles (checklist de documentos esperados)  | Inactivo       | ✅                | Preparado para activación por perfil|

---

## 🔐 Permisos

| Acción                                    | Rol mínimo por defecto   | Configurable desde panel            |
|-------------------------------------------|---------------------------|-------------------------------------|
| Subir documento a carpeta general         | Cualquier empleado        | ✅                                   |
| Subir documento asociado a entidad (socio,etc.) | Solo admins           | ✅                                   |
| Eliminar documento                        | Admin o responsable       | ✅ con log                           |
| Ver sólo los asignados                    | Limitado por perfil       | ✅                                   |
| Ver documentos legales de gobernanza      | Socios con rol activo     | ✅                                   |

---

## ⚡ Automatizaciones vinculadas

| Evento del documento                        | Acción                                                      |
|---------------------------------------------|-------------------------------------------------------------|
| Nuevo documento subido                      | Envío a revisión / notificación a supervisor                 |
| Documento caduca en 3 días                  | Enviar mensaje programado a responsable y log automático     |
| Documento nuevo marcado como “URGENTE”     | Añadir entrada en Dashboard global + ícono sobresaliente     |
| Documentación pendiente por rol de socio    | Generar checklist + enviar notificación recurrente mensual   |

---

## 📤 Exportaciones y backups

- Exportación masiva de documentos por:
  - Fecha/categoría
  - Persona/módulo
  - Estado (vigente, caducado, pendiente)
- Listado en CSV: metadatos sin archivo para auditoría
- Backup externo: carpeta ZIP automática (si permiso habilitado)

---

## 🧪 Ejemplo de uso

> Un empleado de administración sube el contrato de prestación de servicios de limpieza externa con vigencia hasta fin de año.  
> El sistema registra la fecha de caducidad.  
> 15 días antes del vencimiento, el sistema envía un correo a dirección recordando la renovación.  
> La versión nueva puede reemplazar la anterior sin eliminar el historial.

---

## 📎 Recomendaciones técnicas

- Activar automatización para revisión puntual de documentación clave (anual)
- Cargar “plantillas” para documentos de uso recurrente (ej. modelos de declaración, actas…)
- Utilizar nombres de archivos normalizados (aaammdd_Tipo_Nombre.pdf)

---