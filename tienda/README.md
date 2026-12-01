# Código de la tienda (Tiendanube)

Tiendanube no guarda historial de cambios y al cambiar de plantilla se pierde el CSS: acá queda la copia de todo lo que se pega en la tienda.

| Archivo | Dónde va | Estado | Fecha |
|---|---|---|---|
| `css-beneficios-tarjeta.css` (opción A) o `css-beneficios-lista.css` (opción B) — v3: beneficios en filas con emojis + botón "INICIAR COMPRA SEGURA 🔒". Pegar UNA sola. | Diseño → Personalizar → Edición avanzada de CSS (al final) | Para probar | 01/12/2026 |
| `css-boton-carrito.css` **v2** — solo el botón del carrito "INICIAR COMPRA SEGURA 🔒". v1 publicada y falló en celular (Pago Nube mete "o" + "Comprá con nube" en el mismo contenedor y el texto se iba abajo); v2 lo fija arriba con la altura del botón. OJO: el bloque del botón dentro de A y B es el v1, hay que actualizarlo antes de usarlos. | Diseño → Personalizar → Edición avanzada de CSS (al final) | **Publicado** (v2, confirmado por el dueño en celular) | 01/12/2026 |

Vista previa (celular): `preview-opciones-AB.png` · botón del carrito antes/después: `preview-boton-carrito.png`.
Historial: v1 pastillas → v2 pastillas con emojis (no gustó: la del descuento quedaba en 2 líneas) → v3 filas.
Para previsualizar desde acá: Playwright con iPhone 13 sobre la página del producto, inyectando el CSS (ver historial de la sesión principal).
