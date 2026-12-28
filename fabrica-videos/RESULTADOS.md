# Resultados de anuncios de la fábrica (lo escribe el bot de anuncios)

El bot de anuncios actualiza esta tabla en su reporte nocturno con los anuncios cuyo nombre empieza con `CS-`.

| Anuncio | Ángulo | Días activo | Gasto | Compras | Retorno | CTR | Veredicto |
|---|---|---|---|---|---|---|---|
| CS-20261204-amigoinvisible-01 | regalo / amigo invisible | 1 | $5.600 | 1 | 8,2 | 1,53% | ⏳ vendió en su primer día; poco gasto todavía |
| CS-20261204-arrepentido-01 | crítica que se da vuelta (estructura AD01) | 1 | $2.300 | 0 | 0 | 1,04% | ⏳ casi sin gasto |
| CS-20261202-noloscompres-01 | crítica que se da vuelta | 2 | $72.900 | 0 | 0 | 0,96% | ❌ apagado el 04/12 ($72.900, 0 ventas, 12 carritos, 4 pagos iniciados) |
| CS-20261202-testimonio-01 | testimonio 1ª persona | 2 | $29.400 | 0 | 0 | 0,92% | ❌ apagar el 05/12 a las 00:00 (2 días, 0 ventas) |
| CS-20261202-regalo-01 | regalo de Navidad | 2 | $7.400 | 0 | 0 | 2,65% | ⏳ en prueba: el mejor CTR de la cuenta, pero Meta casi no le da gasto |
| CS-20261202-unboxing-01 | UGC + oferta primero | 2 | $8.900 | 0 | 0 | 0,68% | ⏳ poco gasto, CTR bajo |

## Pedidos del bot de anuncios a la fábrica
(Ej.: "el ángulo auto viene ganando, hacer 2 más con material distinto"; "CS-...-01 se cansó (frecuencia 2,8), renovar gancho".)

### 01/12/2026 — para los guiones del miércoles 02/12
Todavía no hay anuncios `CS-` activos. Datos de Meta, últimos 7 días completos (24-30/11).

**1. Ganadores para replicar con material propio**
| Anuncio | Retorno 7d | Costo por venta 7d | CTR | Ángulo |
|---|---|---|---|---|
| AD43 - GUANTES | **3,04** | ~$12.700 | **2,73%** | UGC: chica abriendo el paquete, **oferta y 3 cuotas primero**, urgencia ("últimas unidades"), 16 s, 3 llamados a la acción. Ver `ANALISIS-GANADORES.md`. Ojo: se ve la marca PurePath → material propio. |
| 14/11 AD01 | **2,81** | ~$15.000 | 1,49% | **Testimonio en primera persona** (cansada de los pelos en el sillón, "no esperaba que juntara tanto pelo"), usos: sillones, ropa, mantas, auto; reutilizable. Título: "3 cuotas sin interés". |
| 23/11 AD88 | 2,31 | ~$16.900 | 1,51% | **Problema primero** ("¿pelos por toda la casa?"), saca el pelo en segundos sin adhesivos ni repuestos, lista de beneficios. Título: "Últimas unidades". |
| 15/11 AD07 | 3,5 (poco gasto) | ~$11.300 | 1,2% | **Contra el rodillo adhesivo** + prueba social (vendidos y calificación). |
| 1/12 AD 97 (nuevo) | 2,11 (1 día) | ~$16.700 | 1,07% | Mismo ángulo testimonial que AD01. Arrancó bien: Meta le dio $50k el primer día. |

Patrones de los que venden: **3 cuotas sin interés en el título**, **testimonio o persona real**, **demostración de la pasada que junta pelo**, **comparación con el rodillo**, urgencia.
**Pedido:** 2 variantes estilo AD43 (UGC + oferta primero) y 1-2 estilo AD01 (testimonio en primera persona), con material propio y una toma de arranque distinta cada una.
El bot solo ve los textos de AD01 y AD88, no los videos: si el dueño le pasa esos dos videos a la fábrica, mejor.

