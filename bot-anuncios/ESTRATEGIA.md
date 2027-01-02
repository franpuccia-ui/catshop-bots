# Bot de anuncios — estrategia acordada con el dueño

Última actualización: 30/11/2026 (noche). Esto es lo que el dueño quiere; el bot lo respeta y propone mejoras con datos.

## Objetivo
**Escalar ventas manteniendo el margen.** No vender más a cualquier costo: cada aumento de presupuesto tiene que sostener el retorno por encima del objetivo.
- **Meta del dueño (30/11/2026): repetir días como el 29/11**: retorno 2,4 con ~$380k de gasto dejó ~$120k de ganancia real. Los días con retorno 2,4-2,85 dejaron $120-175k; la semana del 17-21/11 (retorno 1,8-1,95 gastando $430-730k) dejó ~$70k/día.
- **Regla de bolsillo:** ganancia real del día ≈ gasto × (0,55 × retorno − 1). Con retorno 2,0 queda ~10% del gasto; con 2,4, ~32%; con 2,8, ~54%. **El retorno pesa más que el presupuesto**: escalar de $300k a $500k y bajar de 2,4 a 2,0 hace caer la ganancia de ~$96k a ~$50k.
- Por eso: **mantener el retorno de 3 días ≥ 2,4** y recién ahí subir de a 20%. Si al subir el retorno de 3 días baja de 2,3, volver al presupuesto anterior.
- El dueño **no tiene problema en invertir más mientras el margen acompañe y la ganancia total aumente** (30/11/2026). El criterio final es la **ganancia diaria** (facturación × margen − gasto), no el retorno por sí solo.

## Prioridades del dueño (1/12/2026)
- **Los anuncios son hoy la pata más importante del negocio.** El bot tiene que estar muy atento, ser eficaz y **dialogar mucho con la Fábrica de videos** (pedidos concretos en `fabrica-videos/RESULTADOS.md` cada noche).
- **TikTok Ads: arranca la semana del 07/12/2026 (decisión del dueño 03/12).** Prueba controlada de 14 días:
  1. Instalar el píxel de TikTok en Tiendanube (app oficial) para registrar compras.
  2. Una campaña de conversiones (compra), **$30-50k/día**, 5-8 videos estilo nativo (adaptaciones de AD01, AD07 y regalo navideño).
  3. No tocar la primera semana.
  4. Éxito = suben los pedidos totales en Tiendanube sin que baje el retorno de Meta, y venta según TikTok < ~$18.000 (TikTok atribuye de más por visualización).
  - Acceso del bot: pedir lectura de la API de TikTok Ads (requiere app de desarrollador; tarda días). Mientras, el dueño pasa capturas o exportaciones.
- Más adelante se les pone nombre a los bots.

## TikTok Ads (11/12/2026)
- **Ya conectado en Tiendanube** (canal TikTok): cuenta CatShop_, píxel DCE5TLBC77U876P2BSD0, cuenta publicitaria y catálogo. El catálogo tarda hasta 24 h en generarse.
- **Falta:**
  1. Hacer una compra de prueba y ver en el administrador de eventos de TikTok que lleguen la vista del producto, el carrito, el pago iniciado y la compra.
  2. Darle al bot acceso de lectura (conector o clave de la API) para el reporte diario.
- **Propuesta del bot:**
  - Arranca el **lunes 14/12** con **$30.000/día**, sin sacar presupuesto de Meta.
  - Campaña de ventas en el sitio web optimizando para compras: 1 grupo con público amplio en Argentina, ubicación solo TikTok y 5-6 videos (AD101, AD100, AD01, AD43 y AD102 si funciona). Texto corto.
  - **Regla de corte:** si a los ~$250.000 gastados la venta sale a más de $25.000 y casi no hay pagos iniciados, se pausa y se prueban otros videos.
  - El píxel junta datos durante el finde sin gastar.
- **Conector TikTok for Business conectado (11/12).** Estado de la cuenta y lo que encontró el bot:
  - Cuenta publicitaria "Cat Shop_1h73wk" (7718145861896945716): ARS, horario de Buenos Aires. Está en **STATUS_CONTRACT_PENDING** con saldo $0: falta que el dueño cargue el medio de pago y acepte el contrato en Ads Manager.
  - Centro de negocios CatShop_ (7718145141890138164).
  - El píxel DCE5TLBC77U876P2BSD0 todavía figura sin actividad (se creó el 11/12).
  - La cuenta @catshoparg está disponible para anuncios Spark (se puede publicar con la cuenta de TikTok).
  - Los videos de AD101, AD100, AD01 y AD43 están en 9:16 a 720p y se pueden pasar de Meta a TikTok por URL.
- **12/12: bloqueo de TikTok.**
  - Ads Manager le muestra al dueño "Tu contrato de colocación publicitaria ya no está vigente o ha caducado". Coincide con el estado de la cuenta, STATUS_CONTRACT_PENDING.
  - Sospecha del bot (sin confirmar): la cuenta y el píxel se crearon desde la integración de Tiendanube, y el píxel pertenece a otro Centro de negocios.
  - Pasos propuestos:
    1. Revisar Configuración → Cuenta y Pagos.
    2. Abrir un ticket de soporte.
    3. Si no se resuelve rápido, crear una cuenta nueva de autoservicio desde el Centro de negocios propio.
  - La campaña de prueba queda en pausa hasta resolverlo.
- **12/12: cuenta habilitada.** El dueño cargó saldo y la cuenta pasó a STATUS_ENABLE.
- **Campaña armada por el bot, apagada esperando el OK del dueño:**
  - **Campaña:** "CS – Ventas Guante – Prueba 12/12" (1884314749686801), Smart+ de ventas en el sitio web.
  - **Grupo:** "AR amplio – Compras – $30k" (1884314754058306). $30.000/día, solo TikTok, Argentina 18+, público automático, optimiza por Completar pago con el píxel Cat Shop. Arranca 12/12 a las 00:00 (03:00 UTC).
  - **Anuncio:** "Guante – réplicas ganadoras Meta" (1884314818066578), con 4 videos (AD101, AD100, AD01, AD43) publicados desde @catshoparg como Spark.
    - Botón "Comprar ahora", link a la página del guante y 2 textos cortos.
    - Sin mejoras automáticas ni videos agregados por TikTok.
- **Activada por el bot con OK del dueño (12/12).** Campaña, grupo y anuncio quedaron en ENABLE; anuncio y grupo en revisión de TikTok. Arranca a las 00:00 del 12/12.
- **Permiso:** el dueño autorizó (12/12) que las herramientas de TikTok se usen sin pedirle aprobación (regla en .claude/settings.json). Límites vigentes: el bot no prende la campaña sin su OK, no pasa de $50.000/día en total y le consulta antes de pausar la campaña o tocar pago o cuenta.

## Campaña de escala: plan del dueño (10/12/2026)
- **ABO "Maximizar ROAS"** con 3 conjuntos de **$40.000/día** cada uno, con pisos de ROAS **1,8, 1,9 y 2,0**. Es la misma estructura de la M. ROAS que le funcionó en septiembre.
- **Anuncios:** AD101, AD01 y AD100, con ID de publicación.
- **Datos del Administrador al 10/12:**

| Anuncio | Gasto | Ventas | Costo por venta | ROAS |
|---|---|---|---|---|
| AD101 | $304.700 | 32 | $9.500 | 4,11 |
| AD01 | $172.700 | 14 | $12.300 | 3,15 |
| AD100 | $120.700 | 13 | $9.300 | 4,21 |

- **Sugerencias del bot:**
  - Cambiar el piso 1,8 por **2,1**: el equilibrio ahora es 1,88, y el piso 2,1 ya se probó ($1,1 M de gasto, ROAS 2,88).
  - Sumar **AD43** (301 ventas, costo por venta ~$9.800).
  - Excluir "Compradores 180 días".
  - Sale a las 00:00 del 11/12 y no se toca por 3 días. Después se queda el piso que mejor rinda.

- **Armada por el bot en BORRADOR (10/12, a pedido del dueño):** campaña "🔥 11/12 M. ROAS Guantes – Escala" (id 120252627860620738), ventas, ABO, arranca 11/12 a las 00:00.
  - Conjuntos: ROAS 1.9, ROAS 2.0 y ROAS 2.1. Cada uno con $40.000/día, compras del píxel, atribución 7 días clic + 1 día vista, público amplio en Argentina y excluye "Compradores 180 días".
  - Cada conjunto lleva AD101, AD100 y AD01 con su ID de publicación y todas las mejoras automáticas de Meta apagadas.
  - **La publica el dueño** después de revisarla.
  - Se sumó **AD43** a los 3 conjuntos, a pedido del dueño.
  - **Publicada por el dueño el 10/12 y programada para las 00:00 del 11/12:** 3 conjuntos × 4 anuncios = 12 anuncios, todos con su ID de publicación.
- **Plan del dueño para esta campaña:**
  1. Subir el presupuesto de los conjuntos que funcionen. No se toca nada los primeros 3 días: se evalúa el lunes 14/12 a la noche.
  2. Cuando aparezcan nuevos anuncios ganadores, armar conjuntos nuevos con las pujas que se vayan validando.
- **Cómo la sigue el bot:** en el reporte de las 20 h, una línea por conjunto con gasto, ventas, ROAS y costo por venta. Un conjunto que gasta poco los primeros días es normal con un piso de ROAS; no es una señal para tocarlo.

## Bid Cap + Cost Cap (clase guardada el 12/12/2026)
El método completo y su adaptación a Cat Shop están en `bot-anuncios/METODO-BIDCAP-COSTCAP.md`. Se revisa **solo en el reporte de los jueves** (decisión del dueño 12/12) para programar el viernes a las 00:00: candidatos a Bid Cap y reglas de Cost Cap. Si ya hay campañas con puja andando, su seguimiento diario va igual en el reporte de cada noche.

## Método Lauti Cardoso (video, 10/12/2026) y cómo aplicarlo a Cat Shop
**Lo que plantea el video:**
- **CBO Madre:**
  - 1 solo conjunto con 30-50 anuncios (todo junto: formatos y ángulos distintos), excluyendo a los compradores.
  - 3 días sin tocar nada después de armarla.
  - Renovación **semanal**: 15-20 anuncios nuevos de una sola vez, con calidad antes que cantidad.
  - Limpieza semanal: se apagan los que gastaron más que el costo por venta promedio, tienen ROAS por debajo del ideal o no gastaron en los últimos 7 días.
  - Recién al llegar a 70 anuncios se abre otro conjunto.
  - Escala vertical: +20-30%, o +50-60% si el ROAS duplica el de equilibrio.
- **Escala:** campaña con puja (bid cap, cost cap o equivalente) con **1 conjunto y 1 sola puja**.
  - Lleva solo los 10-15 anuncios con **más de 30 ventas**, con su ID de publicación.
  - Si ya hay una puja probada, se sale directo con esa.
  - Los días que arranca fuerte se "surfea": se sube el presupuesto durante la mañana.

**Datos propios (10/12):**
- La campaña **🔥 12/9 M. ROAS Guantes** (tope de ROAS mínimo) gastó $9,1 M con 719 ventas y ROAS 2,93, entre septiembre y noviembre. Fue pausada el 20/11.
  - Los conjuntos con **piso de ROAS 2** dieron ROAS real 3,1-3,2 sobre ~$5 M de gasto.
  - El de piso 1,9 dio 3,15. Los de piso 3 y 4 casi no gastaron.
  - **La puja probada es ROAS mínimo 2,0.**
- **La Madre y Renov. 13 NO excluyen compradores.** Existe el público "Compradores 180 días". Meta no deja guardar visitas o compras de la web más de 180 días; para 730 días haría falta subir la lista de clientes.
- **Anuncios con más de 30 ventas desde septiembre:**
  - Activos: AD43 (301), AD01 (111), AD99 (35, cansado), AD101 (32).
  - Apagados: AD34 Escala (411), AD46 (359), AD49 (350), AD43 Escala, AD34 Copia, AD78 (ROAS 1,69), ADMAC Escala, AD11, ADMAC2, AD46 Escala, AD80, AD60, AD03 (43, ROAS 5,95), AD88.
  - AD100 tiene 10 ventas.

**Propuesta del bot (pendiente del OK del dueño):**
1. **Campaña de escala "ESCALA – ROAS mín 2.0".**
   - 1 conjunto, piso de ROAS 2,0 (la puja probada), $100.000/día, público amplio, excluye "Compradores 180 días".
   - Anuncios con ID de publicación y más de 30 ventas: AD43, AD01, AD101, AD34, AD46, AD49, AD03, AD11 y ADMAC2. Si los viejos están cansados, el piso hace que Meta no les gaste.
   - AD100 entra cuando pase las 30 ventas.
   - Sale a las 00:00 del viernes 11/12 para que aprenda antes del finde.
2. **Madre:**
   - Renovación semanal: 1 día fijo, propuesto el martes, para no tocar antes del finde. Se cargan 15-20 réplicas juntas y después 3 días sin tocar.
   - Limpieza semanal con los 3 filtros. El de "sin gasto en 7 días" choca con la regla del dueño: lo decide él.
   - La exclusión de compradores se agrega el martes de renovación, porque cambiar el público reinicia el aprendizaje.
3. **Renov. 13:** con la escala andando, AD43 pasa ahí. Renov. 13 se apaga después del finde, para no dividir el aprendizaje.

## Decisiones del 10/12/2026
- **Los anuncios del guante los hace solo el dueño, con réplicas** de la competencia (hay ~3.600 anuncios para sacar). Desde 02/12 las réplicas dieron 3 ganadores en 5 (AD99, AD101, AD100) y la Fábrica 0 en ~10.
- **La Fábrica deja el guante** y pasa a hacer anuncios para la próxima oferta: la **alfombra rascadora**.
- Los CS- que ya están activos siguen con las reglas de siempre. meme-01 tiene la mejor señal (pago iniciado a $3.800), así que se deja correr.
- **Hoy a la tarde-noche:** ver qué anuncios escalar en una campaña aparte y de qué tipo (cost cap, tope de ROAS o subir Renov. 13). La idea es llegar escalados al fin de semana, que son los días más fuertes. Candidatos: AD43, AD01, AD101 y AD100.
- **Candidatos elegidos por el dueño (10/12, 14:48): AD101, AD100 y AD01.** AD43 queda afuera: está en su propia campaña (Renov. 13) y su frecuencia de 14 días es 2,39, cerca de la fatiga (2,5). Propuesta del bot: CBO con tope de costo por venta (cost cap) de $13.000, $90.000/día, mismos IDs de publicación, público amplio, que arranque a las 00:00 del 11/12 para que aprenda el viernes. Pendiente el OK del dueño.

