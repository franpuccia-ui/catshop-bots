# Cat Shop — equipo de bots

Este repositorio es la "empresa" de bots de Cat Shop (tienda online de productos para gatos en Tiendanube).
Cada carpeta es un bot con sus instrucciones, su memoria y sus scripts. Todo se escribe en español rioplatense (voseo).

## Estructura
- `cerebro/` — información del negocio que comparten todos los bots (productos, costos, comisiones, políticas). Leer `cerebro/negocio.md` antes de cualquier tarea.
- **Objetivo común: `cerebro/objetivo-2027.md`** ($1.000.000 de ganancia neta por día a fin de 2027). Cada bot sabe qué número le toca mover.
- `bot-anuncios/` — analista de Meta Ads (etapa 1: solo lectura + reporte diario).
- `fabrica-videos/` — edición de anuncios (ver su INSTRUCCIONES.md).
- `tienda/` — bot de tienda/landings: código para Tiendanube, vistas previas y medición.
- `bot-productos/` — búsqueda y validación de productos nuevos del nicho mascotas.
- `bot-finanzas/` — reportes de rentabilidad (diarios, semanales, mensuales).
- `bot-mercadolibre/` — cuenta de Mercado Libre: reputación, quejas, despachos, preguntas y publicaciones.
- `bot-atencion/` — atención al cliente: IG y FB (mensajes y comentarios), después WhatsApp.
- `ceo/` — tablero y diario del CEO (sesión principal): prioridades y tareas del día.
- `bot-envios/` — pendiente (ver `ROADMAP.md`).

## Reglas para todos los bots
1. **Leé primero las instrucciones del bot** (`<bot>/INSTRUCCIONES.md`) y su memoria (`<bot>/aprendizajes.md`).
2. **Todo queda escrito.** Cada corrección del dueño se agrega a `aprendizajes.md` del bot (fecha + qué estuvo mal + regla nueva) y se commitea.
3. **Primero mostrar, después hacer.** Ningún bot ejecuta cambios externos (pausar anuncios, cambiar presupuestos, responder clientes, publicar) sin aprobación explícita del dueño, salvo que sus instrucciones digan que ya tiene autonomía para esa acción.
4. **Nunca guardar secretos en el repo** (tokens, contraseñas, claves). Las credenciales viven en el entorno de Claude Code y el proxy las inyecta (por ejemplo, el token de Meta para `graph.facebook.com`).
5. Nada irreversible (borrar campañas, borrar datos) sin confirmación.
6. Commits en `main`, mensajes cortos en español.
