# Cat Shop — datos del negocio

## General
- Marca: **Cat Shop** — productos para gatos. Producto principal: **guante sacapelo** (casi toda la publicidad es de guantes).
- Tienda: **Tiendanube**. Envíos: **Envío Nube** (Correo Argentino).
- Medios de pago: **Pago Nube** y transferencia.
- Cuenta publicitaria de Meta: **"Cuenta publicitaria de Royal Pets"** (nombre del negocio anterior, es la de Cat Shop) — `act_1387768889073714`, moneda ARS, zona horaria America/Argentina/Buenos_Aires.

## Costos y comisiones (actualizado 30/11/2026)
| Concepto | Valor |
|---|---|
| Costo del guante | $2.975 por unidad |
| Envío | lo paga el cliente (~$8.000 promedio) |
| Pago Nube, retiro al momento | 7,3% |
| Pago Nube, 3 cuotas sin interés | 12,6% |
| Transferencia | 1,5% de comisión + **15% de descuento** al cliente = **16,5% de costo efectivo** |

> Ojo: la transferencia es hoy el medio de pago **más caro** para el negocio (16,5%), más que 3 cuotas sin interés (12,6%).

## Margen y punto de equilibrio de publicidad (estimado 30/11/2026)
Ticket promedio según Meta (últimos 30 días): **~$37.700**. Falta confirmar: precio de venta del guante, unidades promedio por pedido, y si el valor que informa el píxel incluye el envío.

Supuestos: ~1,3 guantes por pedido (costo ~$3.900), comisión promedio ~9%.

| Escenario | Margen por pedido antes de publicidad | Retorno (ROAS) de equilibrio | Costo por venta máximo |
|---|---|---|---|
| A: el valor del píxel NO incluye envío | ~$29.700 | **~1,3** | ~$29.700 |
| B: el valor del píxel SÍ incluye envío | ~$22.400 | **~1,7** | ~$22.400 |

**Criterios que usa el bot de anuncios (conservadores, hasta confirmar los datos):**
- ROAS objetivo mínimo: **2,0** (costo por venta ≤ ~$18.900). Por debajo de 1,7 se considera que pierde plata.
- Escalar cuando el ROAS de 3-7 días sea **≥ 2,3** con volumen.
- No incluye costos fijos (packaging, reenvíos, herramientas, sueldos): el margen real es menor.

## Landing del guante (leída el 30/11/2026)
URL: https://catshop.com.ar/productos/guante-quitapelos-catshop-1d8g9/
- Precio **$24.990** (tachado $29.999). Por transferencia $21.241,50 (15% off).
- **3 y 6 cuotas sin interés** (la comisión de 6 cuotas falta confirmarla).
- **Envío gratis superando $44.970** → con 2 guantes ($49.980) el envío lo paga Cat Shop. El "el envío lo paga el cliente" vale solo para pedidos de 1 unidad.
- Garantía: 60 días de devolución del dinero. Despacho en 48 h hábiles, entrega 3-7 días hábiles.
- Packs, complementos y upsells: se cargan al agregar al carrito (no se ven en el HTML). **Pendiente: lista con precios y costos.**
- Otros productos: Alfombra Atrapa Piedritas $39.940 · Dona Antiestrés $53.990 · Pelota Inteligente $17.990 · Rascador Inteligente $19.940.

## Productos del embudo del guante (30/11/2026)
Margen = precio − costo − comisión Pago Nube al momento (7,3%). No incluye packaging ni envío.

| Producto | Precio | Costo | Margen |
|---|---|---|---|
| Guante Quitapelos | $24.990 | $2.975 | ~$20.200 |
| Cepillo a Vapor (upsell) | $14.990 | $2.700 | ~$11.200 |
| X2 Huellitas para lavarropas (upsell) | $7.990 | $2.399 | ~$5.000 |

| Pedido típico | Total | Margen | Envío gratis (≥ ~$45.000) |
|---|---|---|---|
| Guante solo | $24.990 | ~$20.200 | no |
| Guante + huellitas | $32.980 | ~$25.200 | no |
| Guante + cepillo | $39.980 | ~$31.400 | no (le faltan ~$5.000) |
| Guante + cepillo + huellitas | $47.970 | ~$36.400 − envío | sí |
| 2 guantes | $49.980 | ~$40.400 − envío | sí |

El ticket promedio (~$37.700) indica que muchos pedidos llevan al menos un upsell. Con un costo por venta de ~$17.300, el guante solo deja ~$2.900 y guante + cepillo ~$14.000: **la ganancia está en los upsells**.

## Pendiente de completar
- Costo promedio de Envío Nube en pedidos con envío gratis.
- Porcentaje de pedidos con upsell (conectar Tiendanube).
- Unidades promedio por pedido y mix de productos (ideal: conectar la API de Tiendanube).
- Mix de medios de pago y comisión de 6 cuotas.
- Costo de packaging y costo real del envío gratis.
