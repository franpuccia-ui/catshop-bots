# Fábrica de videos — estilo Cat Shop

Definido con el dueño el 30/11/2026. Marca en `cerebro/marca/` (logos y `branding.txt`).

## Regla de oro: MINIMALISTA
Nada grotesco. Textos chicos y limpios, como un subtítulo de TikTok/Reels, no como un cartel. Se puede variar, pero siempre sobrio.

## Marca
- Colores: azul principal `#1F3A5F` · azul CTA `#4F7CAC` · celeste `#DCE6F2` · gris texto `#4A5568` · blanco.
- **No usar naranja ni el logo "SALE"** (eran de la semana de descuentos, ya terminó).
- Tipografía: **Poppins Medium** para los textos del video (Regular para textos secundarios). Archivos en `fabrica-videos/fuentes/` (licencia OFL). Instalar con `cp fabrica-videos/fuentes/*.ttf ~/.fonts/ && fc-cache -f`, o pasar `fontsdir` al filtro `ass` de ffmpeg.

## Textos en pantalla (plantilla: `plantilla-subtitulos.ass`, video 720×1280)
- Poppins Medium, **blanco**, todo en **minúscula** y en tono de charla ("mirá todo el pelo que saca en una sola pasada").
- Tamaño: gancho 50, resto 46 (en la escala 720×1280). Centrado, a media altura (~y=520-560).
- Dos variantes de fondo aprobadas:
  - **plano**: blanco con sombra suave, sin caja (como la referencia del dueño).
  - **caja**: fondo azul `#1F3A5F` semitransparente (~65%) detrás de cada línea.
- Máximo 2 líneas cortas. Aparecen y desaparecen con un fundido suave (0,12 s).
- **Prohibido:** textos gigantes, cajas sólidas grandes, varios colores, mayúsculas gritadas.

## Gancho vs. subtítulos (aclaración del dueño, 30/11)
- La referencia minimalista es para los **subtítulos de la voz en off**: mantener ese estilo (chico, blanco, minúscula) y jugar con eso.
- **El gancho (primer frame / primeros 3 s) puede usar OTRA tipografía**, con más personalidad, para frenar el scroll. Tiene que seguir siendo prolijo y no grotesco: probar distintas fuentes y tamaños por tanda y anotar cuál funciona.
- Las dos versiones minimalistas (plano y caja) quedan aprobadas tal como están. No rehacerlas.

## Voz en off (30/11)
- **Lo más argentina posible** (solo se pauta en Argentina): acento rioplatense, voseo ("mirá", "probalo", "tenés") y palabras de acá. Nada de español neutro.
- **Voces elegidas por el dueño (30/11): Valeria, Malena y Tomás.** Ir variando entre las tres (no repetir la misma voz en dos anuncios seguidos de la misma tanda).
  - Valeria (mujer, alegre, juvenil) — `9oPKasc15pfAbMr7N6Gs`
  - Malena (mujer, cálida, dinámica) — `p7AwDmKvTdoHTBuueGvP`
  - Tomás (hombre, joven, rioplatense) — `QK4xDwo9ESPHA4JNUpX3`
  - Modelo: `eleven_multilingual_v2`; ajustes de partida: stability 0,45 · similarity 0,8 · style 0,2.
- ElevenLabs: las voces de la biblioteca **solo funcionan por API con plan pago** (Starter). Con el plan gratis no se pueden usar. Además, para publicar hace falta licencia comercial (Starter).
- Guiones cortos y naturales, como si lo contara un cliente.

## Cierre
- Últimos ~3,5 s: `placa-final.png`: panel blanco chico con logo horizontal, botón "Pedilo hoy" (`#4F7CAC`) y "envío a todo el país". Fundido de 0,4 s.

