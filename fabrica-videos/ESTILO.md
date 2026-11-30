# Fábrica de videos — estilo Cat Shop

Definido con el dueño el 30/11/2026. Marca completa en `cerebro/marca/` (logos y `branding.txt`).

## Marca
- Colores: azul principal `#1F3A5F` · azul CTA `#4F7CAC` · celeste `#DCE6F2` · gris texto `#4A5568` · naranja SALE `#FD450D` (solo para remarcar lo negativo o las ofertas).
- Tipografía: **Poppins** (ExtraBold para textos en video). Los archivos están en `fabrica-videos/fuentes/` (licencia OFL). Instalar con `cp fabrica-videos/fuentes/*.ttf ~/.fonts/ && fc-cache -f`, o pasar `fontsdir` al filtro `ass` de ffmpeg.

## Textos en pantalla (plantilla: `plantilla-subtitulos.ass`, video 720×1280)
- **Gancho (0-3 s):** Poppins ExtraBold 84, blanco sobre caja azul `#1F3A5F`, arriba.
- **Texto normal:** Poppins ExtraBold 74, blanco con borde azul `#1F3A5F`, abajo-centro.
- **Remate negativo** ("no saca nada"): naranja `#FD450D` con borde blanco.
- **Remate positivo** ("lo deja como nuevo"): blanco sobre caja azul CTA `#4F7CAC`.
- Frases cortas: máximo 2 líneas y ~4 palabras por línea.

## Cierre
- Últimos ~3,5 s: `placa-final.png` (panel blanco con logo + botón "PEDILO HOY" + "Envío a todo el país"), con fade-in de 0,4 s.

## Lo que gustó
- 30/11/2026: entre A (gancho con el problema: "¿Tu sillón también está así?") y B (gancho con el momento satisfactorio: la bola de pelos saliendo del guante), **gustó más B**.

## Reglas de testeo (del dueño)
- **No subir dos variantes casi iguales del mismo video al mismo tiempo**: Meta las toma como el mismo anuncio. Del mismo material se elige UNA versión por tanda. La diversidad real viene de **material distinto** (otras tomas, otros ángulos: ropa, auto, cama, regalo).
