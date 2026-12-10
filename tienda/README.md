# Código de la tienda (Tiendanube)

Tiendanube no guarda historial de cambios y al cambiar de plantilla se pierde el CSS: acá queda la copia de todo lo que se pega en la tienda.

| Archivo | Dónde va | Estado | Fecha |
|---|---|---|---|
| `css-beneficios-tarjeta.css` (opción A) o `css-beneficios-lista.css` (opción B) — v3: beneficios en filas con emojis + botón "INICIAR COMPRA SEGURA 🔒". Pegar UNA sola. | Diseño → Personalizar → Edición avanzada de CSS (al final) | Para probar | 01/12/2026 |
| `css-boton-carrito.css` **v3.2** (v3 + 14px de aire con `gap` y anulando el margen propio de Pago Nube: en v3.1 el margin-bottom no alcanzó y en PC seguía pegado) — solo el botón del carrito "INICIAR COMPRA SEGURA 🔒". v1 falló en celular (Pago Nube abajo), v2 falló en PC logueado (Pago Nube "Comprar como …" arriba, el texto se encimaba). v3 pone "Iniciar compra" siempre primero y ancla el texto ahí. OJO: el bloque del botón dentro de A y B es el v1, actualizarlo antes de usarlos. | Diseño → Personalizar → Edición avanzada de CSS (al final, reemplazando la v2) | **Publicado** v3.2 (confirmado por el dueño en PC el 09/12; v2 publicada el 01/12). Medir carrito → pago: 7 días antes vs. después del 01/12 y del 09/12. | 09/12/2026 |
| `contador-oferta.html` v2 navideña (rojo, dorado y verde; título en Playfair Display; se adapta a celulares de 320 px) — barra superior "✨ OFERTA DE NAVIDAD · TERMINA HOY" con contador a la medianoche (se reinicia cada día) + "10% OFF con transferencia ✦ 3 y 6 cuotas sin interés". Oculta la barra naranja de la plantilla y se apaga sola después del 25/12 (`mostrarHasta`). | Configuración → Códigos externos (todas las páginas) | En pausa: el plan no permite agregar código (solo CSS) | 10/12/2026 |
| `css-barra-navidad.css` v1 — barra superior navideña SOLO CSS, sin reloj: "✦ OFERTA DE NAVIDAD / TERMINA HOY" (roja) + "10% OFF con transferencia ✦ 3 y 6 cuotas sin interés" (verde). Se monta sobre la barra de anuncios de la plantilla (tiene que estar activa). Al bajar se esconde igual que la barra actual. **Sacarla a mano después de Navidad** (el CSS no se apaga solo). | Diseño → Personalizar → Edición avanzada de CSS (al final) | Para probar | 10/12/2026 |

Vista previa (celular): `preview-opciones-AB.png` · botón del carrito antes/después: `preview-boton-carrito.png` · contador: `preview-contador.png` · barra navideña CSS: `preview-barra-navidad.png`.
Historial: v1 pastillas → v2 pastillas con emojis (no gustó: la del descuento quedaba en 2 líneas) → v3 filas.
Para previsualizar desde acá: Playwright con iPhone 13 sobre la página del producto, inyectando el CSS (ver historial de la sesión principal).
