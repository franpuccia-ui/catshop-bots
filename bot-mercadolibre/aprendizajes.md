# Aprendizajes del bot de Mercado Libre

| Fecha | Qué pasó / qué estuvo mal | Regla nueva |
|---|---|---|
| 31/12/2026 | Se crea el bot a pedido del dueño: reputación amarilla, ventas en baja, quiere escalar ML. | Prioridad 1: diagnóstico de reputación y quejas. Nada se publica ni se responde sin OK. |
| 31/12/2026 | Diagnóstico inicial: la reputación es **naranja** (`2_orange`), no amarilla. Demoras 15,8% (la mayoría con `drop_off` del 2 al 15/11) y reclamos 2,05% (4 de 7 por "no cumple la publicación": el guante llega sin la marca Catshop). | Leer el nivel exacto de `/users/47326466` (`level_id`). Para ver qué reclamos cuentan usar `/post-purchase/v1/claims/{id}/affects-reputation`; los reclamos con `resource: payment` son de Mercado Pago (tienda) y no cuentan para ML. Demoras: `/shipments/{id}/sla`. |
| 31/12/2026 | El dueño aprobó los recordatorios y pidió que el de despachos **Flex** sea a las 12 h del mediodía. | Flex se recuerda a las 12 h; agencia/colecta a las 13:30 (límite 17 h). |
| 31/12/2026 | El dueño mandó fotos del guante real: dorso de malla negra con tira amarilla, palma de tejido gris de dos tonos y borde negro (la etiqueta blanca es de la bolsa). | **No sacar "CatShop" de los títulos.** Las fotos de las publicaciones se rehacen iguales (mismo estilo, sin cambios de diseño) pero mostrando este guante. |
| 31/12/2026 | Sin créditos en Higgsfield, el dueño pidió hacer las fotos "acá". | Las fotos se editan localmente con `herramientas/quitar_panel.py` (OpenCV): se saca solo lo que no coincide con el producto real y se mantiene el estilo. Mostrar antes/después y esperar OK antes de subir. |
