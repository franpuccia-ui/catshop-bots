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
| Transferencia | 1,5% de comisión + **10% de descuento** al cliente = **11,5% de costo efectivo** (hasta el 30/11 era 15% → 16,5%) |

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
- Porcentaje de pedidos con upsell (conectar Tiendanube).
- Unidades promedio por pedido y mix de productos (ideal: conectar la API de Tiendanube).
- Mix de medios de pago y comisión de 6 cuotas.
- Costo de packaging y costo real del envío gratis.

## Datos reales de Tiendanube — últimos 30 días (al 30/11/2026)
Fuente: `python3 cerebro/tiendanube.py --dias 30` (costos en `cerebro/costos.json`).

- **1.186 pedidos pagos** (~40 por día). Meta se atribuye 1.145 en el mismo período: casi todas las ventas vienen de Meta.
- Ticket cobrado **$37.755** (incluye envío) · productos con descuento **$31.016** · **1,87 unidades por pedido**.
- **El valor de compra que informa Meta incluye el envío** (coincide con el ticket cobrado). El envío lo paga casi siempre el cliente: es plata que entra y sale.
- **Ganancia bruta por pedido: ~$21.959** (antes de publicidad y costos fijos; los productos fuera del embudo del guante todavía no tienen costo cargado).
- **ROAS de equilibrio real (sobre el valor de Meta): ~1,72.**
- Ganancia del mes: ganancia bruta $26,0 M − publicidad $20,4 M ≈ **$5,6 M antes de costos fijos** (~$4.800 por pedido).

| Retorno en Meta | Publicidad por pedido | Ganancia por pedido |
|---|---|---|
| 1,72 | $21.950 | $0 |
| 2,0 | $18.900 | ~$3.100 |
| 2,3 | $16.400 | ~$5.500 |
| 2,5 | $15.100 | ~$6.900 |
| 3,0 | $12.600 | ~$9.400 |

### Qué compran
- 99,7% lleva guante. **47% lleva 2 o más guantes.** Cepillo: 11,6%. Huellitas: 5,1%. Otros productos: 6,2%.
- Más comunes: 1 guante (502), 2 guantes (347), 3 guantes (69), cepillo + guante (58), cepillo + 2 guantes (37).
- **Pack 2 guantes: $49.980 − 40% = $29.988.** El segundo guante sale ~$5.000: el pack sube el ticket pero casi no suma ganancia (~$1.200 más que 1 guante).
- Descuentos del mes: **$16,5 M (31% del precio de lista)** → $14,7 M de promos de packs, $1,8 M por medio de pago (transferencia), $30 mil de cupones.
- Envío gratis: solo 7,8% de los pedidos (el pack de 2 con descuento queda debajo del mínimo). Costo para Cat Shop en el mes: ~$0,9 M.

### Medios de pago
3 cuotas 36,5% · transferencia 30,3% · billetera (Mercado Pago) 17,1% · 1 cuota 11,6% · 2 cuotas 2,7% · débito 1,5% · 6 cuotas 0,3%.

### Pedidos reales por día de la semana (promedio, 30 días)
Lun 38,4 · Mar 40,2 · **Mié 44,0** · Jue 35,5 · **Vie 33,5** · Sáb 35,2 · **Dom 41,0**. Con solo ~4 semanas es poca muestra: seguir midiendo.

- **30/11/2026:** el descuento por transferencia bajó de 15% a 10% (visto en los pedidos). Antes, ~29% de los pedidos pagaban por transferencia (promedio 17-29/11). Medir durante 2 semanas si baja esa proporción y cuánto mejora la ganancia por pedido.
