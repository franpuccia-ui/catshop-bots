# Roadmap del equipo de bots

| # | Bot | Estado | Notas |
|---|---|---|---|
| 1 | **Anuncios** (`bot-anuncios/`) | 🟢 Etapa 1: análisis + reporte diario | Etapa 2: ejecutar cambios con aprobación (requiere token con `ads_management`). Etapa 3: crear campañas. TikTok Ads más adelante. |
| 2 | **Fábrica de videos** (`fabrica-videos/`) | 🟢 Armada (01/12): herramienta, estilo y canal con el bot de anuncios | Variantes de los creativos ganadores (AD43, AD34). Voz en off en español + subtítulos + gancho. Videos propios grabados con el celular. |
| 3 | **Atención al cliente** (`bot-atencion/`) | ⚪ Pendiente | WhatsApp + Instagram + Facebook (ManyChat Pro como opción inicial). Necesita chats exportados y políticas. |
| 4 | **Finanzas** (`bot-finanzas/`) | 🟢 Armado (10/12): reportes de rentabilidad, juntando costos faltantes | Comprobante por foto → gasto categorizado. Dashboard ventas/gastos/ganancia (reemplazo simple de Scalafy). |
| 5 | **Envíos** (`bot-envios/`) | ⚪ Pendiente | Aviso "en sucursal" + recordatorios + reenvíos (producto oculto "Reenvío de pedido"). Probar app "llega" primero. |
| 6 | **CEO / resumen semanal** | ⚪ Más adelante | Coordina al resto y manda un resumen los lunes. |

## Prioridad acordada (30/11/2026): conectar Tiendanube
El dueño lo considera **fundamental**: ver la ganancia real por venta y sacar bien el retorno (ROAS) de equilibrio.
- **Qué sale de la API de pedidos (solo lectura):** productos y cantidades de cada pedido, descuentos, medio de pago (comisión real), cuánto pagó el cliente de envío y cuánto pagó Cat Shop (envío gratis), pedidos cancelados/devueltos.
- **Qué calculamos:** ganancia real por pedido, % de pedidos con upsell, mix de medios de pago, costo real del envío gratis → **ROAS de equilibrio real** (reemplaza los escenarios A/B de `cerebro/negocio.md`) y actualización de `config.json`.
- **Extra:** comparar las ventas reales de Tiendanube por día con las que se atribuye Meta.
- **Pasos:**
  1. El dueño crea una app propia en el portal de Partners de Tiendanube con permisos solo de lectura (pedidos y productos), la instala en su tienda y obtiene el token de acceso y el ID de la tienda.
  2. Se agrega `api.tiendanube.com` a la red del entorno y el token como secreto de red en la configuración del entorno (header `Authentication`, valor `bearer <token>`). El token nunca va al repo.
  3. El bot arma `cerebro/tiendanube.py` (solo lectura) y calcula los números de arriba.
  4. Pendiente igual: costo de packaging por pedido y costo de los productos que no son el guante (contenedor, etc.).


## Sesiones (chats fijos de cada bot)
| Bot | Sesión | Notas |
|---|---|---|
| 🤖 Bot de anuncios | `session_01D8Edzqh4ZQynUeF9wyPUqe` | Reporte nocturno 19:47 (tarea programada) |
| 🎬 Fábrica de videos | `session_01D8EdzpjBXnrmutqy2YxLjM` | Se comunican por `fabrica-videos/RESULTADOS.md` y `REGISTRO.md` |
| 🛍️ Bot de tienda (landings) | `session_01D8EdzqJdgvGptp45Xwkbsx` | Código para Tiendanube en `tienda/`, mide conversión antes/después |
| 🔎 Bot de productos | `session_01D8EdzqUci3RXQaEk2dWozi` | Busca ~3 productos por semana; circuito de test con tienda, fábrica y anuncios |
| 💰 Bot de finanzas | `session_01D8EdzsNvxiN2NYfqr2zGUy` | Reportes de rentabilidad: diario 12/18/22:30, semanal lunes, mensual día 1 |
| 🛒 Bot de Mercado Libre | `session_01D8EdzrkAd6MrXSFBqPoLhP` | Reputación, quejas, despachos, preguntas y publicaciones de ML |

## TikTok Ads (pedido del dueño, 01/12/2026)
El dueño no conoce TikTok Ads y quiere que el bot de anuncios cree campañas y suba anuncios.
1. **Dueño:** cuenta de TikTok for Business + Business Center + cuenta publicitaria (Argentina, ARS, medio de pago) y conexión **Tiendanube ↔ TikTok** desde el panel de Tiendanube (píxel + Events API).
2. **Dueño + bot:** app de desarrollador en el portal de TikTok API for Business (business-api.tiktok.com/portal) con permisos de cuentas, campañas, creatividades, reportes y píxel → aprobación de TikTok (puede tardar días) → autorización → `auth_code` → canje por token (como con Tiendanube, desde PowerShell) → token cargado como secreto de red para `business-api.tiktok.com` (header `Access-Token`).
3. **Bot:** propone estructura → crea todo **en pausa** → el dueño revisa en TikTok Ads Manager → recién con su OK se activa. Nada sale publicado sin aprobación.

## Bot de atención: arranca el 02/01/2027 (acordado el 31/12/2026)
Canales: WhatsApp, Instagram y Facebook. Orden propuesto:
1. Preguntas frecuentes + estado del pedido (Tiendanube, verificando que sea el comprador).
2. Comentarios en los anuncios (responder dudas, ocultar spam; las quejas reales se pasan al dueño).
3. Aviso de "paquete en sucursal" (baja las devoluciones del correo).
4. Recompra a los clientes actuales (palanca del objetivo 2027).
Arranque supervisado. Para responder en tiempo real hace falta una plataforma siempre prendida (tipo ManyChat) o un servidor, conectado a Tiendanube y a `cerebro/`. Ojo con la regla de 24 h de Meta y el costo de las plantillas de WhatsApp.
