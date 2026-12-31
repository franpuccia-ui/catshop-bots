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
| 02/12/2026 | El dueño pasó sus primeras ideas: rascador interactivo 3 en 1 (ya está en la tienda; tiene la marca y 350 anuncios de la competencia guardados, pero le sale caro y en ML se vende a ~$13-14k), sticks de Matatabi (Mascotillas los vende muy bien) y alfombra rascadora para el sillón. Tiene "muchos productos en vista". | Ticket bajo está bien si deja la misma ganancia por pedido que el guante (anotado en CRITERIOS). Objetivo: duplicar la ganancia con un segundo producto. Los permisos de Mercado Libre se ven más adelante. |
| 02/12/2026 | Contenedor: el dueño lo frenó porque se encareció el costo por venta. Costo puesto: $19.975. Me interrumpió cuando hablé de "6.000 pedidos" porque pensó que estaba ejecutando pedidos. | Decir siempre que la descarga es de **solo lectura** ("leo el historial de pedidos, no toco nada") antes de correrla, y no tirar números sueltos sin explicar. Lección del contenedor: si sube el costo por venta, primero mirar creativos y CPM antes de bajar el precio. |
| 08/12/2026 | Rascador órgano 3 en 1: el dueño consiguió un proveedor local a ~$9.000 y no sabe el costo de China. Le parece caro. | Validar primero con poco stock del proveedor local y cotizar China solo si funciona. Con costo local, corte del test: costo por venta ≤ ~$13.500. |
| 09/12/2026 | Se habilitaron en la red del entorno (con OK del dueño) meli.la y los hosts de Mercado Libre. Igual no se puede leer ML: la web redirige a "verificación de cuenta" y la API pública ahora pide autorización (403 PolicyAgent). No se fuerza el bloqueo. | Para productos de ML pedirle al dueño el **nombre del producto y una captura** (precio, vendidos, fotos). Los links meli.la sí se resuelven y dan el número de publicación (MLA…). Leer ML de forma automática requeriría una app de Mercado Libre con token (pendiente, si el dueño lo quiere). |
| 14/12/2026 | El dueño eligió la alfombra rascadora 40×70 (costo $4.500, baja con cantidad) y pidió una oferta por packs como la del guante, copiando a las tiendas más escaladas. | Las ofertas nuevas se arman con la lógica del guante: el pack de 2 casi al precio de 1 y preseleccionado, 3 y 4 con regalos. Siempre con tabla de ganancia por pack y ROAS de equilibrio. |
| 14/12/2026 | Pidió sacar los regalos de la oferta de la alfombra rascadora. | **No incluir regalos en las ofertas** salvo que el dueño lo pida. Incentivar packs con el precio por unidad y el uso (más lugares de la casa). |
| 14/12/2026 | Aprobó la oferta de la alfombra rascadora. No quiere kits: la publicita como producto único; los selectores de packs y upsells los arma él. Va a buscar bajar el costo para tener más margen. | No proponer kits/combos para productos nuevos: producto único + packs del mismo producto. El pedido de landing va al bot de tienda (`tienda/pedido-*.md` + mensaje a su sesión). |
| 31/12/2026 | Calculé el equilibrio del canasto con comisión 9% y el dueño recordó que hay 3 cuotas sin interés. | Usar la **comisión real por mezcla de medios de pago (~10,7%)** y mostrar el peor caso (todo 3 cuotas, 12,6%). No usar el 9% genérico. |
| 31/12/2026 | Al dueño le entusiasma el canasto tejido porque se puede fabricar con su logo y serían los únicos en Argentina, y está validado afuera. | Priorizar productos que se puedan **fabricar con marca propia** (exclusividad + validados afuera). Al cerrar con un fabricante: etiqueta con logo, acuerdo de exclusividad y control de calidad por lote. |
