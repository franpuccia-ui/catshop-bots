"""Genera las barras superiores de temporada (solo CSS sobre la barra de anuncios).

Uso: python3 tienda/herramientas/barra_temporada.py
Escribe en tienda/barras-temporada/ un archivo *-PEGAR.css por barra.
Los archivos PEGAR salen sin comentarios y solo con caracteres ASCII
(emojis, tildes y la Ñ como escapes CSS de 6 dígitos), porque el editor de CSS
de Tiendanube corta el código si encuentra comentarios o caracteres raros.
"""
import datetime as dt
import os

SALIDA = os.path.join(os.path.dirname(__file__), '..', 'barras-temporada')
BENEFICIOS = ('10% OFF con transferencia', '3 y 6 cuotas sin inter\u00e9s')


def esc(texto):
    """Texto -> string CSS ASCII: no-ASCII y espacios como escapes de 6 dígitos."""
    out = []
    for c in texto:
        if c == ' ':
            out.append('\\0000a0')
        elif ord(c) < 128:
            out.append(c)
        else:
            out.append('\\%06x' % ord(c))
    return '"' + ''.join(out) + '"'


def css(titulo, acento, sub, t):
    """titulo + acento (en otro color) / sub / franja de beneficios. t = colores."""
    return f'''.js-adbar-primary {{
  display: flex !important;
  flex-wrap: wrap;
  justify-content: center;
  align-content: flex-start;
  height: 98px !important;
  padding: 0 !important;
  overflow: hidden;
  font-family: Poppins, sans-serif;
  text-transform: none !important;
  letter-spacing: 0 !important;
  background:
    linear-gradient({t['franja']}, {t['franja']}) bottom / 100% 34px no-repeat,
    radial-gradient(circle, {t['punto']} 1.6px, transparent 2px) 0 0 / 34px 34px,
    linear-gradient(180deg, {t['arriba1']} 0%, {t['arriba2']} 100%) top / 100% 64px no-repeat !important;
}}
.js-adbar-primary .js-adbar-content,
.js-adbar-primary .js-adbar-messages-container {{ display: contents !important; }}
.js-adbar-primary .js-adbar-message-container {{ display: none !important; }}
.js-adbar-primary::before,
.js-adbar-primary .js-adbar-content::before {{
  order: 1;
  margin-top: 11px;
  height: 24px;
  line-height: 24px;
  font-family: Poppins, sans-serif;
  font-weight: 700;
  font-size: 18px;
  letter-spacing: 0.8px;
  text-transform: uppercase;
  white-space: pre;
}}
.js-adbar-primary::before {{ content: {esc(titulo + ' ')}; color: {t['titulo']}; }}
.js-adbar-primary .js-adbar-content::before {{ content: {esc(acento)}; color: {t['acento']}; }}
.js-adbar-primary .js-adbar-messages-container::before {{
  content: {esc(sub)};
  order: 2;
  flex-basis: 100%;
  text-align: center;
  height: 29px;
  line-height: 20px;
  padding-top: 2px;
  font-family: Poppins, sans-serif;
  font-weight: 700;
  font-size: 11px;
  letter-spacing: 2px;
  text-transform: uppercase;
  color: {t['sub']};
}}
.js-adbar-primary .js-adbar-messages-container::after,
.js-adbar-primary .js-adbar-content::after,
.js-adbar-primary::after {{
  order: 3;
  height: 34px;
  line-height: 34px;
  font-family: Poppins, sans-serif;
  font-size: 13px;
  font-weight: 600;
  color: {t['franja_texto']};
  white-space: pre;
  text-transform: none;
  letter-spacing: 0;
}}
.js-adbar-primary .js-adbar-messages-container::after {{ content: {esc(BENEFICIOS[0])}; }}
.js-adbar-primary .js-adbar-content::after {{ content: {esc('  \u2726  ')}; color: {t['sep']}; }}
.js-adbar-primary::after {{ content: {esc(BENEFICIOS[1])}; }}
@media (max-width: 400px) {{
  .js-adbar-primary::before,
  .js-adbar-primary .js-adbar-content::before {{ font-size: 4.5vw; }}
  .js-adbar-primary .js-adbar-messages-container::after,
  .js-adbar-primary .js-adbar-content::after,
  .js-adbar-primary::after {{ font-size: 3.3vw; }}
}}
@media (min-width: 768px) {{
  .js-adbar-primary::before,
  .js-adbar-primary .js-adbar-content::before {{ font-size: 20px; }}
  .js-adbar-primary .js-adbar-messages-container::after,
  .js-adbar-primary .js-adbar-content::after,
  .js-adbar-primary::after {{ font-size: 14px; }}
}}
'''


# Año nuevo: azul de la marca con "confeti" dorado
ANIO_NUEVO = dict(arriba1='#2A4C78', arriba2='#1F3A5F', punto='rgba(227,195,129,.35)',
                  titulo='#FFFFFF', acento='#E3C381', sub='#E3C381',
                  franja='#4F7CAC', franja_texto='#FFFFFF', sep='#E3C381')
# Verano: celeste cielo arriba (texto blanco + arena), franja arena con el azul de la marca
VERANO = dict(arriba1='#4FA8DA', arriba2='#2F84BC', punto='rgba(255,255,255,.22)',
              titulo='#FFFFFF', acento='#FBE3A0', sub='#FBE3A0',
              franja='#F3DFA2', franja_texto='#1F3A5F', sep='#C9A227')


def guardar(nombre, texto):
    assert all(ord(c) < 128 for c in texto)
    assert '/*' not in texto
    with open(os.path.join(SALIDA, nombre), 'w') as f:
        f.write(texto)
    print(nombre)


if __name__ == '__main__':
    os.makedirs(SALIDA, exist_ok=True)
    guardar('anio-nuevo-02-al-11-01-PEGAR.css',
            css('\U0001f389 OFERTAS DE', 'A\u00d1O NUEVO', 'Hasta el 11/01', ANIO_NUEVO))
    dia = dt.date(2027, 1, 3)
    while dia <= dt.date(2027, 2, 28):
        lunes = dia - dt.timedelta(days=6)
        desde = max(lunes, dt.date(2027, 1, 2))  # el dueño adelantó el verano al 02/01
        nombre = f'verano-{desde:%d-%m}-al-{dia:%d-%m}-PEGAR.css'
        guardar(nombre, css('\u2600\ufe0f OFERTAS DE', 'VERANO',
                            f'Hasta el domingo {dia:%d/%m}', VERANO))
        dia += dt.timedelta(days=7)
