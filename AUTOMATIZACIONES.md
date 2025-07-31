# Módulo: Automatizaciones / Workflows

## 🧭 Descripción General

El módulo de automatizaciones convierte el ERP en un sistema reactivo e inteligente, eliminando tareas manuales repetitivas al permitir que una acción, evento o condición active otras acciones automáticas.

Dispone de:

- Motor visual de reglas con lógica condicional (tipo “si esto ocurre → entonces haz aquello”)
- Integración con todos los módulos: socios, tareas, financiero, inventario, documental, fichaje…
- Simulación de reglas (modo prueba sin impacto)
- Control de errores y fallos operativos
- Logs completos de ejecución por regla
- Control de permisos por módulo, regla o rol
- Editor visual low-code con lógica encadenada y drag & drop

---

## 🏗 Tipos de automatización soportadas

| Tipo                          | Descripción                                                       | Estado |
|-------------------------------|---------------------------------------------------------------------|--------|
| Por evento (“trigger”)        | El sistema escucha un suceso (alta, baja, gasto nuevo…)           | ✅     |
| Por condición interna         | Al cumplirse condiciones específicas en el sistema                | ✅     |
| Por temporizador              | Programadas por fecha/hora exacta o cron (“cada lunes a las 8h”)  | ✅     |
| En lote (“bulk processing”)   | Aplicadas a múltiples registros a la vez                           | ✅     |
| Encadenadas/encapsuladas      | Una automatización puede lanzar otra (sub-workflows)              | ✅     |
| Manuales desde UI             | Lanzables mediante botón “ejecutar ahora”                          | ✅     |

---

## 🖥 Editor visual

- Lógica de flujos basada en nodos con drag & drop
- Pasos encadenables (trigger → condición → acción)
- Cada paso se puede activar/desactivar con toggle
- Vista de simulación y preejecución disponible
- Galería de recetas y plantillas activables sin configuración

---

## 📋 Componentes de una automatización

| Componente       | Tipo        | Descripción                                                                 |
|------------------|-------------|-----------------------------------------------------------------------------|
| Disparador       | Evento      | Qué observa el sistema (alta, documentación vencida, gasto generado…)     |
| Condiciones      | Filtrado    | Lógica estructurada (todos / alguno / ninguno / no ocurre…), combinable    |
| Acciones         | Ejecución   | Crear tarea, notificar, enviar email, lanzar API, bloquear algo…           |
| Rango de ejecución | Horario    | Puede limitarse a horarios, días, periodos específicos                     |
| Registro/log     | Sistema     | Guarda cada ejecución, resultado, responsable                              |
| Estado de regla  | Toggle      | Activada / Desactivada / Simulación                                        |

---

## 🧪 Simulación de reglas antes de activarlas

| Función                          | Activada | Notas                                                            |
|----------------------------------|----------|------------------------------------------------------------------|
| Modo simulación                  | ✅       | Permite ejecutar sin impacto, solo muestra qué ocurriría         |
| Resultados detallados           | ✅       | Muestra triggers cumplidos, acciones previstas                   |
| Análisis condicional             | ✅       | Diagnóstico de qué haría el sistema en el contexto actual        |

---

## ⚙️ Acciones disponibles

| Acción                            | Detalles                            |
|-----------------------------------|-------------------------------------|
| Enviar notificación interna       | A usuarios, grupos, responsables     |
| Enviar correo electrónico         | Plantillas configurables             |
| Crear tarea o incidencia          | Con campos precargados               |
| Cambiar estado (registro, usuario)| Ej: bloquear acceso, reducir stock  |
| Ejecutar solicitud web externa    | Webhook con payload dinámico        |
| Añadir tag o metadata a entidad   | Para futuras búsquedas y filtros     |
| Ejecutar otra automatización      | Encadenamiento parcial o completo   |

---

## 📡 Integración con APIs externas