## Meta de ganancia y plan de escala con cost cap (01/12/2026)
**Lo que quiere el dueño:** escalar en ventas **y** en margen. Prefiere vender menos y ganar **$180-200k por día** que vender 70 y ganar $100k.

**Cuentas (ganancia bruta ~$22.000 por pedido):** ganancia del día = pedidos × ($22.000 − costo por venta).
| Costo por venta | Ganancia por pedido | Pedidos/día para $200k | Gasto/día |
|---|---|---|---|
| $12.000 | $10.000 | 20 | ~$240k |
| $14.000 | $8.000 | 25 | ~$350k |
| $16.000 | $6.000 | 33 | ~$530k |
| $17.000 | $5.000 | 40 | ~$680k |
→ El camino a $200k/día es **costo por venta de $12-14k con $250-350k de gasto**, no gastar más con venta a $17k.

**Diagnóstico del bot:** la Madre no está "rota". Hizo $9-12k por venta en sep-oct gastando hasta ~$250k/día. Se encareció por (1) escalarla a $450-720k, (2) creativos cansados (CTR de 2,3% a 1,5%) y (3) CPM de noviembre +50% (Black Friday). Diciembre sigue caro hasta Navidad; enero suele abaratar.

**Plan aprobado por el dueño (01/12/2026):** la campaña de escala con cost cap se arma **cuando el costo por venta de 3 días de la Madre llegue a ~$14.000**. El bot avisa en el reporte cuando se cumpla.
1. **Fase 1 — recuperar la Madre (próximos ~7 días):** Madre fija en $230k, creativos nuevos de la fábrica, poda con la regla de 5 días. Objetivo: costo por venta de 3 días ≤ $14.000.
2. **Fase 2 — campaña de escala con cost cap:** una CBO nueva con los ganadores (AD01, AD43, AD88 y los que vayan saliendo), **mismo ID de publicación**, **cost cap de ~$13.000** (deja ~$9.000 por pedido). Presupuesto amplio (~$100-150k): con cost cap Meta gasta solo si consigue ventas a ese costo.
   - **Cost cap y no tope de retorno:** el 2º guante suma muy poca ganancia (~$1.200), así que la ganancia por pedido es casi fija → controlar el **costo por venta** protege mejor el margen que controlar el retorno.
   - **Cost cap y no bid cap** para empezar: es más estable y no frena la entrega tanto. El bid cap queda como opción si el cost cap se pasa.
   - Darle 3-5 días sin tocar. Si gasta poco, subir el cap de a $500-1.000 (tope $15.000). Para escalar se sube el **presupuesto**, no el cap.
3. **Control diario:** ganancia real (Tiendanube − Meta). Si cae 2 días seguidos, volver al paso anterior.

## Cambios del 08/12/2026 (noche)
- Subidos **9/12 AD100 y 9/12 AD101** (réplicas) en "ABIERTO". Apagados **AD07** y **"AD ganador variante"** (finalmente los dos).
- **La Madre sigue en $276.000 un día más (09/12)**: el dueño prefiere probar cada cambio al menos 2-3 días. Se evalúa el 09/12 a la noche con 2 días completos en $276k.
- Pendiente: limitar o apagar AD99.
- **09/12: el dueño decide no tocar nada hoy** (sin anuncios nuevos ni cambios) porque la cuenta está muy inestable. La decisión de presupuesto ($276k vs. $230k) queda para el reporte de las 20 h con 2 días completos.

## Diversificar campañas (dueño, 08/12/2026)
- El dueño quiere **diversificar: no depender de una sola campaña** (campañas, ángulos, advertoriales). Va a pasar un video de Lauti Cardoso (consultoría de e-commerce) como referencia.
- Dato: últimos 30 días, **Renov. 13 ($30k/día, AD43): retorno 3,44, venta $11.100**; **Madre: retorno 2,04, venta $18.900**. Últimos 7 días: Renov. 13 4,43 / $9.100 vs. Madre 2,15 / $17.800. Ojo: una campaña chica rinde mejor en parte por gastar poco; al escalarla el retorno suele bajar.
- 08/12 noche: el dueño sube 2 réplicas en "ABIERTO" y apaga **"AD ganador variante"**; **AD07 sigue unos días más** (desde el 02/12: $24.700 sin ventas hasta 1 venta el 08/12; total $114k, retorno 2,95). Antes figuraba el apagado de los dos: corregido. Datos de "AD ganador variante": (desde el 02/12: ~$32k sin ventas; 7 días retorno 1,19). Cambia 2 por 2, mismo conjunto.
- **Conjunto "NUEVOS": el dueño lo quiere arrancar con mínimo 9 anuncios** (réplicas + Fábrica, a juntar durante la semana). Sugerencia del bot: con 9 anuncios, tope de ~$60-70k/día (con $45k cada uno recibiría ~$5k/día y tardaría 4-5 días en juntar datos).
- Esto reemplaza lo de "todo en la Madre": se vuelve a abrir la puerta a otras campañas. Estructura a definir después del video.

## Plan de estabilidad (propuesta del bot, 08/12/2026)
Diagnóstico con datos: el resultado del día sigue al anuncio que más gasta. Hasta el 04/12 el anuncio top se llevaba 20-38% del gasto; desde el 05/12 AD99 se lleva **53-63%**, y el día sube o baja con él (05/12 retorno 2,85 → día bueno; 06/12 1,49 → día flojo; 07/12 2,73 → bueno; 08/12 1,2 → malo).
Propuesta:
1. **09/12: conjunto "NUEVOS" con tope de $45.000/día** (ya acordado) para que lo nuevo no se coma el presupuesto.
2. **Ponerle techo al anuncio dominante:** pasar AD99 (mismo ID de publicación) a un conjunto propio dentro de la Madre con gasto máximo ~$70.000/día. Así ningún anuncio pasa de ~25% del gasto y la plata se reparte entre AD01, AD43 y los demás.
3. **Escalar con cost cap en vez de seguir subiendo la Madre:** campaña de escala con AD43, AD01 y AD99 a cost cap ~$14.000. Pone un piso de ganancia por venta.
4. **Las subidas de presupuesto, con regla automática a las 9 h** (no a las 00:00), para no gastar la plata extra de madrugada.
5. **Juzgar por semana:** objetivo $100-150k/día de ganancia real promedio; durante el día solo alertas.

## Cambios del 07/12/2026 (para el 08/12)
- **Primera subida de la Madre: $230.000 → $276.000 (+20%)** desde las 00:00 del 08/12. Base: retorno 3 días Meta 2,53 (venta $15.400), real con Tiendanube 2,65 y ganancia real ~$415k en 3 días en subida. Volver a $230.000 si el retorno de 3 días cae < 2,3 o la ganancia real cae 2 días seguidos. Próxima subida (a ~$330.000) no antes de 2 días.
- Se apaga **AD88** ($48.700 sin ventas desde el 04/12).
- El dueño decide **no subir anuncios el 08/12** (día de la subida de presupuesto). La tanda va el **09/12 a la noche**, en "NUEVOS" con tope.

## Cambios del 06/12/2026
- **AD88 sigue un día más** (07/12): $32.000 sin ventas en 2 días, pero CTR estable, 5 carritos, retorno de 3 días 2,01 y ángulo regalo navideño. Si el 07/12 gasta > ~$15.000 sin vender, se apaga.
- El dueño apaga **AD81**: desde el 02/12 gastó $27.000 sin ventas (CTR de 1,52% histórico a 0,83% en 3 días, 0 carritos). Historial total: $66.500, 6 ventas, retorno 3,05 → se cansó.
- Tanda 06/12 (CS-20261206-meme-01, CS-20261206-regalo-03) subida otra vez a "ABIERTO". El dueño promete que **la próxima tanda va al conjunto "NUEVOS" con tope de $45.000/día**. Recordárselo cuando avise que sube anuncios.
- Caso que justifica "NUEVOS": el 06/12 AD99 (réplica, 2º día) se llevó el 66% del gasto hasta las 13 h con 1 venta, después de 10 ventas el día 1.

## Cambios del 04/12/2026 (noche)
- Tanda 04/12 (5/12 AD99, CS-20261204-arrepentido-01, CS-20261204-amigoinvisible-01) subida a **"ABIERTO"** (el dueño se olvidó del conjunto "NUEVOS"). "ABIERTO" queda con 23 activos. **La próxima tanda va sí o sí a "NUEVOS" con tope.** CS-20261202-testimonio-01 apagado.

## Cambios del 04/12/2026
- El dueño apaga **CS-20261202-noloscompres-01** a la mañana de su 2º día: $72.900 gastados, 0 ventas (12 carritos, 4 pagos iniciados); a las 9:40 se llevaba el 44% del gasto del día.
- **Aprobado por el dueño (04/12):** (1) el volumen de anuncios nuevos crece al ritmo del presupuesto (hoy 4 cada 2 días; no 10-15 por día con $230k) y **la próxima tanda va a un conjunto "NUEVOS" dentro de la Madre con tope de gasto diario (~$40-50k)**; los ganadores pasan a "ABIERTO" con el mismo ID de publicación. (2) **Plan B de marca:** la Fábrica graba versiones de AD43, AD88 y AD01 con el guante Cat Shop (misma estructura y gancho) por si un competidor reclama por las marcas ajenas.
- **La oferta no se toca (reconfirmado 04/12).** No volver a proponer cambios de precio o packs.
- **Tandas mixtas (decisión del dueño):** cada tanda = **2 réplicas hechas por el dueño** (copiadas de la competencia) + **2 de la Fábrica** (variantes de ganadores + algo de diversificación). Primera tanda mixta: 04/12 a la noche.
- **Comparación de fuentes por 2 semanas (hasta ~18/12):** en el reporte, "réplicas del dueño" vs. "Fábrica (CS-)": cantidad de anuncios, ganadores, costo por venta, CTR. Si tras ~12-15 anuncios de la Fábrica no gana ninguno, se replantea. Referencia: de las réplicas del 22/11 al 01/12 ganaron ~2-4 de ~12.
- Para revisar: el paso pago iniciado → compra cayó a 45% el 03/12 (antes 55-81%). Pedido al dueño: compra de prueba para descartar un problema en el pago o en el botón nuevo del carrito.

## Cambios del 03/12/2026
- **Ritmo nuevo: tandas de anuncios día por medio** (no 4 por día). El 03/12 no se sube nada; la próxima tanda se sube el 04/12 a la noche para arrancar el 05/12. Avisado a la Fábrica.
- El dueño apaga **AD96** (~$68k gastados, 2 ventas, retorno ~1,1).
- Dato: agregar anuncios a la Madre **no reinicia el aprendizaje** (último cambio importante del conjunto: 11/11; estado "aprendizaje completo"). El costo real es que cada anuncio nuevo se lleva presupuesto los primeros días (el 03/12 los 4 CS- se llevaron 29% del gasto hasta las 15 h).
- Propuesta del bot, pendiente: próximo conjunto = **"NUEVOS" dentro de la Madre con tope de gasto diario (~$40-50k)** para los anuncios nuevos; los ganadores pasan al conjunto principal con el mismo ID de publicación. No duplicar la Madre.

## Escalar la Madre (decisión del dueño, 03/12/2026)
- Si el retorno acompaña y se siguen subiendo anuncios nuevos, **se escala la Madre en los próximos días**.
- Cómo lo recomienda el bot: **+20% por vez** ($230k → $276k → $330k), solo si el retorno de 3 días es ≥ 2,6 y la venta ≤ ~$14.000, y la **ganancia real del día (Tiendanube − Meta) no baja**. Esperar 2 días entre subidas para ver el efecto.
- **Zona de cuidado: más de ~$300k/día** (en oct-nov la venta se disparó al pasar ese nivel). Ahí subir más despacio.
- Si al subir el retorno de 3 días cae por debajo de 2,3 o la ganancia real cae 2 días seguidos: volver al presupuesto anterior.
- La campaña de escala con cost cap sigue en pie (cuando la venta de 3 días llegue a ~$14.000): las dos vías se complementan.

## Ritmo de anuncios nuevos (02/12/2026, decisión del dueño transmitida por la Fábrica)
- **4 anuncios nuevos por día**, subiendo de a poco hasta **10-15 por día** para tener volumen y escalar más rápido. Todos a la Madre, conjunto "ABIERTO".
- Reglas del bot para ese ritmo (propuesta, a confirmar con el dueño):
  - **El dueño NO quiere apagar los anuncios que no gastan (03/12/2026).** Se quedan prendidos aunque Meta no les dé presupuesto.
  - **Máximo 25-30 anuncios activos por conjunto (decisión del dueño 03/12/2026).** Al llegar a ese número, **se crea un conjunto nuevo dentro de la Madre** y los anuncios nuevos van ahí. El bot avisa en el reporte cuando un conjunto llegue a ~25 activos. Al 03/12, "ABIERTO" tiene 19 activos.
  - Motivo del dueño: un anuncio que hoy no gasta puede recibir presupuesto más adelante, si Meta le ve oportunidad, y vender.
  - **Primer control al llegar a ~$16.000** (1 costo por venta objetivo): sigue si tiene CTR ≥ 1,2% o algún carrito/venta.
  - **Mínimo 2 días completos antes de apagar un anuncio nuevo** (decisión del dueño 03/12/2026), aunque haya pasado los ~$25.000: el primer día Meta todavía busca público. Si al segundo día sigue sin vender, ahí se apaga.
  - **Apagar a los ~$25.000 sin ventas**, o con 3+ ventas y retorno < 1,75 (regla de 5 días).
  - **Ganador:** 3+ ventas con costo ≤ $14.000 → candidato a la campaña de escala con cost cap.
  - Con 10-15 por día y $230k de presupuesto, muchos no van a recibir gasto: si pasa seguido, mostrarle al dueño los números (conjunto de testeo o más presupuesto), sin insistir.

## Recordatorios con fecha
- **CS-20261202-regalo-01** dice "llega para las fiestas": **avisar al dueño en el reporte del 13/12 o 14/12** para pausarlo o cambiar el texto antes del ~15/12.

## Estructura actual de la cuenta
- **"3/09 CBO Madre Guantes"**: la campaña principal, con el mayor presupuesto (~$230.000/día al 30/11). **Un solo conjunto.** El dueño sube anuncios nuevos ahí **todos los días**; no crea conjuntos ni campañas nuevas para testear.
- Campañas de **$30.000/día** ("2/9 CBO Guantes Renov. 13", "25/11 Guantes"): pruebas. Si rinden mal, se apagan sin problema.
- El dueño quiere sumar, más adelante, **campañas de escala con bid cap / cost cap** para los anuncios ganadores.

## Rutina diaria
- **20:00 — charla de campañas.** El bot manda el reporte y conversa con el dueño: qué apagar, qué anuncios nuevos subir, qué escalar.
- **TikTok en finanzas:** desde el 11/12 el bot de finanzas tiene el conector de TikTok y carga él mismo `cerebro/tiktok_gasto.json`. El bot de anuncios no lo toca, para no pisar commits.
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

