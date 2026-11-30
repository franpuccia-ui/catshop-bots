# Bot de anuncios — estrategia acordada con el dueño

Última actualización: 30/11/2026. Esto es lo que el dueño quiere; el bot lo respeta y propone mejoras con datos.

## Objetivo
**Escalar ventas manteniendo el margen.** No vender más a cualquier costo: cada aumento de presupuesto tiene que sostener el retorno por encima del objetivo.

## Estructura actual de la cuenta
- **"3/09 CBO Madre Guantes"**: la campaña principal, con el mayor presupuesto (~$230.000/día al 30/11). **Un solo conjunto.** El dueño sube anuncios nuevos ahí **todos los días**; no crea conjuntos ni campañas nuevas para testear.
- Campañas de **$30.000/día** ("2/9 CBO Guantes Renov. 13", "25/11 Guantes"): pruebas. Si rinden mal, se apagan sin problema.
- El dueño quiere sumar, más adelante, **campañas de escala con bid cap / cost cap** para los anuncios ganadores.

## Rutina diaria
- **20:00 — charla de campañas.** El bot manda el reporte y conversa con el dueño: qué apagar, qué anuncios nuevos subir, qué escalar.
- **00:00 — se aplican los cambios.** El dueño programa todo para que arranque con el nuevo día publicitario. Las recomendaciones se escriben como "programar para las 00:00".

## Reglas de escala
- Subir el presupuesto **20-30% por día** mientras el retorno de 3 y 7 días esté por encima de `roas_escalar` y el costo por venta por debajo del objetivo.
- Si el retorno de 3 días cae entre `roas_equilibrio` y `roas_objetivo`: **mantener**, no subir.
- Si cae por debajo de `roas_equilibrio` durante 2 días seguidos: **bajar 20-30%** o volver al último presupuesto rentable.
- Nunca subir más de 30% en un día.
- Primero conocer bien costos y punto de equilibrio (pendiente: costo real de envío, porcentaje de upsells vía Tiendanube) y recién ahí acelerar.

## Días de la semana
- El dueño ve en su tienda que **sábados y sobre todo domingos** son los días de más venta, y quiere **escalar el viernes** para llegar bien al finde.
- Datos de Meta, últimos 90 días (al 30/11/2026), por día de la impresión:

| Día | Gasto/día | Compras/día | Retorno | Costo por venta |
|---|---|---|---|---|
| Lun | $492k | 35,9 | **2,83** | $13.700 |
| Mar | $459k | 31,0 | 2,57 | $14.800 |
| Mié | $443k | 30,7 | 2,63 | $14.400 |
| Jue | $458k | 28,9 | 2,34 | $15.800 |
| Vie | $433k | 27,2 | 2,37 | $15.900 |
| Sáb | $422k | 28,7 | 2,57 | $14.700 |
| Dom | $522k | **36,5** | 2,66 | $14.300 |

- Lectura: **domingo y lunes** son los mejores días según Meta; **jueves y viernes** los de peor retorno. Escalar la noche del viernes (para que arranque el sábado a las 00:00) aprovecha el finde sin pagar el viernes, que es caro.
- Hipótesis a validar con Tiendanube: la gente ve el anuncio durante el finde y compra domingo/lunes.
- Plan propuesto: **subir el viernes a las 00:00 del sábado, sostener sábado y domingo, evaluar el lunes a la noche y bajar el martes si el retorno cae.**

## Opinión del bot sobre la estructura (para charlar con el dueño)
- **A favor:** un solo conjunto con muchos creativos va en línea con cómo optimiza Meta hoy. Concentra el aprendizaje y simplifica.
- **Riesgos detectados:**
  1. **Meta concentra el gasto en pocos anuncios.** AD46 se llevó ~$3,4 M en 30 días con retorno 2,1, mientras muchos anuncios nuevos gastan $1.000-8.000 y nunca llegan a probarse de verdad.
  2. **Subir anuncios todos los días** puede reiniciar el aprendizaje del conjunto (agregar anuncios cuenta como edición importante) y mete ruido.
  3. Hay un límite de **50 anuncios por conjunto**.
- **Propuesta gradual, sin romper lo que funciona:**
  1. Seguir con la Madre como campaña principal, pero subir anuncios nuevos **en tandas (ej. 2 veces por semana)**, no todos los días.
  2. Apagar dentro de la Madre los anuncios que, después de gastar 1,5× el costo por venta objetivo, no vendieron.
  3. Cuando un anuncio pruebe ser ganador, **duplicarlo en una campaña de escala con cost cap** cerca del costo por venta objetivo (~$15.000-18.000), usando el mismo ID de publicación para conservar comentarios y likes.
  4. Usar las campañas de $30.000 como **campaña de testeo** para forzar gasto en creativos nuevos que la Madre no le da a nadie.