| Funcionalidad                          | Estado     | Descripción                                                                                |
|----------------------------------------|------------|--------------------------------------------------------------------------------------------|
| Enviar POST/GET hacia APIs externas     | ✅         | Webhook con headers y payload personalizado                                               |
| Autenticación                           | ✅         | Soporte para OAuth2, API key, Bearer token según configuración                           |
| Recibir eventos externos (webhooks IN) | 🔄 Preparado | Permite recibir y responder a eventos Push externos (por ej: Stripe, Google Forms…)      |
| Registro de cada petición              | ✅         | Incluye respuesta del servidor remoto en el log                                           |

---

## 🔥 Control de errores y notificaciones

| Función                                 | Estado | Configurable |
|----------------------------------------|--------|--------------|
| Notificar error de automatización      | ✅     | ✅           |
| Mostrar causa técnica                  | ✅     | ✅           |
| Reintento automático (si falla una vez)| 🔄     | ✅           |
| Notificar si no se cumplió condición   | ✅     | ✅           |
| Dashboard de errores                   | ✅     | Sí (con badge rojo por regla fallida) |

Ejemplo de mensaje:  
❌ Automatización “Stock bajo en productos críticos” falló.  
Causa: error 403 en webhook externo. Último intento: 10:53h. Acción ignorada.

---

## 🔐 Permisos

| Acción                                        | Requiere rol            | Configurable |
|-----------------------------------------------|-------------------------|--------------|
| Crear/modificar automatizaciones              | Admin o perfil autorizado | ✅           |
| Activar/desactivar cualquier regla             | Solo admins             | ✅           |
| Acceder a log de ejecuciones                  | Admin / Auditoría       | ✅           |
| Ejecutar manualmente una automatización       | Autorizado por módulo   | ✅           |
| Clonar, importar o exportar workflows         | Admin                   | ✅           |

---

## 📝 Logs detallados (por automatización)

| Registro                 | Tipo         | Notas                                        |
|--------------------------|--------------|----------------------------------------------|
| Fecha/hora               | Timestamp    | Cada vez que se ejecuta                      |
| Resultado                | Éxito / Falla| Visible en lista y badge                     |
| Condiciones verificadas  | ✔ / ✘        | Cuáles se cumplieron                         |
| Acciones lanzadas        | Texto        | Qué se hizo, a quién afectó                  |
| Usuario que originó evento| Usuario/ref | Si aplica (manual o indirecto por módulo)    |

---

## 📤 Ejemplos de uso

1. Cuando se crea una incidencia con prioridad “crítica” →  
🔁 Se genera tarea para mantenimiento, se notifica a dirección y se marca como “alta prioridad” en el inventario si hay producto vinculado.

2. Si un socio llega al 90% de su límite mensual de dispensas →  
📨 Se le envía aviso y al staff de recepción.

3. Al generarse un resumen mensual de personal →  
📎 Se notifica a RRHH con enlace para su firma digital.

4. Todos los lunes a las 07:00 →  
✅ Se envían tareas programadas de la semana por email al equipo técnico.

---

## 📦 Exportación, plantillas & simulaciones

| Característica                      | Estado     |
|------------------------------------|------------|
| Exportar reglas a JSON o YAML      | ✅         |
| Importador de plantillas           | ✅         |
| Clonado de regla existente          | ✅         |
| Galería de recetas predefinidas    | ✅         |
| Simulación por “play” (botón test) | ✅         |

---

## 🧩 Conexiones con otros módulos

- Se integran directamente con:  
  [SOCIOS](MIEMBROS.md), [INVENTARIO](INVENTARIO.md), [PERSONAL](PERSONAL.md), [TAREAS_INCIDENCIAS](TAREAS_INCIDENCIAS.md), [DOCUMENTOS](DOCUMENTAL.md), [DASHBOARD](DASHBOARD.md), [API](API.md)

---

## 📎 Recomendaciones

- Utilizar nombres descriptivos: "Aviso falta recurso crítico", no "Regla 14"
- Agrupar automatizaciones por tipo, módulo o frecuencia
- Usar modo simulación antes de activar flujos críticos
- Documentar cada flujo customizable con fecha y responsable

---