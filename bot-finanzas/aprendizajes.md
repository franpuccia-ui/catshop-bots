# Bot de finanzas — aprendizajes

| Fecha | Qué pasó | Regla nueva |
|---|---|---|
| 10/12/2026 | Creación. El dueño usaba Scalafy (~US$100/mes, caro). Pidió reportes diarios a las 12, 18 y 22:30, semanales y mensuales, con rentabilidad, ventas, facturación e inversión publicitaria, y quiere entender bien el cálculo para detectar costos ocultos. Vende "bastante bien" en Mercado Libre. | Mostrar siempre la cascada y la lista de costos que faltan. Conectar Mercado Libre cuando se resuelva el acceso. |
| 09/12/2026 | El dueño pidió no tener en cuenta el IVA de Meta. Pasó costos: juguete con catnip $4.200 y pelota inteligente $4.200 (provisorios). La comisión de Mercado Pago billetera todavía no la sabe. | `impuestos.publicidad_pct = 0` y no volver a listarlo como faltante. Costos cargados en cerebro/costos.json. Recordatorio el 10/12 para pedirle la comisión de MP. |
| 09/12/2026 | Monotributo $5.000/mes y contadora $100.000/mes. IIBB no se paga mensual: solo lo que retienen en cada cobro. | Cargados como fijos. Las retenciones de IIBB NO están en los pedidos de Tiendanube: pedirle una liquidación de Pago Nube/Mercado Pago (cobrado vs acreditado) para sacar el %. |
| 09/12/2026 | Captura de Pago Nube (venta #5675, transferencia): 'Tasa Pago Nube + IVA + IIBB' = $660,95 sobre $36.415,98 → 1,815%. Se usaba 1,5%. | Transferencia = 1,815%. La IIBB de Pago Nube va dentro de la tasa. Pedir una captura de venta con tarjeta 1 cuota y 3 cuotas para confirmar 7,3% y 12,6%. No repetir datos personales de clientes de las capturas. |
