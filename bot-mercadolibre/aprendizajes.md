# Aprendizajes del bot de Mercado Libre

| Fecha | Qué pasó / qué estuvo mal | Regla nueva |
|---|---|---|
| 31/12/2026 | Se crea el bot a pedido del dueño: reputación amarilla, ventas en baja, quiere escalar ML. | Prioridad 1: diagnóstico de reputación y quejas. Nada se publica ni se responde sin OK. |
| 31/12/2026 | Diagnóstico inicial: la reputación es **naranja** (`2_orange`), no amarilla. Demoras 15,8% (la mayoría con `drop_off` del 2 al 15/11) y reclamos 2,05% (4 de 7 por "no cumple la publicación": el guante llega sin la marca Catshop). | Leer el nivel exacto de `/users/47326466` (`level_id`). Para ver qué reclamos cuentan usar `/post-purchase/v1/claims/{id}/affects-reputation`; los reclamos con `resource: payment` son de Mercado Pago (tienda) y no cuentan para ML. Demoras: `/shipments/{id}/sla`. |