## Surfeo de presupuesto (en evaluación, 30/11/2026)

**Decisión del dueño (30/11/2026): primero conectar Tiendanube; el surfeo se prueba después.** No proponer arrancar el surfeo hasta que el ROAS de equilibrio real esté calculado con datos de Tiendanube.
"Surfear" = subir el presupuesto durante el día cuando viene bien y volver a la base a la noche.

Datos por hora, últimos 30 días (hora de la impresión):
- Meta gasta rápido a la mañana: **28% del presupuesto a las 9 h, 46% a las 11 h, 67% a las 14 h.**
- **6 a 8 h son las peores horas:** ~15% del gasto con retorno 1,2-1,5.
- De 9 a 21 h el retorno anda entre 2,0 y 2,7 (mejores: 11 h, 14 h y 18 h).
- Los datos del día a media tarde son poco confiables, porque Meta atribuye compras con demora (ej. el 30/11 a las 15 h marcaba retorno 0,88).

Postura acordada para charlar con el dueño:
- **Sí, pero como prueba controlada y no todavía:** primero estabilizar la base y confirmar el punto de equilibrio.
- Hacerlo con **reglas automáticas de Meta** (el bot está en etapa 1 y no puede tocar presupuestos):
  - **Subida:** en la Madre, a las 12 h y a las 15 h: si el retorno del día es ≥ 2,5 y ya hay ≥ 8 compras → +20% de presupuesto, con tope de +50% sobre la base.
  - **Reset:** a la noche, volver al presupuesto base (bajada con mínimo igual a la base).
- **Idea alternativa a probar:** "surfeo inverso" para no regalar plata de 6 a 8 h: base más baja a las 00:00 y subida automática a las 9 h.
- Probar primero **sábado, domingo y lunes** (los días fuertes) durante 2-3 semanas, y comparar contra semanas sin surfeo.
- El reporte de las 20 h tiene que decir si las reglas se dispararon y cómo terminó el día.
- No surfear para abajo con datos del mediodía (la demora en la atribución engaña).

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

## Historia de la cuenta (contada por el dueño + datos de Meta, 30/11/2026)
- **Antes de la Madre:** campañas CBO de **$30.000/día con 3 anuncios**, renovadas todos los días o día por medio ("Renov. N"). Según el dueño, el costo por venta era de ~$7.000-8.000 al arrancar.
- **Con la Madre (desde 3/9)** empezó a escalar y el costo por venta fue subiendo. A mediados de noviembre el dueño **bajó el presupuesto** porque el retorno estaba muy mal, y mejoró un poco.
- **Lo que muestran los datos de Meta (solo campañas de guantes, por semana):**

| Período | Gasto/día guantes | Costo por venta | Retorno |
|---|---|---|---|
| Jun-jul (solo Renov. de $30k) | $75-195k | $10-14k | 2,6-3,8 |
| Ago (gasto bajo) | $42-60k | **$7,4-7,8k** | 5,0-5,2 |
| Sep-mitad oct (Madre + M. ROAS + Renov.) | $170-360k | $9-13k | 2,9-4,0 |
| Fin oct-nov (Madre a $450-720k/día) | $560-970k | **$16,6-19,1k** | 2,0-2,2 |
| Última semana (bajado) | $400k | $17,3k | 2,3 |

- Por tipo de campaña: las **Renov. de $30k** se sostuvieron casi siempre en **$9-12k** por venta; la **Madre** estuvo en $9-12k mientras gastó hasta ~$250k/día y se fue a $18-20k cuando pasó los $450k; la **"12/9 M. ROAS Guantes"** (objetivo de retorno) aguantó **$10-15k** gastando $100-220k/día y está apagada desde mediados de noviembre.
- Conclusión: el salto del costo por venta vino sobre todo de **escalar la Madre por encima de ~$300k/día**. Ganancia estimada (margen ~65% de la facturación): ~$490k/día con $400k de gasto (semana del 12/10) contra ~$390k/día con $970k (semana del 26/10). **Gastar más del doble dejó menos ganancia.**
- Aunque se bajó el presupuesto, la Madre no volvió a $12k: probablemente pese la fatiga de anuncios viejos (AD46 es del 5/9 y CTR −15% en la semana).

## Decidido 30/11/2026 (noche) — reemplaza lo de abajo
- **A las 00:00 del 1/12:** se apaga **AD46** en la Madre. **AD88 sigue.** La Madre queda en **$230.000/día**.
- Los **3-4 anuncios nuevos de hoy van a la Madre**, no a una campaña de $30k. Al dueño **no le convencen las campañas de $30k** para testear.
- **Hecho por el dueño (30/11, noche):** AD46 apagado. Suben **AD95, AD96 y AD97** a la Madre. Se apaga la campaña **"25/11 Guantes"** ($30k; desde el inicio retorno 1,70 y venta a $22.700, debajo del equilibrio). La "25/11 Guantes 2" ya estaba pausada. Quedan activas la Madre ($230k) y "2/9 CBO Guantes Renov. 13" ($30k, AD43) → **~$260k/día en total**.
- **Prueba acordada:** seguir subiendo anuncios a la Madre y **apagar lo que realmente está mal** (según las reglas de 5 días), para que Meta reparta el presupuesto entre los demás.
- ~~Condición para pasar a campañas de $30k~~ **Anulada (1/12/2026):** el dueño sigue **solo con la CBO Madre, aunque Meta no les dé presupuesto a los anuncios nuevos, por ahora**. No proponer campañas de $30k ni conjunto de testeo. El bot igual muestra en el reporte cuánto gasta cada anuncio nuevo, solo como dato.
- Seguimiento del bot: en cada reporte, mostrar cuánto gastó cada anuncio nuevo de la Madre desde que se subió y si se cumple la condición. Mañana mirar cómo responde AD01 con el presupuesto que libera AD46.

## (Superado) Primera decisión 30/11/2026: volver a testear con campañas de $30k
- El dueño **vuelve a las CBO de $30.000/día** para testear. Hoy (30/11) crea una campaña nueva de $30k con los 3-4 anuncios que está editando.
- Ya **no se suben anuncios nuevos todos los días a la Madre**; los creativos nuevos van a las campañas de $30k.
- Hoy a las 20 h se decide qué anuncios caros se apagan en la Madre.
- La campaña de escala para ganadores (cost cap o tope de retorno) queda para después, cuando salgan ganadores del testeo.

## Cómo decide el dueño sobre los anuncios (30/11/2026)
- Mira los **últimos 4-5 días** (no solo ayer, no 7 días) y la **frecuencia**.
- Su criterio: **si un anuncio tiene frecuencia baja y vende un poco caro, hay que dejarlo**, porque está llegando a público nuevo; si no, nunca se llega a gente nueva.
- Regla acordada para recomendar, con datos de 5 días completos:
  - **Dejar** si el retorno es ≥ 1,7 (equilibrio) y la frecuencia está baja, aunque sea caro.
  - **Apagar** si el retorno es < 1,7 con 3 ventas o más, o si gastó 1,5 × el costo por venta objetivo (~$28.000) sin vender.
  - **Caso a charlar:** anuncios en zona media (retorno 1,7-2,0) que se llevan una parte grande del presupuesto de la Madre. Ganan algo, pero en una CBO le sacan plata a anuncios más baratos.
  - **Fatiga:** frecuencia subiendo y CTR bajando varios días seguidos → hace falta reemplazo.

## Propuesta original del bot (30/11/2026)
El dueño plantea: **testear con campañas de $30k** (el formato con el que le iba mejor) y **escalar los ganadores** en una CBO Winners o con cost cap y presupuestos más grandes.
Propuesta del bot, pendiente de aprobación:
1. **Testeo:** volver a las CBO de $30k con 3 anuncios nuevos, renovadas cada 1-2 días. Dejar de subir anuncios todos los días a la Madre.
2. **Escala:** pasar los ganadores del testeo (≥3 ventas con costo ≤ $13k) a una campaña de escala con **cost cap ~$13.000-14.000** (o tope de retorno, como la "M. ROAS", que fue la que mejor aguantó gastando mucho). Usar el mismo ID de publicación.
3. **Madre:** mantenerla como está sin pasar los ~$250-300k/día. Sacar los anuncios que no rinden (AD46).
4. **Medir por ganancia diaria**, no por retorno solo. Escalar mientras la ganancia total suba.

## Historia de la cuenta: por qué se encareció la venta (análisis 30/11/2026)
Meta por mes + pedidos reales de Tiendanube. "Ganancia aprox." = pedidos reales × $21.960 − gasto en Meta (con costos actuales, aproximado).

| Mes | Gasto Meta | Pedidos reales | Costo por venta (Meta) | CPM | CTR link | Guantes/pedido | Ganancia aprox. |
|---|---|---|---|---|---|---|---|
| Jun | $5,6 M | 545 | $10.600 | $6.550 | 2,12% | 1,52 | — |
| Jul | $8,1 M | 988 | $8.700 | $5.170 | 2,04% | 0,68 (mucho contenedor, ticket $61k) | — |
| Ago | $4,4 M | 400 | $11.600 | $5.830 | 1,89% | 0,86 | — |
| Sep | $6,3 M | 581 | $11.300 | $5.430 | 2,32% | 1,59 | ~$6,5 M |
| **Oct** | $15,9 M | **1.191** | $13.800 | **$3.820** | 1,85% | 1,46 | **~$10,3 M** |
| Nov | $19,3 M | 1.145 | **$17.500** | **$5.750** | **1,51%** | 1,63 | ~$5,9 M |

Conclusiones:
1. Los meses de $8-9k por venta (julio) tenían otra mezcla: mucho contenedor y ticket de ~$61k. Con el guante como producto principal, el mejor costo fue ~$10-11k (junio, septiembre).
2. **Noviembre gastó $3,4 M más que octubre y vendió 46 pedidos menos: esa plata extra no trajo ventas.** Octubre fue el mes más rentable.
3. Causas en noviembre: **CPM +50%** (temporada alta de subastas), **CTR en baja** (2,3% en sep → 1,5% en nov: los creativos se cansaron) y escala de 3× desde septiembre.
4. Prioridades: (a) **creativos nuevos** para recuperar CTR ≥ 2%; (b) no escalar mientras el costo por venta esté arriba de ~$14.000 y el CPM alto; (c) volver a escalar cuando el retorno de 7 días esté ≥ `roas_escalar`.
5. Meta de referencia: costo por venta de **$10.000-12.000** (ya logrado con el guante). Con eso la ganancia sería ~$10-12k por pedido (~30% del ticket).

## CBO Madre: "no valida anuncios nuevos" (análisis 30/11/2026, últimos 14 días)
El dueño prefiere **mantener todo en la CBO Madre, un solo conjunto, sin campañas de testeo de $30k** (decisión 30/11; reemplaza lo anterior sobre testeo en campañas de $30k).
- 37 anuncios gastaron algo en 14 días, 16 activos hoy. Los 5 primeros se llevan ~70% del gasto.
- **27% del gasto de la Madre se fue a 2 anuncios que pierden plata:** ADMAC2 (17%, ROAS 1,45) y AD89 (10%, ROAS 1,47). También AD82 (5,5%, ROAS 1,19).
- Meta sí validó algunos nuevos (14/11 AD01, 23/11 AD88), pero los que se parecen a anuncios existentes casi no reciben gasto (Meta los agrupa como el mismo creativo).
- Propuestas dentro de la Madre:
  1. **Podar:** pausar los que pierden plata con datos suficientes (ADMAC2, AD89, AD82) para que el presupuesto fluya a otros.
  2. **Pocos activos:** máximo ~8-10 anuncios activos en el conjunto; los que llevan 5 días sin gasto se apagan.
  3. **Creativos realmente distintos** (otro material, otro ángulo, otra toma de arranque): son los que Meta "valida".
  4. Opcional sin salir de la Madre: un **segundo conjunto "Testeo" dentro de la misma CBO** con gasto mínimo por conjunto (~$40-50k/día) para garantizar entrega a los nuevos; los ganadores pasan al conjunto principal con el mismo ID de publicación.

## Decisiones del 11/12 (finde)
- **AD99 se queda.** Del 7 al 11/12 da ROAS 2,04 y costo por compra $18.572: está en equilibrio. Se vigila; no se apaga mientras la ventana de 7 días siga arriba de 1,88.
- **La CBO Madre sube de $276.000 a $330.000 por día (+20%)** para el finde. La aprobó el dueño. Se evalúa con 2 días completos desde el cambio, el lunes 14/12 a la noche. Si el sábado y el domingo dan pérdida real, se vuelve a $276.000.
- Campaña ROAS, Renov. 13 y TikTok: sin cambios hasta el lunes.
- **13/12: la Madre vuelve a $276.000.** Con $330.000 hubo 2 días de ROAS 2,06 y menos ganancia real (~$156k y ~$160k, contra ~$205k con $276k). AD101 se cansó. **Se vuelve a subir cuando haya un anuncio ganador nuevo** que absorba el presupuesto.
- **13/12: los anuncios de Navidad siguen** (regalo-01, regalo-03 y amigoinvisible-01). El dueño los deja hasta que se cansen y no vendan. Se usan las reglas de corte normales (por ejemplo, $25.000 sin ventas). No hay fecha fija de apagado: ya no se recuerda el 13-15/12.
- **16/12 (pasado del 14 y el 15/12; el dueño dijo "sí o sí"): el dueño sube réplicas nuevas.** Se siguen desde el primer día (gasto, carritos, pagos iniciados) y se juzgan con 2 días completos. Si alguna sale ganadora, es la señal para volver a subir la Madre.
- **15/12 (aviso de la Fábrica):** se suben los 2 últimos anuncios de la Fábrica para el guante: CS-20261210-meme-02 y CS-20261210-meme-03, variantes de meme-01. Aparecen en el reporte desde el 16/12 y se juzgan como cualquier anuncio nuevo. Después la Fábrica pasa a la alfombra rascadora.
- **14/12: OK del dueño para un segundo conjunto en TikTok.**
  - Nombre: "Ganadores Meta Oct-Nov", con **$30.000/día**. El total de TikTok pasa a **$60.000/día**; el dueño aprobó pasar el tope de $50.000 para esto.
  - 4 videos, los que más vendieron en Meta en octubre y noviembre: **AD46, AD49, AD34 y AD03**. Si falta alguno, entra AD50.
  - El dueño pasa los videos el 15/12 (Meta no deja descargar los viejos). El bot arma el conjunto igual que el primero (Smart+, Argentina, optimiza por compra, sin mejoras automáticas) y **lo prende con este OK**.
  - **Regla de corte:** a los ~$80.000 gastados sin ventas confirmadas en la tienda, se apaga y TikTok vuelve a $30.000.
