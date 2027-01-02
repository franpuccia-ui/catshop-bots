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

## Plan API directa (decidido 02/01/2027)
1. **Dueño — Business Manager:** al usuario del sistema "Bot anuncios" asignarle la página Cat Shop (mensajes, contenido, moderación) y la cuenta de IG @catshoparg.
2. **Dueño — app de Meta (developers.facebook.com):** sumar los productos Messenger, Instagram y Webhooks, y una URL de política de privacidad (puede ser una página de la tienda).
3. **Dueño — token nuevo** del mismo usuario del sistema, sin vencimiento, con `ads_read` (para no romper al bot de anuncios) + `business_management`, `pages_show_list`, `pages_read_engagement`, `pages_read_user_content`, `pages_manage_engagement`, `pages_manage_metadata`, `pages_messaging`, `instagram_basic`, `instagram_manage_comments`, `instagram_manage_messages`. Se carga en el formulario seguro del entorno (secreto de graph.facebook.com), nunca en el chat ni en el repo.
4. **Bot:** probar lectura de comentarios de FB e IG, publicaciones y bandeja. Preparar respuestas para aprobar.
5. **Revisión de la app (acceso avanzado):** con acceso estándar, la API de mensajes solo funciona con personas que tienen un rol en la app. Para leer y responder mensajes de clientes reales hacen falta la verificación del negocio y la revisión de la app (video de uso + explicación). Calcular de 1 a 4 semanas.
6. **Respuesta al instante:** requiere un pequeño servidor siempre prendido que reciba los avisos (webhooks) de Meta. Este chat no está prendido todo el tiempo.

**Realista para el lunes 04/01:** con el token nuevo, leer comentarios de FB e IG y preparar respuestas para que el dueño las apruebe. Los mensajes privados, cuando salga la revisión.
