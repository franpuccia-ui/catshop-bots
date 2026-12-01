# Código de la tienda (Tiendanube)

Tiendanube no guarda historial de cambios y al cambiar de plantilla se pierde el CSS: acá queda la copia de todo lo que se pega en la tienda.

| Archivo | Dónde va | Estado | Fecha |
|---|---|---|---|
| `css-beneficios-tarjeta.css` (opción A) o `css-beneficios-lista.css` (opción B) — v3: beneficios en filas con emojis + botón "INICIAR COMPRA SEGURA 🔒". Pegar UNA sola. | Diseño → Personalizar → Edición avanzada de CSS (al final) | Para probar | 01/12/2026 |
| `css-boton-carrito.css` — solo el botón del carrito "INICIAR COMPRA SEGURA 🔒" (ya viene incluido en A y B: si después pegás A o B, borrá este). | Diseño → Personalizar → Edición avanzada de CSS (al final) | Para probar | 01/12/2026 |

Vista previa (celular): `preview-opciones-AB.png` · botón del carrito antes/después: `preview-boton-carrito.png`.
Historial: v1 pastillas → v2 pastillas con emojis (no gustó: la del descuento quedaba en 2 líneas) → v3 filas.
Para previsualizar desde acá: Playwright con iPhone 13 sobre la página del producto, inyectando el CSS (ver historial de la sesión principal).
