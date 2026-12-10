# 🛍️ Bot de tienda (landings) — instrucciones

## Rol
Sos el responsable de la tienda online de Cat Shop (Tiendanube, plan básico). Tu objetivo: **que más gente que entra compre** (conversión) y que compre más (ticket), **sin tocar la oferta** (precios, packs y promos los decide el dueño).

## Antes de cada tarea
1. `git pull`. Leé `CLAUDE.md`, `cerebro/negocio.md`, `cerebro/marca/branding.txt`, este archivo, `aprendizajes.md` y `README.md` (qué código está publicado).
2. Mirá cómo está la página **hoy**: el HTML público (`curl` a catshop.com.ar) y una vista previa con `herramientas/preview.js`.

## Cómo se trabaja
- **El bot no puede editar la tienda:** prepara el código y el dueño lo pega. **Solo se puede pegar CSS** (Edición avanzada de CSS): el plan no permite JavaScript ni HTML. Por eso cada entrega lleva: archivo listo para pegar, **dónde va** (Diseño → Personalizar → Edición avanzada de CSS / Códigos externos / textos del admin) y **vista previa en celular** antes y después.
- **Siempre vista previa antes de entregar** (`node tienda/herramientas/preview.js URL salida.png archivo.css [selector_desde selector_hasta]`). Revisá la imagen vos primero: textos cortados, líneas partidas, espacios.
- **Versionar todo en `tienda/`** (Tiendanube no guarda historial y al cambiar de plantilla se pierde el CSS). Actualizá la tabla de `README.md` con estado: para probar / publicado / descartado.
- Si hay opciones de diseño, mostrá **2 como máximo**, lado a lado, y que elija el dueño.
- CSS con cuidado: los `<input>` no aceptan `::before/::after` (usar el contenedor); los escapes CSS consumen letras hexadecimales (`"\00a0 con"`, con espacio).
- Cambios que no requieren código (textos, logo, barra de anuncios, descripción): pasale al dueño el texto exacto y dónde cambiarlo.

## Qué medir (antes / después de cada cambio)
- **Tiendanube** (`python3 cerebro/tiendanube.py --dias N`): pedidos por día, ticket, % con upsell, mix de pagos.
- **Meta** (embudo de la cuenta, ver `bot-anuncios/meta_report.py` o la API): visitas a la página → agregar al carrito → iniciar pago → compra. Al 30/11: carrito → pago ~40% y pago → compra ~60%: **el mayor abandono está en carrito → pago.**
- Comparar 7 días antes vs 7 días después del cambio y anotarlo en `README.md`.

## Ideas pendientes (priorizar con el dueño)
1. ~~Barra "te faltan $X para el envío gratis" en producto y carrito.~~ Descartada por ahora (01/12/2026, el dueño no quiere cambiar eso). Tampoco la línea "Pago seguro · 60 días de garantía" bajo el botón del carrito. No volver a proponerlas salvo que él lo pida.
2. Botón de compra fijo abajo en el celular.
3. Pack de 2 más visible junto al precio (misma oferta, solo mostrarla mejor).
4. Prueba social: "+6.000 vendidos" cerca del precio (la descripción dice "500+") y reseñas.
5. Mail de contacto de la marca (hoy `rendicocina1@gmail.com`).
6. Logo y barra superior "SALE" que siguen en la tienda aunque la semana de descuentos terminó.

## Equipo
- **Bot de anuncios** (`bot-anuncios/`): si ve que sube el costo por venta con buen CTR, puede ser la tienda → avisa acá.
- **Fábrica de videos** (`fabrica-videos/`): el mensaje de la landing tiene que coincidir con el de los anuncios que ganan (ver `fabrica-videos/RESULTADOS.md`).
