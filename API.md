# Módulo: API e Integraciones Externas

## 🧭 Descripción general

Este módulo proporciona acceso programático al ERP, permitiendo:

- Consumo de información desde aplicaciones externas (API REST)
- Integración con plataformas de terceros (Google Drive, Stripe, etc.)
- Recibir eventos vía webhooks de sistemas externos
- Interoperar con servicios automatizados (bots, dashboards, CRMs)
- Habilitar desarrollos de apps personalizadas (cliente propio, sistema móvil)
- Compatibilidad con automatizaciones (Make, Zapier, n8n, web apps internas…)

---

## 🌍 Protocolo y autenticación

| Elemento                            | Tecnología/protocolo         | Estado        |
|------------------------------------|------------------------------|---------------|
| API principal                      | RESTful JSON                 | ✅ Implementado |
| Autenticación                      | Token OAuth2 / JWT bearer    | ✅ Activo       |
| Control de permisos                | Basado en rol (token scope)  | ✅ Activo       |
| Seguridad                          | HTTPS + Header Auth obligatoria | ✅ Recomendado  |

Todas las comunicaciones deben realizarse sobre HTTPS. Los tokens tienen vigencia configurable y generan logs de uso por cliente.

---

## 📦 Endpoints disponibles

### 1. Soci@s

| Acción                        | URL                                   | Método | Requiere token |
|-------------------------------|----------------------------------------|--------|----------------|
| Listar socios                 | /api/socios                            | GET    | ✅              |
| Obtener detalles              | /api/socios/{id}                       | GET    | ✅              |
| Crear nuevo socio             | /api/socios                            | POST   | ✅              |
| Actualizar datos              | /api/socios/{id}                       | PUT    | ✅              |
| Consultar créditos            | /api/socios/{id}/creditos              | GET    | ✅              |

### 2. Inventario

| Acción                        | Endpoint                              | Método |
|-------------------------------|----------------------------------------|--------|
| Listar productos              | /api/productos                         | GET    |
| Obtener estado de stock       | /api/productos/{id}/stock              | GET    |
| Salida de producto vinculada  | /api/stock/dispensar                   | POST   |

### 3. Personal / Fichaje

| Acción                        | Endpoint                              | Método |
|-------------------------------|----------------------------------------|--------|
| Consultar fichajes            | /api/personal/{id}/fichajes            | GET    |
| Reportar fichaje externo      | /api/fichajes/manual                   | POST   |
| Ver turnos programados        | /api/personal/{id}/turnos              | GET    |

### 4. Documentos

| Acción                        | Endpoint                              | Método |
|-------------------------------|----------------------------------------|--------|
| Subir documento               | /api/documentos                        | POST   |
| Descargar por ID              | /api/documentos/{id}/archivo           | GET    |
| Listar documentos por módulo  | /api/documentos?origen=membresia      | GET    |

---

## 🛰 Webhooks (entrantes)

El ERP puede escuchar eventos externos (webhooks IN), como por ejemplo:

| Caso de uso                             | Descripción                               | URL receptora                     |
|-----------------------------------------|-------------------------------------------|-----------------------------------|
| Nueva compra desde pasarela externa     | Usar para recargar créditos automáticamente| /webhooks/pagos                   |
| Firma electrónica desde proveedor externo| Confirmar firma y actualizar documento     | /webhooks/firma-digital           |
| Confirmación de asistencia desde app    | Registrar asistencia externa               | /webhooks/asistencia              |

Los webhooks pueden autenticarse mediante clave compartida (HMAC) o header firmado.

---

## 🔁 Webhooks (salientes)

Tu ERP puede enviar eventos automáticos a plataformas externas:

| Evento                           | Datos enviados                       | Configuración desde UI |
|----------------------------------|--------------------------------------|--------------------------|
| Nueva tarea o incidencia creada | ID, descripción, prioridad, módulo   | ✅ Sí                   |
| Documento subido a miembro      | ID, tipo, visibilidad                | ✅ Sí                   |
| Fichaje registrado              | Usuario, hora, punto de acceso       | ✅ Sí                   |

---

## 📊 Logs y control de uso

- Cada llamada queda registrada:
  - Hora
  - Endpoint accedido
  - Token usado
  - Resultado (200, 401, 500...)
- Opcional: limitación por número de peticiones por hora (Rate-limiting)
- Cada token puede asociarse a un "sistema externo" (dashboard de integración)

---

## 🧪 Ejemplo de flujo

> Una app externa hace POST a `/api/fichajes/manual` con token válido.  
> El sistema valida hora y usuario, registra el fichaje, activa automatizaciones (si las hay: "avisar si fuera de franja"), y devuelve JSON con la respuesta.  
> Toda la actividad queda guardada en el log con trazabilidad completa.

---

## 📎 Recomendaciones

- Generar un token por sistema externo con permisos mínimos (principio de menor privilegio)
- Registrar webhook entrante con validación estructural y firmada
- No usar claves incrustadas, rotar regularmente
- Revisar logs de integración mensual si se vincula a servicios críticos

---

## 🔧 Futuras extensiones

| Funcionalidad                             | Estado      |
|-------------------------------------------|-------------|
| API GraphQL                               | 🔄 Estudio   |
| SDK cliente (Node.js / Python)            | 🔄 Preparado |
| Editor visual de flujos externos (UI)     | 🔄 Posible   |
| OAuth2 external client apps (App Portal)  | 🔄 Opcional  |