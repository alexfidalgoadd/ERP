# Módulo: Dashboard Principal (Inicio personalizado)

## 🧭 Descripción general

El dashboard (panel principal) ofrece a cada usuario una visión personalizada y visual de:

- Su actividad destacada (tareas, fichajes, avisos…)
- Eventos globales o por módulo (reuniones, incidencias abiertas…)
- KPIs configurables del sistema (miembros activos, gastos mensuales, productos bajo stock…)
- Accesos rápidos a áreas que más usa
- Documentos urgentes o próximos a caducar
- Widgets distribuidos por módulo y rol, reordenables por drag & drop

Es el “centro de operaciones” diario para administración, personal, dirección y otros perfiles clave.

---

## 🔧 Personalización por usuario

| Elemento                                | Descripción                                                                 |
|-----------------------------------------|-----------------------------------------------------------------------------|
| Drag & drop de bloques/widgets          | El usuario puede mover, ocultar o reorganizar los elementos de su tablero  |
| Toggles de visibilidad (activar/desactivar) | Cada widget puede ocultarse desde el panel                                                        |
| Widgets por módulo                      | Se crean automáticamente según permisos del usuario sobre cada módulo      |
| Filtros adaptables                      | Algunos widgets (ej. informes) permiten ajustar periodo/área/categoría     |

---

## 🔳 Tipos de widgets disponibles

Cada uno puede activarse/desactivarse por configuración visual:

### ↪ Datos dinámicos (KPIs)

| Widget                             | Módulo relacionado        | Descripción                                        |
|------------------------------------|---------------------------|----------------------------------------------------|
| Miembros activos / inactivos       | SOCIOS                    | Gráfico sencillo con totales actualizados          |
| Créditos medios por socio          | CREDITOS                  | Promedio disponible de saldo por perfil            |
| Ingresos vs. gastos del mes        | CONTABILIDAD              | Comparativa línea o barra                          |
| Horas fichadas hoy / semana        | PERSONAL                  | Individual o equipo, según permisos                |
| Productos en stock bajo            | INVENTARIO                | Contador con acceso directo al listado crítico     |

### 📋 Actividad del usuario

| Widget                             | Fuente                    | Descripción                                        |
|------------------------------------|---------------------------|----------------------------------------------------|
| Mis tareas o incidencias activas   | TAREAS_INCIDENCIAS        | Lista de 5 con estado, vencimiento y prioridad     |
| Últimos documentos para firmar     | DOCUMENTOS                | Alertas de documentos internos                     |
| Próximos turnos asignados          | PERSONAL                  | Calendario compacto o lista                        |
| Mis registros de fichaje           | PERSONAL                  | Últimos fichajes con horario validado              |

### 🔔 Avisos y alertas

| Widget                             | Fuente / Trigger          | Descripción                                        |
|------------------------------------|----------------------------|---------------------------------------------------|
| Automatizaciones con error         | AUTOMATIZACIONES           | Fallos recientes y botón de revisión rápida       |
| Alertas de vencimiento             | DOCUMENTOS / CONTABILIDAD  | Visualización por fecha de vencimiento próxima    |
| Avisos pendientes por validar      | VARIOS (firmas, bajas…)    | Shortcuts tipo bandeja de entrada                 |
| Eventos programados actuales       | GLOBAL / CALENDARIO        | Citas importantes o reuniones destacadas          |

### 🚪 Operaciones rápidas

| Widget                             | Acción rápida              | Comentario                                  |
|------------------------------------|----------------------------|---------------------------------------------|
| Registrar fichaje manual           | PERSONAL                   | Ideal para operativos sin NFC               |
| Alta rápida de socio               | MIEMBROS                   | Atajo limitado solo a perfiles admin        |
| Crear tarea / incidencia nueva     | TAREAS_INCIDENCIAS         | Visible a todo usuario con permisos         |
| Subir documento                    | DOCUMENTAL                 | Enlace contextual a su carpeta autorizada   |

---

## 📥 Notificaciones integradas

- Alertas en tiempo real integradas en el panel (sin refrescar)
- Íconos dinámicos con badge (n.º de mensajes, tareas pendientes…)
- Posibilidad de mostrar “urgente / importante” en rojo
- Soporte para notificaciones agrupadas y multilínea

---

## 📊 Widgets especiales para Dirección/Admin

| Widget avanzado                   | Descripción                                           |
|----------------------------------|-------------------------------------------------------|
| Informe global del día           | Fichajes, incidencias, ingresos, vencimientos         |
| Mapa de tareas abiertas por área | Visual tipo “kanban + estado”                         |
| Historial de automatizaciones    | Últimos 10 workflows disparados                       |
| Log de eventos por usuario       | Accesos, bloqueos, acciones sensibles                 |

---

## 🧩 Comportamiento técnico

| Componente                         | Tecnología sugerida         | Comentarios                                      |
|------------------------------------|-----------------------------|--------------------------------------------------|
| Diseño de widgets                  | Componente modular por módulo| Reutilizables, flexibles por tamaño              |
| Drag & drop                        | Integrado con almacenamiento | Guarda orden por usuario (DB o localStorage)     |
| Actualización de datos             | Websockets o polling        | Configurable por tipo de widget                  |

---

## 🧪 Ejemplo de uso

> Ana, coordinadora de RRHH, entra al sistema.  
> Su dashboard muestra:  
> - El resumen de fichajes del día  
> - Avisos de tareas en mantenimiento sin cerrar  
> - Los documentos de personal pendientes de firmar  
> - Dos automatizaciones fallidas la noche anterior  
> - Un botón “alta de nuevo empleado”  
> Puede reordenar todo; guarda su panel y lo verá igual cuando vuelva a acceder.

---

## 🔗 Integración con otros módulos

Cada módulo puede:

- Definir sus propios widgets
- Insertar notificaciones automáticas en el panel
- Llevar al usuario, desde el widget, a vistas filtradas del módulo correspondiente

Ejemplo:  
Número de productos bajo stock → clic → inventario con filtro aplicado = bajo stock.

---

## 🛠 Recomendaciones

- Mostrar solo widgets según permisos: si un usuario no tiene acceso a un módulo, no ve ningún widget relacionado
- Puede tener un botón “Restaurar a vista predeterminada”
- Ofrecer agrupación por sección: visual, operativo, económico, legal…

---