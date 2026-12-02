# Bot de productos — aprendizajes

| Fecha | Qué pasó | Regla nueva |
|---|---|---|
| 02/12/2026 | Creación del bot. El dueño quiere testear y validar productos más rápido con todo el equipo de IA. | Pendiente que el dueño defina: ¿solo gatos o también perros?, dónde compra (China/AliExpress/importador/mayorista), presupuesto de test por producto y día del informe semanal. |

## Fuentes probadas desde el entorno (02/12/2026)
| Fuente | Estado |
|---|---|
| Búsqueda web (buscador de Claude) | ✅ funciona: devuelve títulos y links, sin unidades vendidas |
| catshop.com.ar | ✅ responde |
| API de Tiendanube (`cerebro/tiendanube.py`) | ✅ conectada (datos propios) |
| Mercado Libre: API (`api.mercadolibre.com`) y web (`listado.` / `www.mercadolibre.com.ar`) | ❌ bloqueado por la red del entorno |
| Amazon (más vendidos / movers & shakers) | ❌ bloqueado |
| TikTok Creative Center, AliExpress, Alibaba, CJ Dropshipping, Google Trends, Puppis | ❌ bloqueados |
| Biblioteca de anuncios de Meta (API `ads_archive`) | ❌ el token actual no tiene permiso (hay que verificar identidad en facebook.com/ads/library/api; igual para Argentina solo muestra anuncios políticos) |

Para habilitar: agregar hosts en la red del entorno (lo pide el bot con una tarjeta de aprobación cuando el dueño diga que sí). Mínimo recomendado: `api.mercadolibre.com`, `listado.mercadolibre.com.ar`, `www.mercadolibre.com.ar`.
