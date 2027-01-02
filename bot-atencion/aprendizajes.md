# Bot de atención — aprendizajes

| Fecha | Qué pasó | Regla nueva |
|---|---|---|
| 02/01/2027 | Creación. El dueño quiere arrancar por IG y FB (mensajes y comentarios) y después WhatsApp (muchas preguntas de despacho, seguimiento y quejas). Objetivo: listo ~lunes 04/01. | Arranque supervisado. Prioridad: FAQ + estado de pedido + comentarios. |
| 02/01/2027 | Prueba de acceso a Meta (solo lectura). El token actual es el del bot de anuncios (`ads_read`): solo se leen comentarios de IG en anuncios. No hay acceso a mensajes, comentarios de FB ni publicaciones orgánicas. Detalle en `acceso-meta.md`. | No prometer lectura de bandeja ni respuestas por API hasta tener token de página con permisos de mensajería. |
| 02/01/2027 | El dueño eligió la **API directa de Meta** (opción B), aunque tarde más. Descarta por ahora la plataforma tipo ManyChat. | Armar la conexión por API: token de usuario del sistema con la página Cat Shop e IG asignados + permisos de páginas, IG y mensajería; después la revisión de la app para los mensajes de clientes reales. Ver `acceso-meta.md`. |