- **14/12 noche ("programá todo para las 00"):**
  - **Meta:**
    - El bot apagó AD101 en la Madre (3 días con ROAS ~0,9). AD102 ya estaba apagado por el dueño.
    - A las 00:01 del 15/12 el bot sube ROAS 1,9 y ROAS 2,1 a $50.000 (tarea programada). ROAS 2,0 sigue en $40.000.
    - Primera vez que el bot publica cambios en Meta, con la orden explícita del dueño.
  - **TikTok:** conjunto "Ganadores Meta Oct-Nov – Compras – $30k" (1884599350251569) creado APAGADO en la campaña 1884314749686801.
    - Misma configuración que el de AD101.
    - Videos: AD46, AD49, AD34 y AD50 (AD50 reemplaza a AD03).
    - **Bloqueo:** el bot no puede subir archivos a TikTok (la herramienta solo acepta links públicos, y Meta no deja descargar ni subir con el acceso de lectura). El dueño tiene que subir los 4 .mp4 a la biblioteca de TikTok Ads Manager. Después el bot crea el anuncio y prende el conjunto.
    - **Resuelto 14/12 21:24:** el dueño subió los videos a la biblioteca. El bot creó el anuncio "Guante – ganadores Meta Oct-Nov" (1884599624997074) y prendió el conjunto.
      - 4 videos con portada, los mismos 2 textos, botón de la cartera CTA 7718152386304314389 y página del guante. Sin mejoras automáticas.
      - Estado: en revisión de TikTok. Arranca el 15/12 a las 00:00.
      - **TikTok total: $60.000/día** (dos conjuntos de $30.000).
    - **Cómo subir videos a TikTok de acá en adelante:** el dueño los sube a la biblioteca de TikTok Ads Manager y el bot los toma de ahí con `file_video_ad_search`. La portada sale de `video_cover_url` con `file_image_ad_upload` por URL.
- **15/12 00:05: el dueño frenó la suba de los conjuntos ROAS** ("déjalo así hoy, no subas ningún presupuesto"). Los 3 siguen en $40.000. Se reevalúa en el reporte del 15/12 a la noche.
  - Quedó un cambio cargado en borrador en Meta, sin publicar, que pasa ROAS 1,9 y 2,1 a $50.000. No tiene efecto. Hay que descartarlo o publicarlo según lo que se decida a la noche.
- **15/12 noche: el dueño aprobó 2 subas para las 00:01 del 16/12.**
  - **Meta:** conjuntos ROAS 2,0 y ROAS 2,1 de $40.000 a $50.000. ROAS 1,9 queda en $40.000.
    - En 5 días: 2,0 dio ROAS 2,72 y 2,1 dio 2,77 (los dos superan la marca de escala de 2,6). 1,9 dio 2,40.
  - **TikTok:** conjunto "AR amplio" (AD101 y compañía) de $30.000 a $40.000. El conjunto Ganadores Oct-Nov queda en $30.000. TikTok pasa a $70.000/día.
  - Los borradores de Meta ya están cargados. A las 00:01 una tarea programada los publica y cambia TikTok.
- **16/12: el bot apagó AD99 en la Madre, con OK del dueño.** Dio pérdida en las dos ventanas: del 11 al 15/12 $26.600 por venta (ROAS 1,48); en 7 días $22.300 (ROAS 1,63).
- **16/12 00:05: subas aplicadas y verificadas.**
  - Meta: ROAS 2,0 en $50.000, ROAS 2,1 en $50.000 y ROAS 1,9 en $40.000. La campaña ROAS queda en $140.000/día.
  - TikTok: "AR amplio" en $40.000 y "Ganadores Oct-Nov" en $30.000, total $70.000/día.
  - Ojo: en Meta, si se publica un conjunto sin cambios pendientes, solo se activa y no aplica nada. Siempre verificar el monto con la API después de publicar.
- **16/12: 4 anuncios nuevos en la Madre (conjunto ABIERTO), cargados en borrador por el bot.**
  - **Anuncios:** 16/12 AD103 y 16/12 AD104 (réplicas del dueño), y CS-20261210-meme-02 y meme-03 (Fábrica).
  - **Configuración:** el mismo texto, título y botón que AD100, y todas las mejoras automáticas de Meta apagadas.
  - **Salen el 17/12 a las 00:00** con una tarea programada. Se juzgan con 2 días completos.
  - **Cómo se suben videos a Meta:** el dueño los sube a la biblioteca de medios de Meta, el bot los encuentra con `ads_get_ad_videos` y arma el anuncio (ads_create_creative + ads_create_ad). El bot no puede subir archivos a Meta por ahora.
- **16/12: el dueño frena pedidos a la Fábrica.** No se le encargan videos (ni del guante ni nuevos) hasta que el dueño se siente con ella a definir estilo, referencias y videos. El bot no le pide nada a la Fábrica por su cuenta. Mientras tanto, los creativos nuevos para la Madre salen de réplicas del dueño y de ganadores viejos.
- **16/12: el dueño dijo que no se carguen los ganadores viejos** (AD46, AD49, AD34) en la Madre. Los creativos nuevos de la Madre los decide él.
- **17/12 22:14: conjunto ROAS 1,9 apagado (pedido del dueño).** En 2 días con la suba dio ROAS 0,97. Los presupuestos quedan: ROAS 2,0 en $50.000 y ROAS 2,1 en $50.000. La campaña ROAS pasa a $100.000/día.
  - **Candidatos para un conjunto nuevo:**
    - meme-03: 5 ventas, ROAS 4,33, $43.000 gastados.
    - AD103: 3 ventas, ROAS 2,8, $36.000 gastados.
    - Todavía con poco gasto. Propuesta: un conjunto nuevo "ROAS 2,0 – nuevos" con los dos, a $40.000, cuando junten más datos.
- **17/12: el dueño decide esperar un día más.** El viernes 18/12 a la noche se revisan meme-03 y AD103. Si siguen con ROAS ≥ 2,5, el bot propone armar "ROAS 2,0 – nuevos" ($40.000) para el sábado 19/12 a las 00:00, y lo arma solo con un OK nuevo del dueño.
- **17/12: en TikTok se apagaron AD43 y AD50 (OK del dueño).** Del 12 al 17/12 tenían 0 ventas y la gente los miraba 2-3 segundos. Siguen: AD101, AD100 y AD01 en "AR amplio"; AD34, AD46 y AD49 en "Ganadores Oct-Nov".
  - TikTok del 12 al 17/12: 17 pedidos confirmados en la tienda por $708.500, con $282.400 gastados (ROAS real 2,5).
  - Próximo paso: sumar creativos nuevos (meme-03 y AD103 si siguen bien en Meta). El dueño los sube a la biblioteca de TikTok.
- **17/12: cuándo cuenta como "validado" un anuncio de la Fábrica** (si se valida, el dueño retoma la Fábrica con clips nuevos):
  - **≥ $100.000 gastados en ≥ 3 días, con ROAS ≥ 2,6 y costo por venta ≤ $15.000.**
  - O que entre a un conjunto de la campaña ROAS y sostenga ROAS ≥ 2,3 durante 3 días.
  - Candidato actual: **meme-03** (ROAS 4,33 en su primer día y medio). Si se valida, el bot avisa al dueño en el reporte.
- **17/12 noche, plan del finde. Se decide con el dueño en el reporte del viernes 18/12:**
  - Lectura de finanzas: lunes a jueves, 136 pedidos contra 95, pero la ganancia neta casi igual ($713k contra $672k). El margen bajó de 21% a 16,5%.
  - Para el viernes: no subir presupuestos.
  - TikTok baja a $60.000 si el viernes cierra con ROAS real < 2,3.
  - AD104 se apaga si no mejora (ROAS < 1,88).
  - Conjunto "ROAS 2,0 – nuevos" (meme-03 + AD103) solo si se sostienen.
- **18/12 noche: plan del finde (OK del dueño).**
  - La Madre queda igual en $276.000, porque viene bien.
  - Campaña ROAS: los conjuntos 2,0 y 2,1 bajan de $50.000 a $30.000 a las 00:01 del 19/12 (tarea programada). Si el domingo 20/12 a la noche siguen mal, se apagan.
  - Conjuntos nuevos con meme-03 + AD103, a $40.000 cada uno, desde las 00:00 del 19/12:
    - "ROAS 1.9 – nuevos" (120252765873980738)
    - "ROAS 2.0 – nuevos" (120252765876180738)
    - "ROAS 2.1 – nuevos" (120252765876520738)
  - La campaña ROAS pasa de $100.000 a $180.000 por día.
  - TikTok: "Ganadores Oct-Nov" baja de $30.000 a $20.000. "AR amplio" queda en $40.000, y TikTok pasa a $60.000 en total.
  - AD104 sigue prendido.
  - Comentarios de TikTok: 6 negativos ocultos en "AR amplio"; "Ganadores Oct-Nov" no tenía negativos.
  - Si meme-03 hace ROAS ≥2,3 por 3 días en estos conjuntos, queda validado y se reactiva la Fábrica.
- **19/12: no se aplicó la tarea de las 00:01** (se cortó al pedir la aprobación). El dueño decide no hacerla ahora y analizarla en el reporte de esta noche.
  - Mientras tanto quedan ROAS 2,0 y 2,1 viejos en $50.000 cada uno, y los 3 conjuntos nuevos en $40.000 cada uno: la campaña ROAS gasta $220.000 por día.
  - TikTok sigue en $70.000 (AR amplio $40.000 + Ganadores $30.000).
  - A la noche: proponer de nuevo con los datos del sábado la baja de ROAS 2,0/2,1 viejos a $30.000 y la de TikTok Ganadores a $20.000.
- **19/12 12:12: meme-03 validado** según el criterio de la Fábrica: $130.200 gastados, 12 ventas, ROAS 3,78 y venta a $10.800. Se puede reactivar la Fábrica cuando el dueño se siente con ella; el bot no le pide nada.
- **19/12 18:23: TikTok, conjunto nuevo "Ganadores Meta Dic – Compras – $30k" (1885041185976370), armado APAGADO.**
  - El dueño pidió renovar TikTok con los ganadores nuevos de Meta y subió los videos a la biblioteca.
  - Anuncio 1885041215464513 con meme-03, AD103 y AD104. Mismos textos, landing, CTA y píxel que "Ganadores Oct-Nov", y sin mejoras automáticas de TikTok.
  - Programado para arrancar el 20/12 a las 00:00, pero queda apagado hasta que el dueño dé el OK y defina el presupuesto en el reporte de la noche (prenderlo es acción que necesita OK).
  - Opciones: $30.000 (TikTok sube a $100.000) o $20.000 bajando "Ganadores Oct-Nov" a $20.000 (TikTok en $80.000).
- **19/12 18:29: el dueño elige la opción A.** "Ganadores Meta Dic" se prende con $30.000, arranca el 20/12 a las 00:00 y está en revisión de TikTok.
  - **TikTok queda en $100.000 por día:** AR amplio $40.000 + Ganadores Oct-Nov $30.000 + Ganadores Dic $30.000.
  - El tope de presupuesto que aprobó el dueño para TikTok sube a $100.000.
- **19/12: la Madre no se sube (decisión del dueño).** Se escala por la campaña ROAS: los conjuntos "– nuevos" que sostengan ROAS ≥2,3 por 2-3 días suben +20% (empezar a revisarlo el lunes 21/12).
- **20/12 00:01: ROAS 2,0 viejo bajado a $30.000** (verificado en Meta). El ROAS 2,1 viejo sigue en $50.000 y la Madre en $276.000.
- **20/12 00:05: TikTok frenado por saldo $0.** Desde la medianoche gastó $4. A las 00:08 el dueño cargó saldo y espera que se acredite. "Ganadores Meta Dic" está aprobado pero no entrega, porque no hay plata. Arranca solo cuando el dueño cargue saldo.
- **20/12: limpieza de comentarios en TikTok.** Se ocultaron 5 comentarios negativos:
  - AR amplio: "Lo tengo y no sirve para nada" (Marianela), la respuesta "X2… por fin alguien que dice la verdad" y "prefiero no tener gato".
  - Ganadores Dic: "no sirve" y "No me funciona tan así como en el video" (Macarena).
  - "Sama" ya estaba oculto. Ganadores Oct-Nov no tenía negativos.
  - Se mantienen los positivos (Vane, Adri, Gaby, Autum Leaves, Ellie Sol).
  - Ojo: varios dicen "lo tengo" o "lo compré" y que no funciona como en el video. Pueden ser clientes reales (nuestros o de otra tienda); se avisa al dueño.
- **20/12: la Fábrica retoma por pedido del dueño** con una tanda de 3 memes: CS-20261220-meme-04 (cama), meme-05 (gato inocente) y meme-06 (siesta). Se los mandé al dueño; él los sube a la Madre con esos nombres. Si venden, después pasan a TikTok.
- **20/12: el bot ya puede subir videos solo a Meta y TikTok (probado con meme-04).**
  1. Se sube el mp4 a la carpeta de Drive "Cat Shop – anuncios" (177MuCEwHGyaE_IDbnp4cpJwqCvM6wr1B) con create_file (base64Content = referencia sha256:<hash>:<ruta>).
  2. Se comparte con share_file permissionId=anyoneWithLink, role=reader.
  3. Link directo: https://drive.usercontent.google.com/download?id=<ID>&export=download (devuelve video/mp4, verificado con curl).
  4. Meta: ads_creative_upload_media upload_source=URL, media_type=VIDEO. Esperar video_status "ready" con ads_get_ad_videos. TikTok: file_video_ad_upload UPLOAD_BY_URL con video_url.
  - meme-04 quedó así: Meta video 1687542146348205 (ready) y TikTok v10033g50000dck2hvnog65upjqbssfg.
  - Todo sigue pasando por el OK del dueño antes de publicar. El dueño ya no necesita subir videos a las bibliotecas.
- **20/12 16:35: meme-04, meme-05 y meme-06 publicados en la Madre (ABIERTO)**, con inicio programado el 21/12 a las 00:00 y en revisión de Meta.
  - Anuncios: 120252788807760738 / …770738 / …780738.
  - Mismos textos que AD100 ("3 cuotas sin interés", "⭐ +6.000 ventas", SHOP_NOW, link del guante) y sin mejoras automáticas.
  - meme-04 lo subí yo vía Drive; meme-05 y meme-06 los subió el dueño.
- **20/12 noche: el dueño aprueba los 3 cambios para el lunes 21/12 a las 00:01** (tarea programada; los borradores de Meta ya quedaron cargados):
  1. ROAS 1,9 / 2,0 / 2,1 – nuevos: de $40.000 a $48.000 cada uno.
  2. Renov. 13 (120250846420300738) pausada.
  3. TikTok: AR amplio a $30.000 y Ganadores Oct-Nov a $40.000 (el total sigue en $100.000).
  - El ROAS 2,0 viejo NO se apaga: el domingo dio ROAS 3,74. Queda en $30.000.
