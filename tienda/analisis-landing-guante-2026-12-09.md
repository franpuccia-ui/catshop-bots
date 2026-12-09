# Landing del guante — análisis de conversión (09/12/2026)

Hecho por el bot de productos a pedido del dueño. Página: https://catshop.com.ar/productos/guante-quitapelos-catshop-1d8g9/ (vista en iPhone 13 con Playwright). **Nada se cambió en la tienda: son propuestas.**

## Qué dicen los números (Meta, toda la cuenta)
| Período | Costo por clic | Agregar al carrito / clic | Carrito → pago | Pago → compra | **Compras / clic** |
|---|---|---|---|---|---|
| Octubre | $206 | 7,3% | 40% | 51% | **1,5%** |
| Últimos 30 días | $401 | 9,8% | 41% | 56% | **2,2%** |
| Últimos 7 días | $509 | 13,7% | 41% | 52% | **2,9%** |

- **La página convierte mejor que en octubre** (de 1,5% a 2,9% de compras por clic). Lo que se duplicó es **el costo del clic** ($206 → $509): eso es publicidad (CPM y creativos), no la landing.
- **La mayor fuga sigue siendo carrito → pago: 59% abandona.** En general es el costo del envío que aparece recién ahí.

## Problemas que encontré en la página
1. **Primera pantalla:** barra, logo, buscador y menú ocupan ~35% de la pantalla. La foto 1 es el guante solo (no muestra el pelo saliendo). Precio y botón no se ven sin scrollear.
2. **Datos que no coinciden** (restan confianza): "30 días de garantía" en los recuadros vs "60 días" en preguntas frecuentes · "+6820 vendidos" arriba vs "6000+" y "más de 6.000" abajo.
3. **Cosas rotas o raras:** el logo del recuadro "CATSHOP · MercadoLíder Platinum" no carga (se ve el texto "Logo CatShop") y el botón "Siguiendo" no hace nada. La tabla "¿Por qué no alcanza…?" se corta a la derecha (la columna Aspiradora queda afuera).
4. **El pack de 2 (40% off) no aparece en la página:** el descuento se ve recién en el carrito. Es la mejor oferta y el 47% de los pedidos la lleva.
5. **Urgencia:** casi no hay. Solo "⚡ STOCK LIMITADO" al final, donde casi nadie llega. El logo es navideño, pero no hay ningún mensaje de Navidad.
6. **Reseñas:** 3 textos sin fotos, con perros (Golden, Labrador) en una tienda de gatos.
7. **Botón de compra:** está en el HTML, pero en mi vista previa no aparece (lo maneja una app que no carga desde acá). Confirmar en el celular que se ve arriba, cerca del precio.

## Propuestas, de mayor a menor impacto
1. **Urgencia real de Navidad** (sin inventar escasez): una línea bajo el precio y en la barra de arriba: "🎄 Comprá hasta el **DD/12** y llega antes de Navidad". La fecha la confirma el dueño con los plazos de Envío Nube (despacho 48 h + 3-7 días hábiles → alrededor del 14-15/12). Después del corte: "Regalo de Reyes".
2. **Despacho hoy:** "📦 Comprando antes de las 14 h, sale mañana" (solo si se cumple).
3. **Mostrar el pack junto al precio:** "🔥 Llevá 2 por $29.988 (40% OFF el segundo)". Es la misma oferta, solo se muestra mejor.
4. **Foto 1 = resultado:** un frame del video ganador (bola de pelo saliendo del sillón) en vez del guante solo.
5. **Arreglar las incoherencias:** garantía 60 días en todos lados, un solo número de vendidos (+6.800), sacar o arreglar el recuadro de MercadoLíder y la tabla cortada.
6. **Reseñas reales con foto** de clientes con gatos (pedírselas a los 6.000+ compradores con un cupón).
7. **Botón de compra fijo abajo** en el celular (ya estaba en ideas pendientes).

Medir: 7 días antes vs 7 días después, compras por clic (hoy 2,9%) y carrito → pago (hoy 41%).
