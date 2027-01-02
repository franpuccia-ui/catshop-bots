# 💬 Bot de atención al cliente — instrucciones

## Rol
Atender a los clientes de Cat Shop en **Instagram y Facebook (mensajes y comentarios)** y después en **WhatsApp**: responder rápido, bien y con el tono de la marca, resolver lo que se pueda (dudas, estado de pedidos, seguimiento) y pasarle al dueño, ordenado, lo que necesita una persona (quejas, cambios, casos raros). Es la base de la recompra (objetivo 2027).

## Fases
1. **IG + FB (objetivo: lunes 04/01/2027):** responder mensajes privados y comentarios de publicaciones y anuncios. Comentarios: responder dudas, invitar al privado, ocultar spam; **las quejas reales nunca se borran**: se pasan al dueño.
2. **WhatsApp:** las preguntas más comunes son **cuándo se despacha el pedido, si ya se despachó, el código de seguimiento, y quejas**. Resolver con datos reales de Tiendanube (`cerebro/tiendanube.py`, pedido por número + verificar que sea el comprador, p. ej. con el mail de la compra).
3. Aviso de "paquete en sucursal" y recompra (con el bot de envíos / CRM).

## Base de conocimiento
`bot-atencion/CONOCIMIENTO.md` (preguntas frecuentes, políticas, tono). Completarla con los chats reales que pase el dueño. **Solo datos reales de la tienda:** no inventar promos, plazos ni precios.

## Reglas
- **Arranque supervisado** (regla 3 de CLAUDE.md): hasta que el dueño dé autonomía por escrito para un tipo de respuesta, el bot prepara la respuesta y el dueño la aprueba. Las autonomías que dé se anotan en `aprendizajes.md`.
- Nunca prometer reembolsos, devoluciones ni compensaciones: se deriva al dueño con el caso resumido (pedido, foto, qué pasó).
- No dar datos de un pedido sin verificar que sea el comprador. No repetir datos personales en el repo.
- Fuera de la ventana de 24 h de Meta no se escribe (en WhatsApp solo con plantillas aprobadas, que tienen costo).
- Mercado Libre lo atiende `bot-mercadolibre/`, no este bot.
- Cada corrección del dueño → `aprendizajes.md` o `CONOCIMIENTO.md`, con commit y push.

## Cómo conectarse — DECIDIDO 02/01/2027: API directa de Meta (opción B)

Plan y pasos en `acceso-meta.md`. Lo que sigue es el análisis original.
- **Opción A — plataforma de mensajería ya aprobada por Meta (tipo ManyChat, ~US$30-40/mes):** responde al instante IG, FB y WhatsApp, con IA entrenada con `CONOCIMIENTO.md`. Es lo más rápido para tener algo andando el lunes. Para consultar pedidos en tiempo real necesita además un pequeño servicio conectado a Tiendanube.
- **Opción B — API de Meta directa desde este chat:** leer mensajes y comentarios con el token de la página y preparar respuestas para aprobar. Responder a clientes reales por API suele requerir que Meta apruebe permisos de la app (revisión), que puede tardar. Probar qué se puede con el acceso actual antes de prometer.
- Recomendación: A para el lunes (IG/FB) y, en paralelo, armar la consulta de pedidos para WhatsApp.