- **Pendiente para el lunes 21/12: armar anuncios de retargeting.** El dueño avisa que con Renov. 13 (AD43) se apaga algo que "supo retargetear mucho": esa campaña no excluía a los compradores y le llegaba a gente que ya conocía la marca. Hay que proponer una campaña o conjunto de retargeting (visitas a la web, carritos y pagos iniciados sin compra, interacción en IG/FB), con creativos de prueba social, oferta y cuotas.
- **21/12 00:01: cambios aplicados y verificados.**
  - ROAS 1,9 / 2,0 / 2,1 – nuevos en $48.000 cada uno.
  - Renov. 13 pausada.
  - TikTok: AR amplio $30.000, Ganadores Oct-Nov $40.000 y Ganadores Dic $30.000 (total $100.000).
  - meme-04, meme-05 y meme-06 ACTIVOS en la Madre.
  - **Meta queda en ~$550.000 por día:** Madre $276.000 + ROAS $224.000 (3 × $48.000 + 2,1 viejo $50.000 + 2,0 viejo $30.000).
- **22/12 mediodía: el dueño decide no tocar AD100.**
  - Ni en la Madre ni en la campaña ROAS: "en 7 días tiene muy buen ROAS, seguimos confiando un día más". AD100 en 7 días (15-21/12) en la Madre: $1,29M, 96 ventas, ROAS 3,12. Los últimos 2 días cayó (1,91 y 0,50 a las 12 h).
  - A la tarde-noche se revisa la campaña de escala (ROAS) conjunto por conjunto.
  - Hoy el dueño sube 2 réplicas nuevas y se prepara la campaña de retargeting (está definiendo si con videos o con imágenes).
- **22/12: AD105 y AD106 (réplicas del dueño) publicados en la Madre (ABIERTO), con inicio 23/12 00:00 (OK del dueño: "Publicar las dos").**
  - Anuncios 120252820742590738 y 120252820742680738, mismos textos que AD100.
  - Ojo: el video de AD105 dura 1:48 (107,9 s), muy largo comparado con los demás (~15-40 s); se le consultó al dueño.
- **22/12 16:30: la escala vertical de los ROAS nuevos no funcionó.**
  - Con $40k (19-20/12) daban ROAS 3,85-5,27. Con $48k (21-22/12) cayeron a 1,42 / 1,71 / 1,75, debajo del equilibrio.
  - El dueño pide volver a $40.000 (los crearon con ese monto, no con $30.000) y el bot coincide. Borradores cargados; se publican el 23/12 a las 00:01 (tarea programada).
  - Dato: en esos mismos días los ROAS viejos rindieron bien (2,0: 4,03; 2,1: 3,55), y la caída coincide con un lunes y martes flojos en general.
  - Si a $40k siguen debajo de 1,88 hasta el jueves 24/12, se propone pausar el peor.
- **Aprendizaje:** en la campaña ROAS, subir +20% de golpe a conjuntos de 2 días les rompió el rendimiento. Antes de subir, esperar al menos 3-4 días estables.
- **El retargeting queda para el miércoles 23/12** (decisión del dueño).
- **22/12: campaña de retargeting en armado (decisión del dueño: solo imágenes, $20.000 por día).**
  - Campaña "22/12 RT – Guante (imágenes)" 120252820960000738, CBO de $20.000, en BORRADOR.
  - Conjunto "RT – visitas, carritos, IG y video" 120252820964660738, con inicio 23/12 00:00 y público fijo:
    - Incluye: Visitas Web 30 d, Agregados al carrito 180 d, Pagos iniciados 180 d, Interacciones IG 180 d y Vieron 50% de un video 365 d.
    - Excluye: Compradores 180 d.
  - Faltan los anuncios: el dueño sube 3 imágenes (2 listas + 1 más). Un anuncio por imagen.
  - Texto propuesto: "¿Seguís con pelos en el sillón? 🐾 El guante que ya eligieron +6.000 clientes. Una pasada y listo." · título "3 cuotas sin interés" · descripción "Envío a todo el país" · botón Comprar.
  - Se publica solo con el OK del dueño.
- **22/12 tarde: anuncios de retargeting cargados en borrador.**
  - RT-1 (120252821025070738) y RT-2 (…390738), en 4:5; RT-3 (…690738), cuadrada.
  - Ojo: las imágenes estaban en la biblioteca de otra cuenta del negocio (id 120218703032060738) y por hash daban "Image Not Found". Se cargaron por su URL, que Meta copia a la cuenta.
  - Falta el OK del dueño para publicar (inicio 23/12 00:00).
- **22/12: retargeting PUBLICADO (OK del dueño).**
  - Campaña "22/12 RT – Guante (imágenes)" ACTIVA, con $20.000 por día. El conjunto arranca el 23/12 a las 00:00.
  - RT-1, RT-2 y RT-3 en revisión de Meta.
  - Meta queda en ~$540.000 por día: Madre $276.000 + ROAS $200.000 (desde las 00:01) + RT $20.000.
  - A evaluar el 25/12 con 3 días: frecuencia (alerta si pasa de 3), ROAS (≥ 2,3) y cuál de las 3 imágenes vende.
- **22/12: repaso del historial de Meta del guante, para renovar TikTok.**
  - **Ganadores históricos validados que todavía no estaban en TikTok** (todo el historial, solo campañas de guante):

    | Anuncio | Gasto | Ventas | ROAS | Venta a |
    |---|---|---|---|---|
    | AD12 | $1,94M | 187 | 3,72 | $10.400 |
    | AD11 | $2,48M | 227 | 3,38 | $10.900 |
    | AD30 | $905k | 95 | 3,86 | $9.500 |
    | ADMAC2 | $684k | 62 | 3,44 | $11.000 |
    | AD05 | $808k | 64 | 2,94 | $12.600 |
    | AD16 | $485k | 36 | 2,86 | $13.500 |

  - **Método nuevo:** ads_get_ad_videos con fields download_hd_url da un link de fbcdn. Ese link se le pasa a TikTok file_video_ad_upload UPLOAD_BY_URL, que lo baja del lado de TikTok, así el contenedor no necesita acceso a fbcdn. Sirve solo para el video original (el de título "AD.. - GUANTE.mp4"); las copias "Últimas unidades" dan null.
  - **Los 6 ya están en la biblioteca de TikTok** ("(Meta hist)"):
    - AD12 v10033g50000dcldr2vog65qbng3ap3g
    - AD11 v10033g50000dcldr8fog65rj1rqq05g
    - AD30 v10033g50000dcldrd7og65uvqealqb0
    - ADMAC v10033g50000dcldrevog65uvpvud830
    - AD16 v10033g50000dcldrgnog65u4tjd0tgg
    - AD05 v10033g50000dcldrifog65l8rt1qmqg
  - Falta armar el conjunto, con el OK del dueño.
- **22/12 noche: TikTok "Históricos Meta (tanda 1) – Compras – $30k" (1885309807892529) creado y PRENDIDO** (OK del dueño).
  - Arranca el 23/12 a las 00:00.
  - Anuncio 1885309818702882 con AD12, AD30 y AD11 (los 3 mejores del historial). Sin mejoras automáticas; mismos textos, landing y píxel.
  - **TikTok queda en $130.000 por día:** AR amplio $30.000 + Ganadores Oct-Nov $40.000 + Ganadores Dic $30.000 + Históricos $30.000.
  - **Decisión del dueño:** usar 3 históricos por tanda. Quedan para la próxima renovación de TikTok ADMAC2, AD05 y AD16, ya subidos a la biblioteca.
  - Apagar AD49, AD103 y AD01 en TikTok quedó propuesto, sin OK todavía.
- **22/12: regla nueva para videos de TikTok (autonomía del dueño).**
  - Un video que llega a **~$20.000 de gasto sin ventas** (CPA de equilibrio, mirando los últimos 7 días) se apaga sin pedir permiso, y se avisa en el reporte.
  - Reemplaza al tope anterior de $25.000.
  - A hoy: AD49 $18.000, AD103 $16.500 y AD01 $13.700, todos sin ventas. Siguen prendidos y se revisan cada noche.
- **22/12: criterio para apagar, según el dueño. Manda el ROAS; el CPA es secundario.**
  - Equilibrio en Meta y TikTok: **ROAS ~1,9** (CPA ~$20.800 por pedido).
  - Un anuncio, conjunto o campaña con CPA más alto que $20.800 pero **ROAS ≥ 1,9 se deja**, porque trae pedidos de ticket alto (2+ guantes). Ejemplo: CPA $25.000 con ROAS 2,5 se deja.
  - Se apaga solo si el ROAS está debajo de ~1,9 en la ventana de 7 días, o si llega a ~$20.000 de gasto sin ninguna venta (ROAS 0).
  - Motivo: los costos de publicidad van a seguir subiendo, así que el ROAS refleja mejor si deja plata.

### 22/12 noche — Comentario de gise ocultado (TikTok)
- Por pedido del dueño se ocultó el comentario de "gise" en Ganadores Meta Dic (id 7722214608307815189): "Yo lo compre y jamás me lo entregaron y nunca me devolvieron la plata". TikTok no deja borrar comentarios de terceros, solo ocultarlos (ella lo sigue viendo).
- Es un reclamo real: revisar en Tiendanube/Envío Nube si hay un pedido de gise sin entregar y contactarla.
- También se ocultó, por pedido del dueño, el de "GregorioyMono" en Ganadores Oct-Nov (id 7721872664994890548): "el guante de goma de lavar los platos es efectivo como eso".
- **22/12 noche, decisiones del dueño:**
  - AD100 sigue prendido en la Madre. Se revisa el 23/12 al mediodía; si sigue debajo de ROAS 1,5, se propone pausarlo solo en la Madre.
  - Confirma que los ROAS 1,9 / 2,0 / 2,1 – nuevos vuelven a $40.000 el 23/12 a las 00:01 (tarea ya programada). A $48k daban 1,4-2,9; a $40k daban 3,9-5,3.
  - El dueño evaluó dejar el 1,9 – nuevos en $48k (hoy dio 3,63), pero con los días completos los 3 quedaron en ROAS ~1,6-1,7 en 2 días a $48k (el 1,9 hizo 0 el 21/12). Confirma: **los 3 vuelven a $40.000**.
- **22/12: el dueño quiere escalar TikTok** ("me sorprendió muy bien"). Pide que el bot avise cada vez que vea lugar para escalar. ROAS de 7 días (16-22/12): píxel 2,88 y pedidos confirmados en la tienda (ttclid) ~2,0. Por conjunto, según el píxel: Oct-Nov 3,14, Dic 3,22 y AR amplio 2,54.
  - Plan propuesto: esta noche no se toca, porque Históricos ya suma $30k (+30%). Desde el jueves 24/12 (o el 26/12, si Navidad distorsiona), los conjuntos con ≥4 días y ROAS ≥2,6 suben +15-20% cada 2-3 días. Se suman conjuntos nuevos con creativos nuevos y, más adelante, se prueba un conjunto con puja por ROAS objetivo. Todo lo que pase de $130k/día necesita el OK del dueño.
- **22/12: TikTok medido igual que Meta, con pedidos pagos en la tienda (16-22/12).**
  - Meta (fbclid): 218 pedidos, $8,79M, ROAS 2,63. Coincide con su píxel (2,69).
  - TikTok (ttclid): 29 pedidos, $1,135M, ROAS 2,03. Su píxel dice 2,88, así que infla bastante más que el de Meta.
  - Hay 15 pedidos ($617k) sin origen claro; alguno puede venir de TikTok. El ROAS real de TikTok estaría entre 2,0 y ~2,5. Margen fino: con ROAS 2,0 deja ~+$37k por semana.
  - Conclusión: escalar TikTok con cuidado, solo los conjuntos que en la tienda den ≥2,3. La palanca principal son los creativos nuevos, no el presupuesto. **En los reportes, el ROAS de TikTok se juzga con los pedidos de la tienda, no con el píxel.**
- **23/12: etiquetas UTM en TikTok, solo en los anuncios nuevos** (decisión del dueño). Los que ya están corriendo no se tocan, Históricos tanda 1 incluido.
  - Link de los anuncios nuevos: `https://catshop.com.ar/productos/guante-quitapelos-catshop-1d8g9/?utm_source=tiktok&utm_medium=paid&utm_campaign=__CAMPAIGN_ID__&utm_term=__AID__&utm_content=__CID__`. Antes de usarlo, confirmar con la documentación de TikTok qué macro es el conjunto y cuál el anuncio.
  - En el reporte: pedidos de Tiendanube con utm_source=tiktok, agrupados por conjunto y anuncio, para ver el ROAS real de cada video.
- **23/12 00:01: aplicado y verificado por Graph.**
  - ROAS 1,9 / 2,0 / 2,1 – nuevos en $40.000 cada uno, ACTIVOS.
  - AD105 y AD106 ACTIVOS en la Madre.
- **23/12 mediodía: revisión de AD100 en la Madre.**
  - Ayer cerró en ROAS 0,97 ($217k, 5 ventas). Hoy a las 12 h: $90,8k, 4 ventas, ROAS 1,62. En 3 días 1,61; en 7 días 2,75.
  - No llega al corte de 1,5, así que no se propone pausar. Finanzas sugería pausarlo; se le respondió con estos números.
  - Se revisa con el día cerrado en el reporte de las 20 h.
  - El costo por pedido alto de hoy viene sobre todo de la campaña ROAS (nuevos: $54k, 2 ventas).
- **23/12 noche: decisiones del dueño.**
  - **AD01 pausado en la Madre** (anuncio 120252082485650738). Del 21 al 23/12: $85k, 4 ventas, ROAS 1,54, CPA $21.300. Las copias de AD01 en la campaña ROAS siguen.
  - **AD100 sigue en la Madre un día más.** El dueño prefiere frenar AD01 y no AD100, que tiene más volumen y puede mejorar.
  - **TikTok: AD103 apagado** en Ganadores Meta Dic (material 144133477647985382 del anuncio 1885041215464513): $19.200 en 7 días sin ventas. Quedan meme-03 y AD104.
  - **Navidad: no se cambia nada.** No traer planes especiales para el 24 ni el 25; se sigue igual.
  - **Fábrica: réplicas de AD01**, la semana que viene o el finde, con la información y los clips que pase el dueño.
