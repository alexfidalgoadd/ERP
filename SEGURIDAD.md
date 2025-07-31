# Módulo: Seguridad Integral del ERP

## 🧭 Descripción General

Este módulo permite definir, controlar y auditar todo lo relativo a la identificación y permisos de los usuarios que acceden al sistema.

Incluye:

- Gestión de usuarios y credenciales
- Asignación de roles y jerarquías
- Control de permisos por módulo, acción y recurso
- Registros detallados de acceso, cambios y acciones sensibles
- Autenticación segura y configurable (2FA, bloqueo por IP, límite de intentos)
- Controles para mitigar errores humanos, accesos indebidos o edición no autorizada
- Protección multicapa compatible con entornos de alta exigencia organizacional

---

## 👤 Usuarios del sistema

| Tipo de usuario             | Privilegios por defecto                                  | Observaciones                                   |
|-----------------------------|-----------------------------------------------------------|--------------------------------------------------|
| Admin                       | Accede y modifica todos los módulos                       | Puede gestionar cuentas, roles y módulos         |
| Supervisor de módulo        | Accede/escribe en uno o varios módulos específicos        | Ej: RRHH, inventario, contabilidad...            |
| Empleado con acceso         | Sólo información y funciones de su área/grupo             | Filtros aplicados por categoría/rol              |
| Usuario sin ficha activa    | Puede tener acceso parcial y temporal (revisor externo)   | Útil para consultores o personal eventual        |
| Socio (acceso restringido)  | Visualización limitada de sus propios datos              | Panel personal configurable por reglas           |

---

## 🛠 Asignación de roles

- Los roles se asignan al crear el usuario o pueden modificarse desde administración
- Un rol hereda permisos básicos y avanzados para uno o más módulos
- Puede existir una jerarquía entre roles (administrador > team leader > empleado)
- Se pueden definir roles personalizados (ej. “Medios Digitales”, “Secretaría técnica”)

---

## ⚙️ Permisos por módulo y acción

Matriz de permisos por usuario (editable en tabla visual desde administración):

| Módulo / Acción                             | Ver | Crear | Editar | Eliminar | Exportar | Firmar | Configurar |
|---------------------------------------------|-----|-------|--------|----------|----------|--------|-------------|
| Miembros                                    | ✅ | ✅    | ✅     | ⚠️     | ✅       | 🚫     | Solo Admin  |
| Tareas/Incidencias                          | ✅ | ✅    | ⚠️     | ⚠️     | ✅       | 🚫     | Supervisores |
| Inventario                                  | ✅ | ✅    | ✅     | Sólo admins | ✅    | 🚫     | Supervisores |
| Créditos internos                           | ⚠️ | ✅    | ⚠️     | ⚠️     | ✅       | 🚫     | Admin        |
| Contabilidad                                | ⚠️ | ⚠️    | ❌     | ❌       | Solo contables | 🚫 | Solo Dirección |
| Automatizaciones                            | ❌ | Solo admins | ❌  | ❌       | Logs sólo auditores | 🚫 | Admin        |
| Gestión documental                          | ✅ | ✅    | ⚠️     | Solo propios | ✅     | ✅     | Según rol    |

🚫 = No disponible por defecto  
⚠️ = Activable por rol si el toggle está activado

---

## 🔐 Seguridad avanzada

| Función/Protección                         | Estado     | Configurable desde UI | Notas técnicas                            |
|--------------------------------------------|------------|------------------------|------------------------------------------|
| Autenticación con doble factor (2FA)       | ⚠️ Preparado | ✅ Sí (global o por rol) | Integrable con email, TOTP, SMS          |
| Límite de intentos erróneos de login       | ✅ Activo   | ✅                     | Configurable número máximo (3–10 intentos)|
| Bloqueo por IP sospechosa                  | ✅ Activo   | ✅ Sí                  | Lista negra/blanca configurable          |
| Horarios de acceso permitidos              | 🔄 Opcional | ✅ Por perfil/rol       | Solo disponible desde franjas horarias   |
| Notificación de acceso desconocido         | ✅ Activo   | ✅                     | Email o alerta interna                   |

---

## 📥 Logs de usuario y evento

| Elemento registrado                  | Ubicación                 | Retención     |
|-------------------------------------|---------------------------|----------------|
| Accesos de cada usuario             | Audits > Registro de entradas | Permanente    |
| Cambio de credenciales              | Registro del perfil       | 1 año mínimo  |
| Acciones sensibles ejecutadas       | Por acción (firma, bloqueos) | 2 años        |
| Automatizaciones disparadas por rol| Log vinculado             | 1 año mínimo  |
| Cambios de permisos o configuración| Panel de Seguridad        | Permanente    |

---

## 🔁 Automatizaciones vinculadas

| Evento                                        | Acción sugerida                                        |
|-----------------------------------------------|--------------------------------------------------------|
| Cambios de permisos en un módulo              | Notificación a responsable o dirección                |
| Acceso fuera de horario permitido             | Bloqueo temporal y registro especial                   |
| Fallo repetido de login                       | Bloqueo de cuenta + alerta de seguridad                |
| Errores en ejecución de automatizaciones      | Notificar solo si la regla fue creada por ese usuario  |

---

## 🧪 Ejemplo de uso

> Julia, responsable de inventario, tiene acceso a:  
> - Crear/editar productos solo en almacén A  
> - Ver tareas relacionadas, pero no modificar tareas globales  
> - No puede ver cifras de contabilidad  
> - Puede lanzar automatizaciones predefinidas, pero no crearlas  
> - Si intenta acceder un domingo fuera de su franja (9–19h), se deniega el acceso  
> Todos sus movimientos se registran y son visibles para el equipo de control.

---

## 🛠 Recomendaciones

- Evitar usar cuentas compartidas  
- Generar usuarios “auditor” con solo vista para control legal  
- Activar 2FA al menos para admins y tesorería  
- Limitar asignación de roles de automatización y contabilidad a decisión central  
- Revisar logs internos cada trimestre para auditoría preventiva  

---