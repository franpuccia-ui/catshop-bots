# Diagnóstico Mercado Libre — 31/12/2026
Cuenta BETOCLA (Cat Shop). Fuente: API de ML, solo lectura. Sin datos de compradores.

## 1. Reputación
- **Color: naranja (`2_orange`)**, no amarillo. Escala de ML: rojo → naranja → amarillo → verde claro → verde. Estamos 3 escalones abajo del verde.
- ML exige "pago inmediato" en nuestras ventas por `low_seller_reputation`.

| Métrica (60 días, 321 ventas) | Nosotros | Tope para verde (aprox.*) | Estado |
|---|---|---|---|
| Reclamos | **2,05% (7)** | ~1,5% | ❌ sobra ~2 reclamos |
| Despachos con demora | **15,8% (52)** | ~10% | ❌ sobra ~20 demoras |
| Cancelaciones | 0% (0) | ~1% | ✅ |

\* Topes según guías de terceros (ML no publica la tabla oficial por API): verificar en el panel de Reputación.

**Qué la tira abajo:**
1. **Demoras (la principal).** 36 de las ~56 demoras son de pedidos del **2 al 15 de noviembre** con `drop_off` (despacho en correo/agencia). Desde que se pasó a `xd_drop_off` + Flex casi no hay demoras (≈1-2 por semana). → **Esas 36 salen de la ventana de 60 días entre el 1 y el 14 de enero**: si no sumamos demoras nuevas, la métrica baja sola a ~5%.
2. **Reclamos (7 que cuentan, todos entre 12/12 y 28/12):** salen de la ventana entre el 10 y el 26 de febrero. Hay que evitar reclamos nuevos sí o sí.

## 2. Reclamos últimos 60 días
46 casos desde el 01/11. Solo 7 afectan la reputación.

**Los 7 que cuentan:**
| Motivo | Cantidad | Publicación | Qué dijo el comprador (resumido) |
|---|---|---|---|
| No cumple con la publicación | 4 | Guante, X2 Guante, Combo (x2) | "No tiene la marca/etiqueta Catshop", "no es el de la foto", "imitación" |
| No funciona | 2 | Guante, X2 Guante | "No saca pelo" |
| Llegó roto/defectuoso | 1 | Guante | Costura más alta, no arrastra el pelo |

**Otros reclamos de pedidos de ML (no afectaron: los cubrió ML o se resolvieron bien):** arrepentido (4), no funciona (4), no cumple publicación (2), **faltó un guante en pack X2 / faltó el cepillo del combo (5)**, embalaje dañado (1), caja vacía (1), cancelaciones del comprador antes del envío (7: dirección, cantidad, compró por error, se arrepintió).

**Reclamos sobre pagos de Mercado Pago (12, no cuentan para la reputación de ML):** casi todos "no recibí mi producto" y "el vendedor no responde". Parecen compras de la **tienda (Tiendanube) pagadas con Mercado Pago**. Hay que pasárselos al bot de atención/envíos.

**Conclusión:** el problema número 1 es la **marca**: el título y las fotos dicen "Catshop", pero el guante llega sin etiqueta → ML lo toma como "distinto a lo publicado". El segundo es "no saca pelo" (expectativa vs. uso). El tercero son errores de armado en packs y combos.

## 3. Pedidos pendientes de despacho (al 31/12)
| Situación | Pedidos | Hora límite |
|---|---|---|
| Colecta/drop-off en lista de empaque, límite vencido | 6 (4 guante, 1 X2, 1 combo) | 29/12 y 30/12, 17:00 → **confirmar que se entregaron** |
| Entregados en agencia, marcados "con demora" | 2 (guantes) | 30/12, 17:00 |
| Flex, etiqueta sin imprimir | 5 (3 guante, 1 X2, 1 combo) | **02/01, 23:00** |
| Drop-off, etiqueta sin imprimir | 1 guante | 04/01, 17:00 |
| Flex | 1 guante + 1 contenedor | 04/01, 23:00 |
| Drop-off (en espera) | 1 X2 | 07/01 |

