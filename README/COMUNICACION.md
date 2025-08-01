# Módulo: Comunicación Interna y Notificaciones

## 🧭 Descripción General

Este módulo permite gestionar y centralizar toda la comunicación escrita dentro del ERP, de forma segmentada, trazable y no invasiva. Sustituye chats dispersos, emails sueltos o canales externos desorganizados.

Incluye:

- Mensajes internos tipo "bandeja de entrada"
- Avisos o notificaciones según eventos, automatizaciones o reglas
- Circulares o anuncios generales visibles por perfil o globalmente
- Comentarios dentro de tareas, documentos o fichas
- Seguimiento del estado de lectura (leído/no leído)
- Permisos por rol, grupo y tipo de destinatario
- Sincronización con el dashboard y alertas laterales in-app

---

## 💬 Tipos de comunicación soportada

| Tipo                     | Origen                 | Público objetivo                   | Estado     |
|--------------------------|------------------------|-------------------------------------|------------|
| Avisos automáticos       | Módulos, workflows     | Depende de regla (ej. RRHH, admin)  | ✅ Activo   |
| Mensajes internos        | Usuario → usuario/grupo| Punto a punto o áreas específicas   | ✅ Activo   |
| Circulares globales      | Dirección/admin         | Todos o grupos configurables        | ✅ Activo   |
| Notificaciones silenciosas| Sistema                | En segundo plano                    | ✅ Activo   |
| Adjuntos con mensaje     | Manual                  | Incluye archivo/documento           | ✅ Activo   |
| Comentarios en tareas    | Módulo tareas           | Equipos relacionados                | ✅ Activo   |

---

## 📬 Bandeja de entrada del usuario

Cada usuario tendrá acceso a una vista de mensajes clasificados:

- Entrantes dirigidos por nombre, grupo o rol
- Historial de mensajes enviados
- Filtro por estado (leído, sin leer, archivado)
- Adjuntos vinculables con previsualización
- Enlace directo a la entidad si viene de otra acción (ej. “mi ficha”, “tarea X”)

---

## 🔔 Tipos de avisos automáticos

Ejemplos concretos de notificaciones disparadas por reglas o eventos:

| Evento                                         | Destinatario(s)                       | Canal             |
|-----------------------------------------------|----------------------------------------|-------------------|
| Documento con caducidad próxima               | Responsable del módulo                 | Notificación + email |
| Tarea vencida sin cerrar                      | Responsable/asignado                   | Notificación      |
| Socio alcanza límite de dispensación mensual  | Equipo de recepción                    | Notificación      |
| Automatización fallida                        | Creador + administrador global         | Notificación      |
| Nueva solicitud de turno                      | Responsable de personal                | Bandeja + correo  |
| Circular de Junta Directiva                   | Todos los socios con acceso al sistema | Banner + bandeja  |

---

## 🧩 Integración con módulos

| Módulo                    | Integración                        |
|---------------------------|-------------------------------------|
| MIEMBROS                  | Envío de mensajes a uno o varios socios |
| INVENTARIO                | Alertas automáticas por stock bajo o caducidad |
| PERSONAL                  | Avisos por turno, fichaje, firma o ausencias |
| DOCUMENTAL                | Recordatorios de revisión/documentos vencidos |
| TAREAS                    | Comentarios y avisos por cambio de estado |
| AUTOMATIZACIONES          | Notificaciones por fallo o ejecución |

---

## ⚙️ Configuraciones por usuario

| Opción                                       | Estado inicial | Configuración desde UI |
|---------------------------------------------|----------------|-------------------------|
| Activar recepción de avisos por email       | ✅ Activo      | Sí (por tipo de aviso)  |
| Avisos en app solo en horario laboral       | 🔄 Opcional     | Sí                     |
| Marcar mensajes leídos automáticamente      | ✅ Activado    | Ajustable              |
| Mostrar banner de circulares en el dashboard| ✅ Activado    | Desactivable por perfil|

---

## 🔐 Permisos y visibilidad

| Acción                       | Rol mínimo por defecto | Configurable desde UI |
|------------------------------|-------------------------|------------------------|
| Enviar aviso a usuarios      | Admin / Supervisores    | ✅                    |
| Enviar mensaje individual    | Todos (limitado)        | ✅                    |
| Enviar circular general      | Solo administración     | ✅                    |
| Ver historial de mensajes    | Emisor + receptor (solo) | ✅                   |
| Eliminar mensajes pasados    | ❌ (solo auto-archivar)  | No                    |

---

## 📊 Historial de comunicación

- Registro completo (no editable) de:
  - Fecha de envío
  - Autor
  - Destinatarios
  - Asunto y cuerpo
  - Estado de lectura

- Exportable por usuario, perfil o calendario

---

## 🧪 Ejemplo de uso

> Dirección redacta una circular con nuevas normas de acceso.  
> Añaden archivo PDF y seleccionan: “todos los socios activos”.  
> El mensaje aparece con banner en Dashboard y en la bandeja de entrada personal de cada socio.  
> Al leer, se marca como leído y se registra en el log de comunicación.  

---

## 🧠 Recomendaciones

- Activar resumen semanal de comunicaciones no leídas
- Usar etiquetas o colores para clasificar tipos de mensaje
- Configurar permisos para evitar spam o avisos duplicados
- Aprovechar enlaces directos a módulos afectados (tareas, documentos…)

---