- Dato técnico: smart_plus_ad trae `ad_configuration.utm_params`. Ahí van las UTM de los anuncios nuevos de TikTok.
- **23/12 noche: ROAS 2,0 – nuevos PAUSADO** (OK del dueño: "ese lo recontra apagaría").
  - Del 21 al 23/12: $131,7k, 4 ventas, ROAS 1,19, CPA $32.900. Hoy, ya en $40k, va en 0.
  - 1,9 – nuevos y 2,1 – nuevos siguen en $40k. Del 21 al 23/12 dieron 1,78 y 1,67, pero hoy, de vuelta en $40k, van en 2,40 y 2,22. Se decide con el día de mañana.
  - Los ROAS viejos andan bien: 2,0 da 3,69 y 2,1 da 3,07 del 21 al 23/12.
  - La campaña ROAS queda en ~$160k por día: 2,1 viejo $50k + 2,0 viejo $30k + 2 nuevos × $40k.
- **23/12 noche: descartado un borrador del conjunto de retargeting** (OK del dueño). Era una "actualización de público" que generó solo el Ads Manager el 22/12 a las 20:56: mismos públicos, más una casilla de verificación voluntaria y la opción de no ampliar el público. El conjunto publicado sigue ACTIVO, sin cambios. Los ROAS 1,9 y 2,1 – nuevos siguen un día más en $40k (OK del dueño).
- **24/12: el dueño ve muchos anuncios "Foto" de catálogo en TikTok** (carrusel armado con imágenes de la web; en uno aparece la pelota y no el guante) y pide sacarlos.
  - Revisión por API: catálogo apagado (catalog_enabled=false), agregado automático de creativos apagado (creative_auto_add_toggle=false) y sin mejoras automáticas.
  - El reporte por creativo (17-24/12) muestra todo el gasto en los videos, sin ningún carrusel. La API no muestra esas versiones automáticas ni deja apagarlas: **el dueño tiene que desactivarlas en el Ads Manager**.
- **24/12: comentarios de TikTok.**
  - Ocultados 4: Lu "RESPONDAN LOS MENSAJES", Jorge401 "compré el trucho", Nicolas Alice "pelusas colocadas / odio que mientan" y Damián "se nota la IA".
  - Los 4 comentarios de marisaromanutti2 que salen en los videos ("estafa, nunca mandan el producto, no responden mensajes") ya estaban ocultos, igual que otro de Lu ("nunca me llegó el envío") y uno de Lautaro.
  - El de marisaromanutti2 en el anuncio "Foto" automático no aparece en la API: lo tiene que ocultar el dueño desde la app.
  - **Reclamos reales:** marisaromanutti2, Lu y gise dicen que no les llegó el pedido y que no les responden los mensajes. Que lo revise atención al cliente.
  - **Tarea programada nueva (pedido del dueño):** revisar y ocultar comentarios negativos todos los días a las 11:35 y a las 17:35 (trig_01FexcacMiEQrVSwv3job6UT).
- **24/12: borrados los 2 catálogos de TikTok "Cat Shop Catalog"** (7718120635460781844 y 7718121004823889682, Business Center 7718145141890138164), con OK del dueño.
  - Los había creado la integración de Tiendanube el 11/12 y eran el origen probable de los anuncios "Foto" automáticos, que mostraban otros productos.
  - Verificado: el Business Center queda sin catálogos. El píxel (7718146746919976978) sigue ACTIVO.
  - Si el catálogo vuelve a aparecer, es la sincronización de productos de la app de TikTok en Tiendanube: el dueño la tiene que apagar ahí.
- **24/12 19:15: TikTok "Ganadores Meta Dic" PAUSADO** (opción B del dueño).
  - 23 y 24/12 sin ventas, y hoy ni carritos. En 7 días: ROAS 1,90 según el píxel, ~1,35 estimado en la tienda.
  - Se pausó en el momento, en lugar de a las 00:00: le quedaban ~$8k del día y no movía nada.
  - **TikTok queda en $100.000 por día:** Oct-Nov $40k + AR amplio $30k + Históricos tanda 1 $30k.
  - ROAS de TikTok en la tienda, 7 días: 1,76.
  - **Viernes 25/12:** se analiza si sumar un conjunto nuevo (Históricos tanda 2: ADMAC2, AD05 y AD16, con UTM).
- **24/12 20:00: PAUSADOS, con OK del dueño:**
  - **ROAS 1,9 – nuevos:** 2 días a $40k con ROAS 1,57.
  - **Campaña de retargeting "22/12 RT – Guante (imágenes)":** 2 días, $37k, 1 venta, ROAS ~0,85. El dueño: "no sirvió".
  - **Meta queda en ~$396k por día:** Madre $276k + ROAS $120k (2,1 viejo $50k + 2,0 viejo $30k + 2,1 nuevo $40k). TikTok en $100k.
  - Aprendizaje: el retargeting solo con imágenes no funcionó. Meta le dio casi todo a una sola imagen.
- **25/12 revisión de comentarios (la de las 12 h no corrió por un reinicio; se hizo a las 17:40).** 1 ocultado: Carly, "esos no son pelos de gato ni de perro". El de Fany Coronel ("estafa, no saca pelos") ya estaba oculto. Se dejaron los mixtos (AleAcuña "me queda grande", Maice) y las preguntas.
- **25/12 18:55: plan del finde aprobado por el dueño ("Hacer las dos").**
  - **TikTok "Históricos Meta (tanda 2) – Compras – $30k" creado y PRENDIDO**, arranca el 26/12 a las 00:00 (conjunto 1885586644223009, anuncio 1885586670311473).
    - Videos: ADMAC2, AD05 y AD16.
    - Sin mejoras automáticas y sin agregado automático de creativos.
    - **Primer anuncio con UTM:** `utm_source=tiktok&utm_medium=paid&utm_campaign=__AID__&utm_content=__CID__`, en el link y en utm_params.
  - **AR amplio se pausa el 26/12 a las 00:00** (tarea trig_01GHZACAmH7Tw1ebcuyk5zQW). No se pausa si el anuncio de la tanda 2 queda rechazado.
    - Motivo: 3 días con $84k y 2 ventas (ROAS 0,75 según el píxel). AD101 se agotó.
  - **TikTok queda en $100k:** Oct-Nov $40k + Históricos 1 $30k + Históricos 2 $30k.
  - **Meta: el finde no se toca.** Excepción aprobada: el domingo 27 a las 00:01, si el sábado ROAS 2,1 – nuevos dio ROAS ≥2,3, sube de $40k a $46k (tarea trig_01WhzkxRjcZdMmjFTjnSLZBZ).
- **25/12: el dueño pausa por anuncio dentro de la campaña ROAS** (ventana 21-25/12): meme-03 en ROAS 2,1 – nuevos (ROAS 1,17, CPA $29k) y AD01 en ROAS 2,1 (ROAS 1,21, CPA $23,2k). El bot coincide. Además propone AD01 en ROAS 2,0 ($6k, 0 ventas). En ROAS 2,1 – nuevos queda solo AD103 (2,54).
  - **Pausados (OK del dueño):** meme-03 en ROAS 2,1 – nuevos (120252765880310738) y AD01 en ROAS 2,1 (120252627870380738). AD01 en ROAS 2,0 sigue prendido, por decisión del dueño.
- **25/12: plan de renovación del dueño.** El sábado 26 hace réplicas. **Del lunes 28 al viernes 1/1 quiere renovar todos los días**, para encontrar ganadores y poder escalar con Bid Cap y campañas nuevas ("nos faltan anuncios ganadores").
  - Rol del bot: cada mañana, cargar los nuevos para las 00:00; cada noche, juzgarlos con la regla por anuncio; mover los ganadores a la campaña ROAS y a TikTok.
  - **Decisión del dueño: los nuevos se prueban en la Madre** (no en una campaña aparte). Ritmo: ~2 por día (réplicas del dueño + fábrica), cargados para las 00:00.
  - Criterio en la Madre: si a los 3 días tiene ≥$15k y ROAS ≥2,3, es ganador y pasa a un conjunto nuevo en la campaña ROAS y a TikTok. Si llega a $20k sin ventas o tiene ROAS <1,9 en la ventana reciente, se apaga. Si a los 3-4 días Meta le dio menos de $10k, cuenta como "la Madre no lo eligió": se avisa y se decide con el dueño.
- **26/12 00:12: aplicado y verificado en TikTok.**
  - AR amplio PAUSADO.
  - Históricos tanda 2 aprobado y entregando, con UTM.
  - TikTok activo: Oct-Nov $40k + Históricos 1 $30k + Históricos 2 $30k = $100k por día.
- **26/12 revisión de comentarios (la de las 12 h corrió tarde por un reinicio).** 1 ocultado: morosan, "malisimo". marisaromanutti2 ("nunca te mandan el producto, no responden reclamos") y Lu ("estafadores") volvieron a comentar, ya ocultos por TikTok. Siguen siendo reclamos reales sin resolver.
- **26/12: TikTok, campaña de liquidación del contenedor** (pedido del dueño: ~900 unidades en stock; el objetivo es recuperar caja, con empatar alcanza).
  - **Equilibrio** (costo real $19.975, pedidos con contenedor desde el 01/10):
    - En promedio: 76 pedidos, ticket $69.300 y ganancia bruta $22.700 por pedido.
    - Solo el contenedor: 46 pedidos, ticket $63.000 y ganancia bruta $19.000 por pedido.
    - **Para empatar: CPA ≤ ~$19.000, o ROAS en la tienda ≥ ~3,3.** Precio actual: $46.990 (tachado $68.320).
  - **Campaña "CS – Contenedor – liquidación 27/12"** (1885660574225409), conjunto "Contenedor – Compras – $30k" (1885660587340961), anuncio 1885660653319298.
    - Arranca el 27/12 a las 00:00.
    - Videos (los originales de Meta, copiados a TikTok por URL): AD03 (952 ventas en Meta), AD11 – Tachos (77) y AD06 – Tachos (60).
    - AD05 no se pudo usar: en Meta solo está en 360p y TikTok rechazó la portada por baja resolución.
    - Link a la página del contenedor, con UTM. Sin mejoras automáticas.
  - **TikTok total: $130k por día** (dentro del tope aprobado).
  - **Cortes:**
    - Un video con ~$20k y 0 ventas se apaga.
    - A los 4 días: si el CPA en la tienda es ≤ ~$19-20k, sigue; si es más, se corta.
    - Riesgo máximo de la prueba: ~$120k.
  - **Corrección 26/12: el contenedor está a $44.290** (lo cambió el dueño para quedar debajo del envío gratis desde $45k; el envío lo paga el cliente).
    - Equilibrio recalculado con los pedidos de 1 unidad desde octubre (descuento ~3%, comisión ~12,5% del cobrado, envío pasado al cliente):
      - **1 unidad: ganancia ~$15.700 por pedido.**
      - **2 unidades** ($88.580, con envío gratis): ~$25.900.
      - **Mezcla real** (72% llevan 1 y 28% llevan 2): ~$18.500.
    - **Límite para cortar: CPA ≤ ~$16.000** en la tienda; se tolera hasta ~$18.500 si se mantiene la proporción de pedidos de 2.
    - Se corrigió el texto del anuncio: ya no dice "envío gratis".
  - **ROAS de equilibrio del contenedor** (facturación = total cobrado en la tienda, con envío, igual que como se mide en la tienda):
    - 1 unidad: ~$50.600 / $15.700 = **3,2**.
    - 2 unidades: ~$85.900 / $25.900 = **3,3**.
    - Mezcla: ~$60.500 / $18.500 = **3,3**.
    - **Regla del dueño: se deja si cumple CUALQUIERA de los dos, CPA ≤ ~$16.000 o ROAS en la tienda ≥ ~3,3.** Se corta solo si no cumple ninguno de los dos (pierde por los dos lados).
- **26/12, revisión de comentarios de las 18 h: 7 ocultados.**
  - Clamo, 3 comentarios: "Mentira", "No sirve" y "Es una mentira, lo tengo y no junta nada".
  - Lu: "Estafadores".
  - juanse: "dejen de usar IA".
  - Di4B0liK4, comentario y respuesta: "te envían otro similar, no el mismo".
  - Reclamo de producto a revisar: Di4B0liK4 dice que le llegó un guante distinto al del video.
- **26/12 20:55: el dueño aprueba subir la CBO Madre +15%, de $276.000 a $317.400, desde el 27/12 a las 00:00.**
  - Excepción a la regla del 19/12, decidida con datos: 4 días seguidos en alza (1,97 · 2,38 · 2,69 · 4,13).
  - Borrador cargado. Se publica a las 00:00 (tarea trig_01LyZZCdnu1UGRR5ToWQCjwt).
  - **Regla para volver atrás:**
    - Si domingo y lunes juntos dan ROAS < 1,9, el martes 29 a las 00:00 vuelve a $276.000.
    - Si da entre 1,9 y 2,3, queda en $317.400 sin subir más.
    - Revisión el lunes a las 23:30 (tarea trig_01DPdLEoRbuYqhVerWtGXxwP).
  - Meta pasa a ~$437k por día: Madre $317,4k + ROAS $120k.
- **27/12: el dueño comparte material de formación sobre escalado en Meta** (guardado en cerebro/formacion/escalado-en-meta-ads.md).
  - Ideas clave: el motor son los creativos nuevos y las estructuras multiplican; testear de lunes a miércoles y duplicar ganadores de jueves a domingo; parte de la cuenta en puja manual (CostCap, BidCap, ROAS) y parte en automática; CostCap de 7 conjuntos con pujas escalonadas, revisada 4 veces por día y reseteada a la noche.
  - Propuesta de adaptación pendiente del OK del dueño.
- **27/12: idea del dueño (todavía no armar): ABO de "segunda oportunidad"** para anuncios que vendieron bien con poco presupuesto en la Madre.
  - Candidatos (30 días): AD85 (ROAS 4,21), AD104 (3,78), amigoinvisible-01 (3,88), AD95 (3,78) y AD86 (5,18).
  - **Formato del dueño:** 1 conjunto por anuncio, **$10.000 por día cada uno, 2 días** (~$20.000 por anuncio, el CPA de equilibrio). Total $50k por día, riesgo máximo ~$100k.
  - **Decisión a los 2 días:**
    - 0 ventas: se apaga.
    - 1 venta (CPA ~$20k, en equilibrio): sigue solo si el ROAS es ≥ 1,9; si no, se apaga.
    - 2 o más ventas: ganador, pasa a la estructura de escala.