## 4. Preguntas sin responder: 10 (la más vieja del 16/11)
- 5 son de clientes de la **tienda** que reclaman pedidos que no les llegaron (#4670, #4709) o que no pudieron retirar. Son clientes de Tiendanube: hay que resolverlos fuera de ML.
- 4 preguntan si el guante es **"el mismo de la foto"** o "marca Catshop" (y uno escribió "No compren!!!"). Son visibles para todos los que entran a la publicación: **bajan la conversión**.
- 1 pregunta "¿por qué envían un producto que no es el de la publicación?".

## 5. Publicaciones activas (6)
| Publicación | Precio | Vendidos (total) | Unid. nov / dic | Visitas 30 días previos / últimos 30 | Envío gratis |
|---|---|---|---|---|---|
| X2 Guante Saca Pelos (MLA2234427531) | $42.990 | 163 | 97 / 44 | 1.175 / 1.333 | sí |
| Guante Saca Pelos (MLA2191943733) | $24.990 | 205 | 67 / 82 | 641 / 776 | no |
| Combo Cepillo Vapor + Guante (MLA2234494817) | $47.990 | 22 | 12 / 7 | 117 / 101 | sí |
| Contenedor Alimento 20 l (MLA2201707531) | $46.990 | 9 | 1 / 5 | 193 / 183 | sí |
| Guante Quita Pelos Reutilizable (MLA4049726658) | $32.990 | 25 | 4 / 1 | 3 / 65 | sí |
| Guante Saca Pelusa Grande (MLA4049751888, catálogo) | $32.990 | 3 | 0 / 3 | 12 / 51 | sí |

- Ventas por semana: 40-50 en octubre-noviembre → 17-21 en la primera quincena de diciembre → 49 → 34 → 19 (semana en curso). **Las visitas no bajaron; bajó la conversión** (reputación naranja + preguntas negativas a la vista).
- El X2 pasó de 97 a 44 unidades con más visitas: es el más golpeado.
- Título de MLA4049751888 con error ("Macotas").

## 6. Plan propuesto
### a) Volver a verde
1. **Cero demoras desde hoy:** despachar todo antes de las 17 h del día límite. Con eso la métrica baja sola a ~5% a mediados de enero.
2. **Cortar el reclamo "no es lo publicado":** o se le pone etiqueta/marca Catshop al guante (y al combo), o se saca "Catshop" del título y las fotos muestran exactamente el guante que llega. Decisión del dueño.
3. **"No saca pelo":** agregar instrucciones de uso a la descripción y una tarjetita en el paquete (mano húmeda, pasadas a favor del pelo). Proponer cambio o reemplazo antes de que el comprador abra un reclamo.
4. **Packs y combos:** checklist de armado (X2 = 2 guantes; combo = cepillo + guante) y foto del paquete antes de cerrar.
5. **Responder las 10 preguntas** (propongo los textos; vos aprobás) y responder rápido de ahora en más.
6. Ante un reclamo: ofrecer solución enseguida (cambio o reembolso), nunca dejarlo ir a mediación.

### b) Recordatorios automáticos (necesito tu OK)
- **Despachos:** lunes a sábado 9:00 y 13:30 → lista de pedidos para despachar con hora límite, marcando los que vencen hoy.
- **Preguntas y reclamos:** todos los días 9:00, 14:00 y 20:00 → preguntas sin responder con respuesta propuesta y reclamos abiertos.
- **Reputación:** lunes 9:00 → métricas de la semana y cuánto falta para verde.

### c) Publicaciones
1. Corregir títulos y fotos para que coincidan con lo que llega (punto a.2) y el error "Macotas".
2. Revisar los dos guantes duplicados de $32.990 (casi no venden): unificarlos o usarlos para otra variante.
3. Publicaciones nuevas con productos de la tienda: Cepillo a Vapor solo, Huellitas para lavarropas, Alfombra Atrapa Piedritas, Dona Antiestrés, Pelota Inteligente, Rascador. Títulos armados con las búsquedas reales de ML (tendencias y categoría sugerida) y descripciones persuasivas. Coordinar fotos con la fábrica de videos y productos nuevos con el bot de productos.
4. **Ojo:** publicar más con reputación naranja no rinde; la prioridad es volver a verde.