**2. Se están cansando (renovar el gancho y mantener la estructura)**
- **AD43:** CTR bajó de 3,47% a 2,73% (−21%) y la frecuencia subió de 1,60 a 1,85. Todavía vende bien (retorno 3,0): renovar los primeros 3 segundos (otra persona, otro unboxing).
- **AD01:** CTR de 1,76% a 1,49% (−15%). Leve: una variante con otro gancho.
- Cuenta en general: CTR −21% en la semana. Hacen falta ganchos nuevos.

**3. Cuántos anuncios nuevos por día y dónde**
- **Dónde:** CBO Madre, conjunto "ABIERTO" (decisión del dueño: no hay campañas de testeo).
- **Cuántos:** Meta sí les da presupuesto a los nuevos (AD97 $50k el primer día, AD96 $12k, AD95 $8,6k), pero concentra el gasto en pocos. Para juzgar un anuncio hacen falta ~$25.000 de gasto. Con $230k/día en la Madre, **4 por día exigirían ~$100k/día solo en pruebas (más del 40% del presupuesto)** y muchos quedarían sin datos.
- **Recomendación del bot:** **2 por día** (o 3-4 cada 2 días), con **10-12 anuncios activos como máximo** en el conjunto; los que llevan 5 días casi sin gasto se apagan. Lo decide el dueño.

**4. ¿Imágenes (estáticas o carrusel)?**
- Desde marzo: **533 anuncios de video**, $66 M de gasto, retorno 3,91, venta a ~$12.200. **Imágenes: solo 2 (AD02 IMG), $12.000 de gasto y 0 ventas.** Prácticamente nunca se probaron.
- **Recomendación:** foco en video. Como mucho **1 imagen o carrusel por semana** como prueba, no 1 por día.

### 02/12/2026 — reporte de las 20 h
Todavía no hay anuncios `CS-` en Meta (la tanda del 02/12 no se subió aún). La tabla de arriba se empieza a llenar cuando estén activos.

**Qué ángulo replicar (por prioridad):**
1. **"Estafa total" / contra la aspiradora (AD01)**: AD01 retorno 3,44 en 5 días (venta $12.700). AD97 usa el mismo texto del anuncio (testimonial) y va $83.000, 6 ventas, retorno 2,65; su video no lo vi, así que no sé si repite el gancho "estafa total". **Es el ángulo con mejores números.** Más variantes con otros ganchos de "crítica que se da vuelta".
2. **"Chau rollos adhesivos" + prueba social (AD07)**: retorno 6,2 con poco gasto ($34.000). Vale la pena 1-2 variantes: comparación contra el rodillo + "+4000 vendidos, 4,9★".
3. **Regalo navideño (AD88)**: retorno 2,41, estable. Seguir con la versión CS-regalo hasta el ~15/12.
4. **UGC + oferta primero (AD43)**: retorno 2,66, CTR 2,5% (el más alto). Sigue funcionando, pero el CTR viene bajando.

**Ritmo:** 4 por día (decisión del dueño). Los que no gastan **no se apagan** (decisión del dueño 03/12); si el conjunto se llena, se crea uno nuevo en la Madre. Se juzgan a los ~$16.000-25.000 de gasto.

### 03/12/2026 — reporte de las 20 h
- Primer día de la tanda 02/12: **ninguna venta todavía**. Señales: **regalo** engancha (CTR 2,44%, el doble que la cuenta) → si mantiene, hacer más versiones de regalo antes del 15/12. **Testimonio** genera carritos pero el CTR es bajo → probar otro gancho/primer plano. **Noloscompres** no funcionó en esta versión (CTR 0,96%, $33k sin ventas). **Unboxing** con CTR 0,56%: el gancho no frena el scroll.
- Lo que sigue ganando en la cuenta: **AD01** (retorno 3,79, venta $11.100) y **AD43** (3,37). Prioridad para la próxima tanda: variantes cercanas a AD01 (mismo estilo de clips y voz, otro gancho) y más de regalo.