## Lo que gustó / no gustó
- 30/11: entre gancho "problema" (A) y gancho "momento satisfactorio" (B), **gustó más B** (empezar con la bola de pelos saliendo del guante).
- 30/11: **no gustó** la versión con textos grandes en caja azul sólida y naranja: "muy grotesca". Pidió subtítulos minimalistas.

## Material
- Solo material **propio** (grabado por el dueño) o con permiso (proveedor/fabricante, sin marcas ajenas).
- Los videos de otras marcas o creadores se usan **solo como referencia** (`REFERENCIAS.md`), no se reutilizan en los anuncios.

## Reglas de testeo (del dueño)
- **No subir dos variantes casi iguales del mismo video al mismo tiempo**: Meta las toma como el mismo anuncio. Del mismo material se sube UNA versión por tanda; las otras quedan de reserva para cuando se canse. La diversidad real viene de **material distinto** (otras tomas, otros ángulos: ropa, auto, cama, regalo).

## Indicaciones del dueño (02/12/2026) — mandan sobre lo anterior
- **Prolijo y minimalista siempre.** Nada de tipografías grandes ni bloques de texto. **No más cajas azules** detrás de los subtítulos (el estilo "caja" queda descartado). Sin naranja ni "Cat Shop Sale".
- **Cartel arriba, dentro de la zona segura de Reels** (debajo del 14 % superior, ~y=200 en 720×1280): texto corto y visual tipo oferta ("3 cuotas sin interés"), como el sticker de sus ganadores pero prolijo: píldora chica con colores de marca (receta `cartel`: `celeste`, `blanco`, `azul`, `azul-oscuro` o `linea`). Solo datos reales.
- **Subtítulos chiquitos, al centro y un poco abajo** (~y=730), como en sus anuncios. Estilos `mini`, `mini-inter`, `mini-semibold`.
- **Gancho de texto:** se puede jugar con tipografías y frases, pero minimalista y acorde a la marca (`inter-light`, `inter-semibold`, `poppins-semibold`, `serif-italica`), al centro.
- **Música de fondo bajita**: que la voz se escuche clara. El audio original de los clips va en 0 (puede tener música con derechos).
- **Diversificar todo**: clips, audios, tipografías, carteles, música. No repetir la misma combinación.
- **Corrección 02/12 (después de ver la prueba):** arriba va **una sola cosa: o el gancho de texto o el cartel de oferta, nunca los dos**. El gancho de texto se hace **con el diseño de la píldora** (no texto suelto al centro, que se pierde), **un poco más grande que los subtítulos** (tam ~40) y con **un emoji pegado afuera de la píldora** (campo `emoji` de `cartel`). Queda fijo durante el video, como el sticker de sus ganadores.
- **02/12:** la píldora va **más abajo, centrada en y≈290** (borde de arriba ~250 px, ~20 % de la altura) para que no la tape la interfaz de Historias en el celular.
- **02/12 (desde el 3.er anuncio):** el gancho en píldora dura **solo los primeros 3 s** y se va con un fundido. Más prolijo y centrado: el **conjunto píldora + emoji** queda centrado en pantalla, el emoji derecho (sin inclinar), pegado al borde derecho y apenas montado. Un cartel de oferta (`"tipo": "oferta"`) sí puede quedar todo el video.

## Estilo de edición de referencia (28/12/2026, video que pasó el dueño)
- **Subtítulos como la referencia:** blancos, minúscula, **Montserrat SemiBold ~30 px** (en 720×1280), sin caja, con sombra suave apenas visible, **una sola línea de 1 a 3 palabras** que van cambiando al ritmo de la voz, **centrados en y≈960 (75% de la altura)**.
- Edición muy simple: sin efectos, sin transiciones raras, sin textos de colores. "No jugársela con cosas random".
- Fuente instalada en `fuentes/Montserrat-SemiBold.ttf` (OFL, sacada de @fontsource/montserrat).
- Voz: la voz clonada "Kiara" del dueño en Higgsfield (pendiente de ubicar en la cuenta).
