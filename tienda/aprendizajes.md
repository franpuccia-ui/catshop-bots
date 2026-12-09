# Bot de tienda — aprendizajes

| Fecha | Qué pasó | Regla nueva |
|---|---|---|
| 01/12/2026 | Beneficios bajo el precio en "pastillas": el del descuento quedaba en 2 líneas, la caja muy larga. No le gustó. | Nada de textos que se partan en 2 líneas en celular. Preferir filas simples con emoji. Mismo criterio minimalista que en los videos. |
| 01/12/2026 | Pidió emojis en los beneficios y el botón del carrito "INICIAR COMPRA SEGURA 🔒". | Le gustan los emojis como íconos. El botón quedó con el azul de la marca (su referencia era roja; ofrecer rojo si lo pide). |
| 01/12/2026 | Botón "INICIAR COMPRA SEGURA 🔒" v1: en su celular el texto quedó invisible y el candado abajo. Pago Nube (nubesdk) agrega "o" + "Comprá con nube" dentro de `#ajax-cart-submit-div` y el texto se centraba sobre todo el bloque. Mi vista previa no lo mostraba porque los scripts de apps (apps-scripts.tiendanube.com) no cargan acá. | Nunca centrar algo sobre un contenedor entero: anclarlo al elemento (top:0 + alto fijo). En el carrito, probar también simulando el botón de Pago Nube. |
| 09/12/2026 | Botón v2 en PC (logueado): el texto se encimó con "Comprar como Franco" de Pago Nube, que en PC aparece ARRIBA del botón dentro del mismo contenedor (en celular, abajo). | Probar siempre celular **y PC**, con Pago Nube arriba y abajo. Para anclar algo a un botón dentro de un contenedor compartido, forzar su posición (flex + order) en vez de suponer el orden. |