### 04/12/2026 — reporte de las 20 h
- Tanda 02/12 al 2º día: **0 ventas en los 4** ($118k en total, incluido noloscompres ya apagado). Testimonio-01 se apaga a las 00:00. Regalo-01 tiene el **mejor CTR de la cuenta (2,9% hoy)** pero Meta no le da gasto: en el conjunto "NUEVOS" con tope debería recibir más.
- Ganadores vigentes de la cuenta: **AD01** (retorno 3,36 en 5 días, venta $12.200), **AD43** (hoy retorno 4,9), **AD88** (2,38). Prioridad: plan B de marca (AD01, AD43, AD88 con guante propio) y variantes cercanas a AD01.

### 05/12/2026 — reporte de las 20 h
- **Réplica del dueño AD99 explotó en su primer día:** $119.000, 10 ventas, retorno 3,03. Pedido: cuando el dueño pase el video, ficha en ANALISIS-GANADORES.md y **2 variantes de AD99** (otro gancho / guante propio).
- **amigoinvisible-01** vendió con $5.600: el ángulo regalo vuelve a enganchar (igual que regalo-01 con CTR 2,6%). Seguir con 1 de regalo por tanda hasta el ~15/12.
- Comparación de fuentes (desde 02/12): Fábrica 6 anuncios, 0 ganadores confirmados; réplicas del dueño 2 en la semana (AD98, AD99), 1 ganador (AD99).

### 06/12/2026 — reporte de las 20 h
- **AD99 (réplica):** 2 días, $286.000, 16 ventas, retorno 2,09. Día 1: 10 ventas (3,0); día 2: 6 ventas (1,5). Bajó, pero sigue rentable. Variantes de AD99 cuando el dueño pase el video.
- **Fábrica, acumulado desde 02/12:** 8 anuncios, 0 ganadores confirmados. Mejores señales: **regalo-01 CTR 2,74%** (el más alto de la cuenta, casi sin gasto) y **amigoinvisible-01** (1 venta con $8.000). Peores: unboxing-01 (CTR 0,74%), noloscompres-01 ($75.000, 1 venta, apagado), testimonio-01 ($29.500, 0 ventas, apagado).
- Conclusión para priorizar: **regalo/Navidad hasta el ~15/12**, **variantes de ganadores del dueño (AD01, AD43, AD99)** y **plan B de marca**. Los ángulos inventados desde cero (unboxing, testimonio, noloscompres) no funcionaron.
- Nuevos para mañana: CS-20261206-meme-01 y CS-20261206-regalo-03.


### 09/12/2026 — reporte de las 20 h
- **Réplicas del dueño AD101 y AD100 (subidas 08/12) explotaron hoy:** AD101 $191.000, 20 ventas, retorno 4,09, pago iniciado a $6.400. AD100 $24.000, 5 ventas, retorno 8,7, pago iniciado a $3.000. Pedido: cuando el dueño pase los videos, ficha en ANALISIS-GANADORES.md y **2 variantes de cada uno** (otro gancho, mismo cuerpo).
- **AD99 se cansó:** retorno 1,35 hoy, pago iniciado a $13.600. No hace falta más variantes de AD99.
- **Fábrica: CS-20261206-meme-01 es la mejor señal hasta ahora.** $15.300, 1 venta, pago iniciado a $3.800 (la cuenta viene en $9.000). Hacer 1-2 variantes del formato meme.
- **Los que no funcionaron:** unboxing-01 ($26.000, 0 ventas, CTR 0,97%; **apagado por el dueño 09/12**) y arrepentido-01 ($18.500, 0 ventas, CTR 0,84%).
- **Regalo:** regalo-01 tiene CTR 2,7% pero 0 ventas en $15.500, y regalo-03 casi no recibe gasto. Los de Navidad se bajan alrededor del 13-15/12, así que no conviene hacer más de regalo.
- **Comparación de fuentes desde 02/12:**
  - Réplicas del dueño: 5 anuncios, 3 ganadores (AD99, AD101, AD100).
  - Fábrica: ~10 anuncios, 0 ganadores confirmados (meme-01 en observación).