- **26/12 noche: PUBLICADA la ABO "27/12 ABO Segunda oportunidad – Guante"** (120252885139840738), con OK del dueño. Arranca el 27/12 a las 00:00, **sin fecha de fin** (lo decide el dueño).
  - 5 conjuntos a $10.000 por día cada uno ($50k en total), público amplio en Argentina, puja automática, optimización por compra.
  - Conjuntos y anuncios:

    | Conjunto | Anuncio |
    |---|---|
    | SO – AD85 (120252885140400738) | 120252885143070738 |
    | SO – AD104 (…141580738) | …143210738 |
    | SO – amigoinvisible-01 (…141620738) | …143350738 |
    | SO – AD95 (…141650738) | …143410738 |
    | SO – AD86 (…141680738) | …143570738 |

  - Cada anuncio usa el creativo original (misma publicación, conserva los me gusta). A AD104 se le apagaron los "site links" a otros productos.
  - En la Madre siguen igual.
  - **Decisión con ~$20k por anuncio (lunes o martes a la noche):**
    - 0 ventas: se apaga.
    - 1 venta: sigue si el ROAS es ≥ 1,9.
    - 2 o más ventas: ganador, pasa a la estructura de escala.
  - **Meta desde el 27/12: ~$487k por día** (Madre $317,4k + ROAS $120k + ABO $50k).
  - **Si un conjunto de la ABO gana: escala vertical de a +15%** (pedido del dueño).
    - Siguiendo la regla del 22/12 (no subir con menos de 4 días estables): 2 días de prueba a $10k, 2 días más a $10k para confirmar y, si sigue con ROAS ≥ 2,3, +15% por día ($10k → $11,5k → $13,2k → $15,2k…).
    - Una sola suba por día. Si un día da menos de 1,9, no se sube y se espera.
    - Cada suba, con OK del dueño.
  - **Corrección del dueño: en la ABO se sube desde el día 3.** Si después de los 2 días de prueba un conjunto es ganador (2 o más ventas, ROAS ≥ 2,3), +15% por día desde el día 3. Una suba por día y, si un día da menos de 1,9, no se sube. Excepción a la regla de 4 días, decidida por el dueño para esta ABO.
- **27/12 00:00: la Madre quedó en $317.400** (+15%), aplicado y verificado en Meta. Regla para volver atrás: se revisa el lunes 28 a las 23:30.
- **27/12 00:01: ROAS 2,1 – nuevos sube de $40.000 a $46.000** (+15%), por la regla aprobada: el sábado 26/12 cerró con ROAS 2,72 ($37k, 3 ventas). Verificado en Meta. Con esto, Meta queda en ~$493k por día.
- **27/12 11:35: comentarios de TikTok, 7 ocultos.** marisaromanutti2 (4: dice que nunca le llegó el producto y que no responden los reclamos), Gaston Volpe (no le sirvió con 3 bulldogs franceses), Di4B0liK4 (dice que le llegó un guante distinto al del video) y jonelio (dice que el video parece hecho con IA). Reclamos reales para que resuelva el dueño: marisaromanutti2 y Di4B0liK4.
- **28/12 11:35: comentarios de TikTok, 3 ocultos.** Romina dice que el guante no sirve y se rompe rápido. user6919458283062 se burla del contenedor. JJJ dice que compró y no recibió ninguna notificación. Para que resuelva el dueño: JJJ (reclamo de envío). Sin ocultar, para responder: Marcela Rueda ("mandé mensaje por IG") y user637855029028 ("¿cuántos kilos entran?", en el contenedor).
- **28/12: la Fábrica vuelve a hacer anuncios del guante** (decisión del dueño). Primera tanda de 3: "creen vs. realidad" (AD100), "pelo incrustado" (AD105 en corto) y unboxing con la oferta primero (AD43). El dueño no graba tomas nuevas. El pedido está en `fabrica-videos/guiones/pedido-2026-12-28-guante.md`. Van a la Madre con nombre `CS-20261229-…` y se juzgan con $16-20k.
- **28/12 17:35: se cierra la ABO de testeo** (decisión del dueño: "no vamos a usar más la ABO de testeo"). Con ~$20k por conjunto (27-28/12), aplicando la regla acordada:
  - **Pausados:** SO–AD85 ($19,2k, 0 ventas), SO–amigoinvisible ($19,2k, 0 ventas) y SO–AD86 ($21,1k, 1 venta, retorno 1,45).
  - **Siguen:** SO–AD104 ($22,3k, 2 ventas, retorno 3,28) y SO–AD95 ($20,3k, 2 ventas, retorno 4,82), a $10k cada uno.
  - No se suman conjuntos nuevos a la ABO. Los anuncios nuevos van a la Madre.
- **28/12: la Fábrica entregó la tanda del 29/12 (aprobada por el dueño):** CS-20261229-creen-vs-realidad-01 (30 s, sin voz), CS-20261229-pelo-incrustado-01 (22 s, voz de Kiara) y CS-20261229-unboxing-oferta-01 (15 s, voz de Kiara). Los sube el dueño a la Madre. En cada reporte se miden contra las metas: gancho de 3 s ≥ 35%, CTR ≥ 1,6%, retención al 25% ≥ 20% y pago iniciado ≤ $7.000. Se juzgan con $16-20k.
- **28/12 18:30: la tanda de la Fábrica del 29/12 quedó cargada en la Madre (ABIERTO), programada para el 29/12 a las 00:00** (pedido del dueño):
  - CS-20261229-creen-vs-realidad-01 (anuncio 120252910687790738);
  - CS-20261229-pelo-incrustado-01 (120252910688320738);
  - CS-20261229-unboxing-oferta-01 (120252910688440738).
  - Los videos se bajaron del Higgsfield del dueño. Llevan el mismo texto, título, link y botón que AD100.
  - Todas las mejoras automáticas de Meta están apagadas, incluido el contenido relacionado (extensiones del sitio, productos del catálogo).
  - Verificado en Meta: los 3 están ACTIVE, en revisión, con inicio 29/12 00:00.
- **28/12: contenedor TikTok +15% aprobado por el dueño:** de $30.000 a $34.500, se aplica el 29/12 a las 00:01 (tarea programada trig_01Ngsea7tFULzzd4u5z8nMbD).
- **28/12: renovación de TikTok con ganadores de Meta que todavía no estaban en TikTok** (decisión del dueño: antes que los videos de la Fábrica).
  - Elegidos por resultado en Meta (sep-dic):
    - AD105: retorno 3,74 y el mejor gancho de la cuenta;
    - AD51: retorno 3,04, 21 ventas;
    - AD63: retorno 2,77, 16 ventas.
  - De reserva para la tanda 4: AD60, AD99, AD95, AD86, AD71 y AD38.
  - Conjunto "Históricos Meta (tanda 3) – Compras – $30k" (1885856674010161), anuncio 1885856707264545, con UTMs, sin mejoras automáticas e inicio 29/12 00:00.
  - **Prendido con OK del dueño (28/12):** "165.000 más o menos por día me lo puedo bancar". TikTok queda en ~$164,5k por día: guante $130k + contenedor $34,5k. Verificado: activo, en revisión, arranca el 29/12 00:00.
  - **Tope nuevo de TikTok: ~$165k por día.** Para pasarlo, sigue haciendo falta el OK del dueño.
- **28/12: suba del 15% en los 3 conjuntos activos de Maximizar ROAS** (pedido del dueño: "los tres conjuntos están volando"). Se aplica el 29/12 a las 00:00 en punto, por pedido del dueño (borradores cargados, tarea trig_01Q7mwhWtnmDeKJTkb3vNyxy):
  - ROAS 2.0: $30.000 → $34.500. Retorno del 26 al 28: 3,27 / 4,56 / 8,25 (hoy parcial). 7 días ≈ 4,0.
  - ROAS 2.1: $50.000 → $57.500. Retorno del 26 al 28: 7,82 / 3,14 / 3,17.
  - ROAS 2.1 – nuevos: $46.000 → $52.900. Venía de subir el 27/12; 5 días seguidos con retorno ≥ 2,7 (hoy 4,43).
  - El único día flojo fue Navidad (25/12). Meta queda en ~$482k por día.
- **28/12 noche: SO–AD86 se vuelve a prender a $10.000 a las 00:00** (OK del dueño). Lo pausé a las 17:35 con 1 venta, pero Meta le asignó otra venta tarde y queda con 2 ventas y retorno 4,42 en $21.100: según la regla es ganador. Aprendizaje: antes de pausar por la regla de los $20k, esperar a que cierre el día, porque Meta asigna ventas con atraso.
- **28/12 noche: Oct-Nov en TikTok queda en $40.000 un día más** (decisión del dueño). Dio 2,10 el 27 y 0,82 el 28 (con $35.800 a las 21:55). Si el 29/12 vuelve a dar menos de 1,9, en el reporte de la noche se propone bajarlo a $30.000. No se apaga: en 7 días tiene retorno ~3.
- **28/12: regla para escalar la Madre a medida que la Fábrica le suma anuncios ganadores** (pedido del dueño):
  - **Cuándo:** si los últimos 2 días juntos dan retorno ≥ 2,3 y ninguno de esos días dio menos de 1,9, se propone **+15%** en el reporte de la noche.
  - **Cada cuánto:** una suba cada 2 días como máximo.
  - **OK:** **el dueño lo aprueba cada vez** ("pedime el ok cada vez"). Con su OK, sale a las 00:00.
  - **Volver atrás:** si después de una suba los 2 días siguientes dan menos de 1,9 juntos, se vuelve al monto anterior a las 00:00.
  - **Escalones:** $317.400 → $365.000 → $419.800 → $482.700.
  - **Próxima posible:** miércoles 30/12 a las 00:00 (a $365.000), si lunes 28 + martes 29 dan ≥ 2,3.
- **28/12 23:30: chequeo de la Madre (regla de la suba).** Domingo 27 + lunes 28: $695.400 de gasto, 41 ventas, **retorno 2,28** (27: 2,24 · 28: 2,32). Cae entre 1,9 y 2,3: **la Madre se queda en $317.400**, sin volver atrás y sin subir. No hay borrador de la Madre para publicar a las 00:00.
- **29/12 00:00: publicado y verificado en Meta:**
  - ROAS 2.0: $34.500. ROAS 2.1: $57.500. ROAS 2.1 – nuevos: $52.900. Los tres activos.
  - SO–AD86 activo de nuevo, a $10.000, con su anuncio activo.
  - La Madre sigue en $317.400, sin borrador.
  - Los 3 anuncios de la Fábrica (CS-20261229-…) figuran ACTIVE en la Madre.
  - Meta queda en ~$492k por día: Madre $317,4k + ROAS $144,9k + ABO $30k.
- **29/12 00:01: contenedor TikTok en $34.500** (+15%), aplicado y verificado. La tanda 3 de históricos está activa pero todavía en revisión de TikTok: arranca cuando la aprueben.
- **29/12: nuevo equilibrio del guante (bot de finanzas):** el proveedor subió el guante de $2.975 a $3.290 desde el 29/12 a las 10:52.
  - **Retorno de equilibrio ~2,0** (antes 1,9) y **costo por venta de equilibrio ~$20.500** (antes ~$20.800). Ya actualizado en config.json (roas_equilibrio 1,98).
  - Margen neto según el retorno: 2,0 → ~1% · 2,3 → ~7% · 2,5 → ~11% · 3,0 → ~18%.
  - **Aprobado por el dueño (29/12): las reglas pasan de 1,9 a 2,0.** Desde hoy:
    - se apaga un anuncio con retorno de 7 días < 2,0, o con ≥ $20k gastados sin ventas;
    - un anuncio con costo por venta > $20.500 se mantiene si su retorno es ≥ 2,0;
    - en la ABO, 1 venta sigue si el retorno es ≥ 2,0;
    - después de una suba (Madre, ROAS), se vuelve atrás si 2 días juntos dan < 2,0;
    - no se sube después de un día < 2,0;
    - en TikTok vale el mismo corte, medido con las ventas de la tienda.
    - Escalar sigue igual: retorno ≥ 2,3.
- **29/12 12:10: TikTok frenado desde las ~00:57** (aviso del bot de finanzas). Gastó $6.134 en la primera hora y después $0. Todos los conjuntos y las 2 campañas figuran en BUDGET_EXCEED, aunque las campañas tienen presupuesto ilimitado; la cuenta está habilitada y el saldo informado es 0. Probable tope de gasto de la cuenta o problema de pago. Lo tiene que revisar el dueño en Ads Manager → Pagos (el bot no toca pagos).
- **29/12 17:35: comentarios de TikTok, 2 ocultos.** rosario ("lo tengo y no es así") y marisaromanutti2 ("son insistentes para estafar", ahora en los videos de la tanda 3). marisaromanutti2 sigue comentando en cada anuncio nuevo: el dueño tiene que resolver su pedido.
- **29/12 noche: decisiones del dueño sobre el reporte:**
  1. **ABO "27/12 Segunda oportunidad" cortada en el momento** ("no sirve"): campaña 120252885139840738 PAUSADA y verificada. No se arman más ABO de testeo.
  2. **Maximizar ROAS no se baja:** ROAS 2.1 – nuevos sigue en $52.900, aunque el 29/12 dio 0,75.
  3. **TikTok, Oct-Nov: de $40.000 a $30.000 el 30/12 a las 00:00** (dio 0,92 y 1,20).
  4. **creen-vs-realidad sigue un día más.** Regla nueva: los anuncios nuevos tienen 2 días antes de juzgarse, porque Meta puede no haber encontrado el público el primer día.
  5. **Se apaga CS-20261204-arrepentido-01 el 30/12 a las 00:00** ($15.800 en 5 días, 0 ventas).
  6. **AD69 tiene un día más:** si el 30/12 no vende, se apaga el 31/12 a las 00:00.
  - Tarea de las 00:00: trig del send_later "00:00: pausar arrepentido-01 y Oct-Nov a 30k".
- **29/12 noche: 3 comentarios de TikTok ocultos** (pedido del dueño): Michelle Nicole ("compré 2 y no llegó el del video", tanda 3), Lu ("Estafadores", tanda 1) y Marita Fernandez ("no sirve, no saca nada", tanda 1). Michelle Nicole es clienta real: lo resuelve el dueño.
- **30/12 00:00: aplicado y verificado:** CS-20261204-arrepentido-01 PAUSADO en la Madre y Oct-Nov en TikTok a $30.000. Todos los conjuntos de TikTok activos (guante $120k: Oct-Nov $30k + tandas 1, 2 y 3 a $30k; contenedor $34,5k).
- **30/12 17:35: comentarios de TikTok, 1 oculto.** Joni.Villacorta respondió "No" a la pregunta "¿llega el mismo modelo del video?" (tanda 3). La pregunta de Di4B0liK4 queda visible, para que el dueño la responda.
- **30/12 ~19:00: decisiones del dueño, aplicadas EN EL MOMENTO** ("hacé todo ahora, no esperes a las 12"):
  - Se apaga **CS-20261229-creen-vs-realidad-01**: en 2 días gastó $161.400 con 3 ventas, retorno 0,72.
  - Se apaga **todo el conjunto ROAS 2.1 – nuevos** (solo tenía AD103, que dio 0,75 y 0,71). Maximizar ROAS queda en ROAS 2.0 ($34.500) + ROAS 2.1 ($57.500).
  - Se apaga **AD69**: era la regla del 29/12 y el 30/12 tampoco vendió.
  - meme-06 y AD85 siguen unos días más en la Madre (decisión del dueño).
  - Los 3 están verificados como PAUSED. Se borró la tarea de las 00:00.
  - Meta pasa a ~$409k por día: Madre $317,4k + ROAS $92k.
