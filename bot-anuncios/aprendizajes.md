# Bot de anuncios — aprendizajes

Correcciones del dueño y reglas que surgen de ellas. Tienen prioridad sobre `INSTRUCCIONES.md`.

| Fecha | Qué pasó | Regla nueva |
|---|---|---|
| 30/11/2026 | Inicio del bot. | La cuenta "Royal Pets" (`act_1387768889073714`) es la de Cat Shop; no hay que cambiarle el nombre. |
| 30/11/2026 | El dueño decide con los últimos 4-5 días y la frecuencia, no con 7 días. | Juzgar anuncios con 5 días completos (`dias_decision_anuncios`). No recomendar apagar un anuncio con frecuencia baja y retorno ≥ 1,7 solo por ser caro. |
| 30/11/2026 | Vuelve el testeo con campañas de $30k. | Los creativos nuevos van a campañas de $30k, no a la Madre. Recomendar apagar en la Madre solo lo que pierde plata o gasta sin vender. |
| 30/11/2026 | Se propuso cambiar precios/packs copiando a la competencia. | **La oferta NO se toca** (decisión del dueño). Con esta oferta llegó a tener ventas a $8-9k y margen de 25-30%. El foco para bajar el costo por venta son los anuncios/creativos, no la oferta. |
| 30/11/2026 | El bot sugirió apagar AD86 por CTR bajo (0,67) con solo ~1.200 impresiones y $8.400 gastados en toda su vida. El dueño lo cuestionó. | **No recomendar apagar un anuncio con "POCOS DATOS"**, ni por CTR ni por nada. Respetar siempre el umbral: ~$25.000 gastados sin vender, o 3+ ventas con retorno < equilibrio. Si Meta casi no le da gasto, apagarlo no ahorra nada. |
| 30/11/2026 | El dueño se arrepintió de volver a las campañas de $30k: no le convencen. | Los anuncios nuevos van a la Madre y se apaga lo que está mal para que Meta reparta. **Si a los 3 días un anuncio nuevo gastó < ~$10.000, se cumple la condición acordada para pasar a campañas de testeo de $30k**: avisarlo con números. |
| 1/12/2026 | Había dos versiones en la estrategia (condición para pasar a $30k vs. todo en la Madre). | **Por ahora todo en la CBO Madre, aunque no les dé presupuesto a los nuevos.** No proponer campañas de $30k ni conjunto de testeo hasta que el dueño lo vuelva a plantear. |
| 01/12/2026 | AD01 promete "cepillo a vapor de regalo", promo que ya no está vigente. El dueño decide dejarlo así y se ocupa él (sin quejas hasta ahora). | No insistir con apagar o cambiar AD01 por eso. En pedidos a la fábrica, no usar promos vencidas en anuncios nuevos. |
| 02/12/2026 | Los anuncios se frenaron de 19 a 22 h por falta de pago y el bot no lo detectó en el reporte de las 20 h. | El reporte chequea el estado de la cuenta y las horas recientes sin gasto, y lo pone arriba de todo como alerta ⚠️. |
| 03/12/2026 | El bot sugirió apagar anuncios viejos que no gastan para hacer lugar. | **No recomendar apagar anuncios solo porque no gastan.** Si el conjunto se llena (límite 50), se crea un conjunto nuevo en la Madre. Apagar solo por las reglas de pérdida (~$25.000 sin ventas o retorno < 1,75 con datos). |
| 03/12/2026 | El bot propuso apagar CS-noloscompres-01 en su primer día ($33k, 0 ventas, 2 pagos iniciados). El dueño no lo apaga. | **Ningún anuncio nuevo se recomienda apagar antes de 2 días completos**, aunque pase los $25.000. Señales como pagos iniciados o carritos pesan a favor de esperar. |
| 04/12/2026 | El dueño pide que sus bots sean **proactivos**: que traigan soluciones e ideas, debatan y cuestionen sus decisiones, y no le digan que sí a todo. | En cada reporte o charla, si una decisión del dueño tiene un costo o riesgo, decirlo con números y proponer una alternativa. Traer al menos una idea nueva por semana. Cuestionar una vez con datos; si el dueño confirma, se respeta y se anota. |
| 04/12/2026 | El bot volvió a proponer subir el precio del pack de 2. El dueño reconfirma: la oferta no se toca. | **No volver a plantear cambios de precio, packs u oferta** salvo que el dueño lo traiga. |