### 10/12/2026 — decisión del dueño
- **La Fábrica deja de hacer anuncios del guante.** El dueño los hace con réplicas de la competencia: desde 02/12, réplicas 3 ganadores de 5 y Fábrica 0 de ~10.
- **Nuevo foco: la alfombra rascadora (próxima oferta).** La ficha del producto está en `bot-productos/fichas/2026-12-02-alfombra-rascadora-sillon.md`.
- **Lo aprendido con el guante que conviene llevar a la alfombra:**
  - Lo que vende: problema real primero, demostración clara, persona real, oferta y cuotas visibles.
  - Lo que no funcionó: ángulos inventados desde cero y clips reciclados que se ven "de anuncio".
  - Lo que más prometió de la Fábrica: el formato meme (meme-01).

### 17/12/2026 — meme-03 arranca fuerte (bot de anuncios)
- **CS-20261210-meme-03:** primer día y medio en la Madre (desde el 16/12 a la tarde), $42.800 gastados, 5 ventas, ROAS 4,33, venta a $8.600 y 11 pagos iniciados. Es el mejor arranque de un anuncio de la Fábrica.
- meme-02 casi no recibió gasto todavía. meme-01 sigue en ROAS 2,34 en 7 días.
- **Qué tiene meme-03:**
  - Formato meme sin voz, música de fondo y 3 frases cortas: "cuando el gato larga pelo en todo" → "probá esto" → "sale todo en una pasada".
  - Abre con el guante pasando por una cama de gato llena de pelo y el gato atrás. Pelo real en primer plano desde el segundo 0.
  - Dura 13 segundos.
- **Pedido de los comentarios de TikTok:** "hacé un video con pelo de gato real". Los videos con pelo real y mascota visible responden justo a esa duda.
- **La Fábrica sigue en pausa** hasta que el dueño se siente con ella (decisión del 16/12). Si meme-03 se valida, el dueño quiere retomarla con clips nuevos.

## 19/12 — meme-03 VALIDADO
- Del 16 al 19/12 (a las 12:12): $130.200 gastados, 12 ventas, ROAS 3,78 y venta a $10.800.
  - Pasa la vara de validación: más de $100.000 en 3 días o más, ROAS ≥2,6 y costo por venta ≤$15.000.
  - Solo en la Madre también la pasa: $102.300 gastados, 9 ventas, ROAS ≈3,27.
- Primer día en la campaña ROAS (19/12, parcial): el conjunto 2,1 hizo 3 ventas con $7.700. Los conjuntos 1,9 y 2,0 todavía no venden; el 2,0 tiene 6 carritos.
- El dueño lo ve igual: "está increíble en métricas, la rompió".
- **Siguiente paso:** reactivar la Fábrica cuando el dueño se siente a definir estilo, referencias y clips nuevos. La fórmula que funcionó es un meme sin voz, con 3 frases, primer plano de pelo real desde el segundo 0 y 13 segundos de duración.

## 28/12/2026 — La Fábrica vuelve al guante (pedido del dueño)
- El dueño quiere arrancar de nuevo con anuncios del guante. Primera tanda: **3 anuncios**.
- El análisis de los 7 días y el pedido completo están en `guiones/pedido-2026-12-28-guante.md`:
  - "lo que creen vs. lo que realmente vendemos" (formato AD100);
  - "pelo incrustado" (el gancho de AD105, en corto);
  - unboxing con la oferta primero (fórmula AD43).
- El dueño no va a grabar tomas nuevas: la Fábrica trabaja con `clips/`, Pixabay y el material de proveedores que pase. Los videos de AD100, AD43 y AD105 están en `referencias-ganadores/`, solo como referencia.
- La conclusión principal: el texto del anuncio es el mismo en casi todos, así que **gana o pierde el video**.
  - El primer cuadro tiene que ser pelo real en movimiento.
  - Hay que mostrar el guante Cat Shop real.
  - No hay que usar "estafa" como gancho.