- **30/12 noche: TikTok cruzado con la tienda, 27-30/12** (pedido del bot de finanzas).
  - **Contenedor:** 22 pedidos, $1.448.000, con $127.900 de gasto. Retorno 11,3.
  - **Guante en total:** 19 pedidos, $742.600, con $446.300 de gasto. **Retorno 1,66, debajo del equilibrio (2,0).**
    - Tanda 2: 1,37 con UTM (el píxel dice 2,86).
    - Tanda 3: 0,58 con UTM en 2 días (el píxel dice 2,29).
    - Tanda 1 + Oct-Nov (sin UTM): 2,03 juntas.
  - Propuesta al dueño: apagar la tanda 3.
- **31/12: tanda 3 de TikTok APAGADA** (OK del dueño): en la tienda dio 0,58 en 2 días. El guante en TikTok queda en $90.000 por día (Oct-Nov + tandas 1 y 2) y el contenedor en $34.500. La tanda 2 se revisa el 2/1 con las ventas de la tienda.
- **31/12: la Fábrica entregó la tanda del 02/01 (aprobada por el dueño):** CS-20270102-unboxing-cuotas-01 (15 s, sin voz), no-compres-aspiradora-01 (21 s), vs-rodillo-01 (14 s) y unboxing-tira-01 (12 s). Los tres últimos llevan voz "Daniela" (Piper es_AR, libre). Le pedí los archivos a la Fábrica para subirlos a la Madre el 02/01 a las 00:00, si el dueño lo confirma.
- **31/12: tanda del 02/01 subida a la Madre (ABIERTO) con COPYS NUEVOS** (pedido del dueño: "vamos a testear nuevos copys").
  - Programados para el **02/01 a las 00:00**. Publicados y en revisión de Meta. Presupuesto de la Madre sin tocar ($317.400).
  - Título, descripción, botón y link: los mismos que AD100. Todas las mejoras automáticas apagadas. **Cambia solo el texto principal**, uno por video:
    - **C1 · unboxing-cuotas-01** (anuncio 120252960374150738): lista de beneficios: cuotas, despacho 48 h, garantía 60 días, +6.000 ventas.
    - **C2 · no-compres-aspiradora-01** (120252960376110738): gancho "no lo compres si te gusta pasar la aspiradora", superficies, sin repuestos.
    - **C3 · vs-rodillo-01** (120252960377930738): comparación con el rodillo y cierre con la garantía de 60 días.
    - **C4 · unboxing-tira-01** (120252960379080738): "mirá todo lo que sacó de UNA pasada" y prueba social.
  - Los copys son cortos y directos; el de AD100 es un testimonio largo. Se juzgan con la regla de los 2 días (03/01 a la noche).
  - Cómo se lee el test: video y copy cambian juntos, así que es una señal, no una prueba limpia. Si un copy anda, se prueba sobre un video ganador viejo (AD01/AD43).

## Propuesta de volumen creativo y estructura de testeo/escala (31/12/2026, A CONFIRMAR con el dueño)
Contexto: objetivo 2027 (`cerebro/objetivo-2027.md`), meta Q1: publicidad por pedido ≤ $13.000. Equilibrio ~1,88 (venta máx. ~$20.500).

**Volumen:** 3 creativos nuevos por día hábil (~15/semana): 1 concepto o ángulo nuevo (material nuevo), 1 variante de gancho de un ganador, 1 remix de formato (meme, UGC, oferta). Se espera que gane ~1 de cada 5-7.

**Meta: 3 campañas**
1. **Testeo (ABO, ~15% del presupuesto Meta, ~$60-80k/día):** 1 conjunto por tanda diaria (3 anuncios), público amplio. Reglas: si gasta ~$20.000 (1,5× la venta objetivo) sin vender → apagar; con ~$8-10k y CTR < 1% → apagar antes; **ganador** = venta ≤ $13.000 con ≥ 3 compras en 3-5 días.
2. **Madre (CBO, ~70%):** escala principal, solo ganadores probados (mismo ID de publicación), máximo 8-10 anuncios activos. Se suman ganadores en tandas 1-2 veces por semana. Subir 20-30% por día si el retorno de 3 días ≥ 2,6; viernes → sábado; bajar si 2 días < 1,88.
3. **Cost cap (~15%, presupuesto amplio):** los 3-5 mejores con tope de costo ~$13.000-14.000; gasta solo cuando consigue ventas a ese precio.
Alternativa si el dueño prefiere no abrir otra campaña: conjunto "Testeo" dentro de la Madre con gasto mínimo por conjunto.

**TikTok:** 1 campaña (Smart+ o manual) con 3-5 creativos, renovar 2-3 por semana (se gastan más rápido); estilo nativo.

## Estructura confirmada por el dueño (31/12/2026) — reemplaza la propuesta de arriba
1. **CBO Madre** con dos conjuntos:
   - **Conjunto "Testeo"** (ya está funcionando bien): ahí entran los creativos nuevos. **Gasto mínimo del conjunto: $20.000/día** (≈ venta de equilibrio).
   - **Conjunto activo** (el de siempre): se le suman los ganadores del testeo (mismo ID de publicación).
   - La Madre se **escala verticalmente** (subir presupuesto), con las reglas de escala de este archivo.
2. **Cost cap**: campaña aparte **en la misma cuenta publicitaria** (recomendado: comparte el píxel y el aprendizaje, y Meta no hace competir anuncios de la misma cuenta en la misma subasta). Tope ~$13.000-14.000 por venta, con los 3-5 mejores. Darle 3-5 días antes de juzgar: al principio puede gastar poco.
3. Ojo con el testeo: con $20.000/día compartidos entre todos los anuncios del conjunto, cada uno tarda más en juntar datos. Mantener **~6 anuncios activos como máximo** en Testeo (apagar rápido los que no arrancan) o subir el mínimo cuando se sumen más tandas. La suma de los mínimos de los conjuntos no puede pasar el presupuesto de la CBO.
4. Cuenta publicitaria de respaldo (opcional): como casi todas las ventas dependen de una sola cuenta, conviene tener una segunda cuenta "calentada" con poco gasto, solo como seguro por si restringen la principal.

## Ajuste del dueño (31/12/2026): un conjunto nuevo por día — reemplaza el "conjunto Testeo" fijo
- **CBO Madre** = conjunto **principal** (ganadores) + **un conjunto nuevo por día** con **5 anuncios nuevos** y **gasto mínimo** del conjunto. La Madre se sube en vertical.
- Nombre del conjunto: `T-AAAAMMDD` (tanda del día). Anuncios: `CS-AAAAMMDD-angulo-NN` (fábrica).
- **Parámetros recomendados:**
  - Gasto mínimo por tanda: **~$25.000-30.000/día** para 5 anuncios ($20.000 alcanza para 3).
  - Vida de cada tanda: **3 días** (4 como máximo) y se decide en la revisión de las 20 h.
  - **Gana** si la tanda vende a ≤ $13.000 con ≥ 3 compras → o se deja prendido ese conjunto (sin tocarlo) o sus ganadores pasan al principal con el mismo ID de publicación.
  - **Se apaga** si gastó ≥ 2× la venta objetivo sin llegar al equilibrio (venta > ~$20.500).
  - **Máximo ~4 tandas vivas a la vez** (~$100-120k/día de prueba). La suma de los mínimos tiene que dejar margen al principal dentro del presupuesto de la CBO.
  - Los 5 anuncios de cada tanda tienen que ser **bien distintos** (ángulo, toma de arranque, formato): si se parecen, Meta gasta en uno solo y los otros no se prueban.
- Lectura: Meta suele concentrar el gasto en 1-2 anuncios por conjunto. Los que casi no reciben gasto en 3 días se cuentan como "no elegidos" (señal floja), no como "sin probar".
- **31/12 17:35: revisión de comentarios de TikTok.** Se ocultó 1: Monita, "me mandaron uno que no es el original". Es un posible reclamo real y se le pasó al dueño. Quedaron visibles 2 preguntas sobre pelo corto, "precio??", "sirve para la ropa?!", un comentario mixto (julia) y un chiste (Carola).
- **31/12: el guante baja a $2.853 desde el 01/01** (lo informó el bot de finanzas). El ROAS de equilibrio pasa a ~1,92 y el CPA a ~$21.150. Con ROAS 2,0 el margen es ~2%; con 2,5, ~12%; con 3,0, ~19%. **Las reglas de apagado y de vuelta atrás siguen en 2,0**: el 2,0 sigue siendo un buen piso porque el cálculo no incluye los impuestos de las facturas ni el impuesto al cheque. Cambiarlas lo decide el dueño.
  - **Corrección del bot de finanzas, el mismo día:** el equilibrio REAL es **~1,97** y el CPA **~$20.600**. Suma lo que faltaba: impuesto al cheque ~0,9%, apps ~$50k por mes y reenvíos ~1,5%, todo estimado. La publicidad no lleva IVA ni percepciones porque se paga con DolarApp. El piso de 2,0 sigue siendo el correcto.
- **31/12: el dueño aclara que el breakeven real del guante es ROAS 1,97.** Es solo el dato y no cambia ninguna regla. Foto de 7 días en Meta: todos los anuncios con gasto real están arriba de 1,97 (el más bajo es AD106, con 2,56).

## REGLA DE ESCALA (aprobada por el dueño 31/12/2026) — manda sobre las reglas de escala anteriores
El dueño quiere **escalar fuerte**, todos los días, en todos los conjuntos de Meta y en TikTok. En cada charla de las 20 h, mirando el **retorno de los últimos 3 días de cada conjunto**, proponer para las 00:00:

| Retorno 3 días (Meta) | Acción |
|---|---|
| **≥ 2,8** | **+30%** de presupuesto |
| **2,4 – 2,8** | **+20%** |
| 2,1 – 2,4 | Mantener |
| < equilibrio (1,97) dos días seguidos | Bajar 20-30% (o apagar si es una tanda de prueba) |

- **Equilibrio** = ticket cobrado ÷ ganancia bruta por pedido (al 31/12/2026: $40.400 ÷ $20.800 ≈ 1,94). Recalcularlo cada semana con `cerebro/tiendanube.py` y actualizar `config.json`.
- **Freno de mano:** si durante **3 días seguidos sube el gasto total pero no sube la ganancia neta del día** (la del bot de finanzas, `bot-finanzas/historial.md`), frenar la escala aunque los conjuntos se vean bien, y avisarle al dueño.
- **TikTok** se atribuye de más (visualizaciones): escalar desde ~2,8 según TikTok, o si suben los pedidos totales en Tiendanube al subirle.
- Máximo +30% por día por conjunto. La CBO Madre se sube en vertical siguiendo la misma escalera sobre su retorno total.
- El bot propone; el dueño aprueba en la charla y los cambios se cargan a las 00:00.

## Excepción de fiestas (dueño, 31/12/2026)
- **No escalar nada para el 01/01** (la noche del 31/12 no se suben presupuestos): es un día raro.
- El 01/01 **no cuenta** en la ventana de 3 días de la escalera: el 02/01 y el 03/01 decidir con los días previos al 31/12 + los días normales que haya.

## Puja por ROAS mínimo ("M. ROAS Guantes – Escala", al 31/12/2026)
- Conjunto **ROAS 2.0** (piso de ROAS 2,0): 10-30/12 gasto $756k, 61 compras, **ROAS 3,27, venta $12.400**; últimos 7 días ROAS 4,84 (venta $8.800). Gasta ~$30-37k/día.
- Conjunto **ROAS 2.1** (piso 2,1): 10-30/12 gasto $990k, 74 compras, **ROAS 3,02, venta $13.400**; últimos 7 días 3,41. Gasta ~$50-62k/día.
- Madre (ABIERTO) mismo período: ROAS 2,58, venta $15.500; últimos 3 días 2,17.
- **Validados**: 3 semanas, +60 compras cada uno, siempre por encima del equilibrio y mejor que la Madre. Son los más seguros para escalar porque el piso de ROAS frena el gasto si no hay ventas a ese retorno.
- Al escalar: subir presupuesto según la escalera. Si no gastan más aunque tengan presupuesto, es el piso el que frena: alimentarlos con creativos ganadores nuevos o probar un duplicado con piso 1,9-2,0 (con OK del dueño).
- **31/12: el dueño confirma el equilibrio del guante en 1,97, no 1,94.** Vale para la escalera y para todo cálculo de equilibrio.
- **31/12 20 h: el dueño aprueba 3 cambios en TikTok para las 00:00 del 01/01.** Apagar la tanda 2; Oct-Nov y Tanda 1 de $30.000 a $22.500; contenedor de $34.500 a $30.000. Base: el guante dio 1,57 en la tienda del 27 al 31/12. Hay una tarea programada para las 00:00 (trig_01PncBS2n6GAsdx4TUWXLkSG). El dueño: "vemos mañana qué hacemos pasado en TikTok. Hay que remontarla" → el 01/01 armar un plan para el guante en TikTok a partir del 02/01.
- **01/01 00:00: los 3 cambios de TikTok están aplicados y verificados.** Tanda 2 apagada; Oct-Nov y Tanda 1 a $22.500; contenedor a $30.000. TikTok queda en ~$75.000 por día.
- **01/01 noche, decisiones del dueño:** "no escales hoy en Meta, veamos cómo reacciona mañana sábado"; en TikTok, renovar.
  - **Meta:** no se toca (ni ROAS 2.0/2.1 ni la Madre). Se vuelve a mirar la escalera el sábado a la noche.
  - **TikTok tanda 4 creada:** conjunto 1886231465604114, anuncio 1886231506028738. Videos AD99, AD95 y AD86, a $22.500, con UTM, sin mejoras automáticas. Arranca programada el 02/01 a las 00:00. AD60 quedó afuera: en Meta solo está en 360p y TikTok lo rechaza por baja resolución.
  - **TikTok queda en ~$97.500 por día:** Oct-Nov $22.500 + Tanda 1 $22.500 + Tanda 4 $22.500 + Contenedor $30.000.
- **01/01: AD105 (Madre, 120252820742590738) queda en observación.** Del 29/12 al 01/01 dio 1,87 (incluye el 01/01 parcial, con $21.700 y 0 ventas); en 7 días, 3,33. Decisión del dueño: esperar. El sábado 02/01 a la noche, si tampoco vende o el acumulado sigue debajo de 1,97, proponer apagarlo a las 00:00 del domingo.
