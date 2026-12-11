# Método Bid Cap + Cost Cap (clase de un alumno de Lauti Cardoso, guardada el 12/12/2026)

> Lo cuenta un alumno de la mentoría con una marca de indumentaria: facturó más de US$1 M y 30.000 ventas en un año.
> Con este método pasó de $1,2 M a $3,2 M de gasto en 2 días, y el ROAS subió de 3,08 a 3,46.
> **Idea central:** la **Bid Cap** sirve para ganar gasto rápido (encontrar las pujas ganadoras); la **Cost Cap** sirve para mantenerlo estable.

## 1. Requisito previo: segmentos de audiencia en Meta
- Se configuran en el Administrador de anuncios → Configuración de la publicidad → segmentos de audiencia:
  - **Público activo:** gente que todavía no compró pero conoce la marca (visitantes de la web de los últimos 30 días, interacción).
  - **Clientes existentes:** compradores de todo el tiempo, por el píxel (compras) o con la lista de ventas de la tienda.
- Sin esto, Meta no puede separar **público nuevo / activo / clientes** en los desgloses. Cuanto antes se cargue, más historia junta.

## 2. Cómo elegir los creativos para la Bid Cap
1. **Gasto alto en relación al ROAS.** No sirve gasto alto con ROAS malo.
2. **Que funcione en público nuevo.** Es la escala más predecible: lo que vende en público nuevo después funciona en el resto del embudo.
   - En un video de prospección o de mitad de embudo, el gasto en público activo **nunca** puede ser mayor que en público nuevo.
   - En uno de retargeting es normal que lo sea, pero igual tiene que andar en público nuevo.
3. **Métricas secundarias.** Carrito barato y pago iniciado barato. Aunque tenga poco gasto, es una señal fuerte.
   - Si la CBO de testeo le pasa todo el gasto de un día para el otro, es otra señal fuerte.
4. **Gasto mínimo:** ~US$100 (≈ $150.000 en nuestra cuenta).
5. **Equilibrio entre CTR y tasa de conversión.** Si las dos son buenas, el creativo está listo y no hay que iterarlo, solo darle presupuesto. Si convierte poco, hay que iterarlo.
6. **Cantidad:** ideal **6 creativos o más**, y mezclar prospección, mitad de embudo y fondo de embudo (envío gratis, objeciones, dolor → solución → producto). Con 3 bien elegidos igual le funcionó.

## 3. Cómo armar la Bid Cap
- **Puja central = CPA promedio de esos creativos × 2.**
- **ABO con 11 conjuntos:** la puja central, 5 para arriba y 5 para abajo, de a US$1 (≈ $1.500).
  - Así se aísla una sola variable: la puja (los creativos son los mismos en todos los conjuntos).
- **Presupuesto inicial por conjunto:** ~US$50 (≈ $75.000).
- **A las 24 h** se ve qué pujas venden. **A las 48 h** se apagan las que no: hay que apagar sin miedo, que para eso se arma en ABO.
- **Pujas intermedias:** entre dos pujas ganadoras se abre una en el medio (medio dólar ≈ $750).
  - Ejemplo de la clase: ganaron $30.500 y $32.000, entonces abrió $31.250, que fue la mejor. La de $32.750 la apagó.
- **Escala:**
  - La puja que da el ROAS **en público nuevo** se escala verticalmente con tranquilidad.
  - La que gasta mucho en público activo se deja como está: retargetea dentro de la campaña.

## 4. Cómo manejar la Cost Cap (estabilidad)
- **Tope = CPA objetivo.** La variable pasa a ser el gasto, no el CPA (al revés que "volumen más alto", donde el gasto es fijo y el CPA varía semana a semana).
- **Presupuesto:** flexible, ~**80% de lo que hoy se gasta** en esos creativos. En un buen día gasta todo, o más; en uno malo, menos.
- **Reglas diarias:**

| Lo que pasa | Qué hacer |
|---|---|
| Gasta el presupuesto **y** toca el CPA objetivo | **Subir el presupuesto** (recomendado) o bajar un poco el tope para ganar margen. |
| Gasta el presupuesto pero **no** toca el CPA objetivo | Subir un poco el tope (ej. 15 → 15,05), o mejor **iterar los creativos**: si convierte bien pero el CTR es bajo, buscar más CTR. |
| **No** gasta **y no** toca el CPA objetivo | Faltan **creativos nuevos**. Meta te está diciendo que todavía no es momento de Cost Cap. |

## 5. Cómo lo aplicamos en Cat Shop (borrador del bot, a validar con el dueño)
- **Equilibrio:** ROAS 1,88, CPA de equilibrio ~$20.500, ticket ~$38.500.
- **Ganadores al 10/12** (CPA aproximado):
  - AD101: ~$9.500
  - AD100: ~$9.300
  - AD01: ~$12.300
  - AD43: ~$11.000
  - Promedio: ~$10.500. **Puja central ×2 ≈ $21.000.**
- **Limitación de presupuesto:** 11 conjuntos × $75.000 = $825.000/día de tope. Es demasiado para nosotros.
  - Versión adaptada: **5-7 pujas** de $18.000 a $24.000 cada $1.500, con **$30.000-40.000 por conjunto**.
  - A las 24-48 h se apagan las malas y se abren pujas intermedias.
- **Antes de armarla:**
  1. Cargar los segmentos de audiencia (público activo y clientes) y empezar a mirar el desglose por público nuevo.
  2. Juntar 6 creativos que cumplan los criterios (hoy tenemos 4 candidatos + AD102 en prueba).
  3. Ver cómo rinde la campaña de ROAS mínimo (11/12), que es otra forma de puja. Se evalúa el lunes 14/12.

## 6. Chequeo de los jueves (reporte de las 20 h, para programar el viernes a las 00:00)
- **Candidatos a Bid Cap:** creativos con ≥ $150.000 gastados, ROAS ≥ 2,6 y carrito y pago iniciado más baratos que el promedio de la cuenta. Una vez cargados los segmentos, también que vendan mayormente en público nuevo.
- **Si hay ≥ 6 candidatos** (o 3-4 muy fuertes y el dueño quiere escalar), proponer armar la Bid Cap con las pujas calculadas.
- **Si ya hay Bid Cap o Cost Cap andando:** aplicar las reglas de las secciones 3 y 4 y decir qué puja o tope tocar.
