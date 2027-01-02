# Acceso a Meta — prueba del 02/01/2027 (solo lectura)

Token actual (el que inyecta el proxy): usuario de sistema **"Bot anuncios"**, permisos **`ads_read` + `public_profile`**. Es el token del bot de anuncios, no uno de atención.

- Página de Facebook **Cat Shop**: `441607229253420`
- Instagram **@catshoparg**: `17841478373071168` (vinculado a esa página)

| Qué | ¿Funciona? | Detalle |
|---|---|---|
| Identificar página e IG de Cat Shop | ✅ | vía creativos de los anuncios (`actor_id`, `instagram_user_id`) |
| Comentarios de IG en **anuncios** | ✅ | `/{ig_media_id}/comments` (texto, fecha, respuestas). Ej.: un anuncio con 28 comentarios; hay uno del 28/12 ("¿Dónde lo venden?") sin responder. |
| Datos del perfil de IG / publicaciones orgánicas de IG | ❌ | falta `instagram_basic` |
| Datos de la página de FB / publicaciones / comentarios de FB | ❌ | falta `pages_read_engagement` y `pages_read_user_content` |
| Bandeja de mensajes (Messenger e IG Direct) | ❌ | exige **token de página** + `pages_messaging` / `instagram_manage_messages` |
| Responder / ocultar comentarios, contestar mensajes | ❌ (y no se probó: regla de arranque supervisado) | exige `pages_manage_engagement`, `instagram_manage_comments`, mensajería |

## Qué haría falta para la vía API directa
Un token de **página** de Cat Shop (usuario de sistema con la página asignada en el Business Manager) con: `pages_show_list`, `pages_read_engagement`, `pages_read_user_content`, `pages_manage_engagement`, `pages_messaging`, `instagram_basic`, `instagram_manage_comments`, `instagram_manage_messages`. Si la app es del propio negocio y el dueño es admin, en modo desarrollo funciona para sus propias cuentas; para uso estable puede pedir verificación del negocio / revisión de la app.
