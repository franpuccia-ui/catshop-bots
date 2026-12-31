#!/usr/bin/env python3
"""Bot de finanzas — reporte de rentabilidad de Cat Shop (solo lectura).

Junta ventas reales de Tiendanube + gasto de Meta Ads + costos de cerebro/costos.json
y arma la cascada de rentabilidad, marcando qué costos todavía NO se conocen.

Uso:
    python3 bot-finanzas/reporte.py dia      # hoy hasta ahora, ayer y promedio de los 7 días anteriores
    python3 bot-finanzas/reporte.py semana   # semanas de lunes a domingo: en curso vs mismo tramo anterior + última cerrada vs la previa
    python3 bot-finanzas/reporte.py mes      # mes en curso vs. mismo tramo del mes anterior (el día 1: mes cerrado)
    agregar --json para la salida en JSON.

No contiene claves: el proxy del entorno inyecta las credenciales de Tiendanube y Meta.
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "cerebro"))
import tiendanube as tn  # noqa: E402

ART = tn.ART
COSTOS = tn.COSTOS
META_CFG = json.load(open(os.path.join(RAIZ, "bot-anuncios", "config.json"), encoding="utf-8"))
META = f"https://graph.facebook.com/{META_CFG['api_version']}/{META_CFG['ad_account_id']}/insights"


def gasto_meta(desde, hasta):
    """Gasto en Meta entre dos fechas (inclusive), y compras/facturación que Meta se atribuye."""
    q = {"time_range": json.dumps({"since": desde.isoformat(), "until": hasta.isoformat()}),
         "fields": "spend,actions,action_values"}
    with urllib.request.urlopen(f"{META}?{urllib.parse.urlencode(q)}", timeout=60) as r:
        d = json.load(r).get("data", [])
    if not d:
        return {"gasto": 0.0, "compras_meta": 0, "facturacion_meta": 0.0}
    row = d[0]
    acts = {a["action_type"]: float(a["value"]) for a in row.get("actions", [])}
    vals = {a["action_type"]: float(a["value"]) for a in row.get("action_values", [])}
    return {"gasto": float(row.get("spend", 0)), "compras_meta": int(acts.get("purchase", 0)),
            "facturacion_meta": vals.get("purchase", 0.0)}


TIKTOK_ARCHIVO = os.path.join(RAIZ, "cerebro", "tiktok_gasto.json")
TIKTOK_INICIO = datetime(2026, 12, 12).date()  # primera campaña de TikTok Ads (antes no hubo gasto)


def gasto_tiktok(desde, hasta):
    """Gasto en TikTok Ads entre dos fechas (inclusive), leído de cerebro/tiktok_gasto.json.

    El archivo lo carga el bot (desde el conector TikTok for Business) antes de cada reporte:
    {"dias": {"AAAA-MM-DD": {"gasto": 12345.6, "compras": 3, "valor": 98765}}, "actualizado": "..."}
    Devuelve (gasto, compras, días sin dato).
    """
    try:
        dias = json.load(open(TIKTOK_ARCHIVO, encoding="utf-8")).get("dias", {})
    except (OSError, ValueError):
        dias = {}
    gasto, compras, sin_dato = 0.0, 0, []
    d = max(desde, TIKTOK_INICIO)
    while d <= hasta:
        x = dias.get(d.isoformat())
        if x is None:
            sin_dato.append(d.strftime("%d/%m"))
        else:
            gasto += float(x.get("gasto", 0))
            compras += int(x.get("compras", 0))
        d += timedelta(days=1)
    return gasto, compras, sin_dato


def periodo(nombre, ini, fin, dias_equiv):
    """ini/fin: datetimes ART (fin exclusivo). dias_equiv: días que representa (para prorratear fijos)."""
    orders = tn.pedidos(ini, fin)
    a = tn.analizar(orders)
    t = a["totales"]
    m = gasto_meta(ini.date(), (fin - timedelta(seconds=1)).date())
    imp = COSTOS.get("impuestos", {})
    faltan = []

    n = a["pedidos_pagos"]
    cobrado = t.get("total_cobrado", 0)
    ventas_netas = t.get("productos_neto", 0)
    envio_cliente = cobrado - ventas_netas
    packaging = COSTOS.get("packaging_por_pedido")
    if not packaging and not COSTOS.get("packaging_no_contar"):
        faltan.append("packaging por pedido")
    gan_bruta = t.get("ganancia_bruta", 0)  # ya descuenta mercadería, comisiones, envío a cargo y packaging (si está cargado)

    tt, compras_tt, tt_sin = gasto_tiktok(ini.date(), (fin - timedelta(seconds=1)).date())
    hay_tiktok = (fin - timedelta(seconds=1)).date() >= TIKTOK_INICIO
    if tt_sin:
        faltan.append("gasto de TikTok Ads sin cargar para: " + ", ".join(tt_sin))
    # 31/12/2026: el dueño confirma que la publicidad (Meta y TikTok) no paga IVA ni percepciones:
    # la paga con DolarApp (cuentas en pesos, ~$1.749 por dólar). No se lista como faltante.
    pub = m["gasto"] + tt
    pct_imp_pub = imp.get("publicidad_pct")
    imp_pub = m["gasto"] * pct_imp_pub / 100 if pct_imp_pub is not None else 0
    if pct_imp_pub is None:
        faltan.append("impuestos sobre la factura de Meta (IVA/percepciones)")
    contribucion = gan_bruta - pub - imp_pub

    pct_imp_ventas = imp.get("ventas_pct")
    imp_ventas = ventas_netas * pct_imp_ventas / 100 if pct_imp_ventas is not None else 0
    if pct_imp_ventas is None:
        faltan.append("impuesto al cheque del banco (débitos y créditos)")
    fijos_mes = COSTOS.get("fijos_mensuales") or {}
    fijos_conocidos = {k: v for k, v in fijos_mes.items() if isinstance(v, (int, float))}
    fijos_sin_monto = [k for k, v in fijos_mes.items() if not isinstance(v, (int, float))]
    if fijos_sin_monto:
        faltan.append("costos fijos sin monto: " + ", ".join(fijos_sin_monto))
    fijos = sum(fijos_conocidos.values()) / 30 * dias_equiv
    otros_mes = COSTOS.get("otros_variables_mensuales") or {}
    otros_sin = [k for k, v in otros_mes.items() if not isinstance(v, (int, float))]
    if otros_sin:
        faltan.append("costos variables sin monto: " + ", ".join(otros_sin))
    otros = sum(v for v in otros_mes.values() if isinstance(v, (int, float))) / 30 * dias_equiv
    neta = contribucion - imp_ventas - fijos - otros

    if a["productos_sin_costo"]:
        faltan.append("costo de producto: " + ", ".join(f"{k} ({v} u.)" for k, v in a["productos_sin_costo"].items()))
    if a["mix_pago_pct"].get("wallet"):
        faltan.append("comisión exacta de Mercado Pago billetera (se usa la de 1 pago)")
    faltan.append("Mercado Libre (sin conectar)")

    return {
        "nombre": nombre, "desde": ini.strftime("%d/%m %H:%M"), "hasta": fin.strftime("%d/%m %H:%M"),
        "pedidos": n, "unidades_por_pedido": a["unidades_por_pedido"],
        "facturacion_cobrada": cobrado, "envio_cobrado_al_cliente": envio_cliente, "ventas_netas_productos": ventas_netas,
        "descuentos": t.get("descuentos", 0), "costo_mercaderia": t.get("costo_mercaderia", 0),
        "comisiones": t.get("comisiones", 0), "envio_a_cargo": t.get("envio_a_cargo", 0),
        "packaging": (packaging or 0) * n, "ganancia_bruta": gan_bruta,
        "publicidad_meta": m["gasto"], "publicidad_tiktok": tt, "publicidad_total": pub, "hay_tiktok": hay_tiktok,
        "compras_tiktok": compras_tt, "impuestos_publicidad": imp_pub, "contribucion": contribucion,
        "impuestos_ventas": imp_ventas, "fijos_prorrateados": fijos, "otros_variables": otros, "ganancia_neta": neta,
        "margen_neto_pct": neta / ventas_netas * 100 if ventas_netas else 0,
        "roas_real": cobrado / pub if pub else 0, "costo_publicidad_por_pedido": pub / n if n else 0,
        "compras_meta": m["compras_meta"], "roas_meta": m["facturacion_meta"] / m["gasto"] if m["gasto"] else 0,
        "mix_pago_pct": a["mix_pago_pct"], "pct_pedidos_con": a["pct_pedidos_con"],
        "faltan": faltan,
    }


def money(x):
    s = f"{abs(x):,.0f}".replace(",", ".")
    return ("−$" if x < 0 else "$") + s


def cascada(p):
    filas = [
        ("Facturación cobrada", p["facturacion_cobrada"]),
        ("− Envío que pagó el cliente (va al correo)", -p["envio_cobrado_al_cliente"]),
        ("= Ventas netas de productos", p["ventas_netas_productos"]),
        ("− Mercadería", -p["costo_mercaderia"]),
        ("− Comisiones de cobro", -p["comisiones"]),
        ("− Envío gratis a cargo", -p["envio_a_cargo"]),
        ("− Packaging", -p["packaging"]),
        ("= Ganancia bruta", p["ganancia_bruta"]),
        ("− Publicidad Meta", -p["publicidad_meta"]),
    ] + ([("− Publicidad TikTok", -p["publicidad_tiktok"])] if p.get("hay_tiktok") else []) + [
        ("− Impuestos sobre la publicidad", -p["impuestos_publicidad"]),
        ("= Contribución", p["contribucion"]),
        ("− Otros impuestos (cheque, etc.)", -p["impuestos_ventas"]),
        ("− Costos fijos prorrateados (monotributo, contadora, etc.)", -p["fijos_prorrateados"]),
        ("− Otros costos variables", -p["otros_variables"]),
        ("= GANANCIA NETA ESTIMADA", p["ganancia_neta"]),
    ]
    return "\n".join(f"| {k} | {money(v)} |" for k, v in filas)


def comparar(a, b, clave):
    if not b.get(clave):
        return ""
    d = (a[clave] - b[clave]) / abs(b[clave]) * 100
    return f" ({'+' if d >= 0 else ''}{d:.0f}%)"


def render(tipo, P):
    p0 = P[0]
    L = [f"# Reporte {tipo} — {datetime.now(ART).strftime('%d/%m/%Y %H:%M')}", ""]
    L += ["| | " + " | ".join(p["nombre"] for p in P) + " |", "|---" * (len(P) + 1) + "|"]
    for k, lab, fmt in [("pedidos", "Pedidos", lambda x: f"{x:.0f}" if float(x).is_integer() else f"{x:.1f}"), ("facturacion_cobrada", "Facturación", money),
                        ("publicidad_meta", "Publicidad Meta", money)] + (
                        [("publicidad_tiktok", "Publicidad TikTok", money), ("publicidad_total", "Publicidad total", money)]
                        if any(p.get("hay_tiktok") for p in P) else []) + [("roas_real", "Retorno real", lambda x: f"{x:.2f}"),
                        ("costo_publicidad_por_pedido", "Publicidad por pedido", money),
                        ("ganancia_bruta", "Ganancia bruta", money), ("ganancia_neta", "Ganancia neta est.", money),
                        ("margen_neto_pct", "Margen neto", lambda x: f"{x:.1f}%")]:
        L.append(f"| {lab} | " + " | ".join(fmt(p[k]) for p in P) + " |")
    L += ["", f"## Cascada de rentabilidad — {p0['nombre']} ({p0['desde']} → {p0['hasta']})", "", "| Concepto | Monto |", "|---|---|",
          cascada(p0), "",
          f"Meta se atribuye {p0['compras_meta']} compras (retorno según Meta {p0['roas_meta']:.2f})"
          + (f", TikTok {p0['compras_tiktok']} (se superponen)" if p0.get("hay_tiktok") else "")
          + f" vs. {p0['pedidos']} pedidos reales en Tiendanube. Retorno real = facturación ÷ publicidad total.",
          "", "## ⚠️ Costos que todavía NO están en la cuenta", ""] + [f"- {x}" for x in p0["faltan"]]
    return "\n".join(L)


def main():
    tipo = sys.argv[1] if len(sys.argv) > 1 else "dia"
    ahora = datetime.now(ART)
    hoy = ahora.replace(hour=0, minute=0, second=0, microsecond=0)
    if tipo == "dia":
        P = [periodo("Hoy (hasta ahora)", hoy, ahora, ahora.hour / 24 + ahora.minute / 1440),
             periodo("Ayer", hoy - timedelta(days=1), hoy, 1)]
        p7 = periodo("Prom. 7 días previos", hoy - timedelta(days=8), hoy - timedelta(days=1), 7)
        for k in ["pedidos", "facturacion_cobrada", "publicidad_meta", "publicidad_tiktok", "publicidad_total", "costo_publicidad_por_pedido", "ganancia_bruta", "ganancia_neta"]:
            if k != "costo_publicidad_por_pedido":
                p7[k] = p7[k] / 7
        P.append(p7)
    elif tipo == "semana":
        # Semanas de lunes a domingo (pedido del dueño 09/12/2026)
        lunes = hoy - timedelta(days=hoy.weekday())
        lun_ant = lunes - timedelta(days=7)
        P = []
        if ahora > lunes + timedelta(hours=12):  # ya hay datos de la semana en curso
            tramo = ahora - lunes
            P.append(periodo(f"Semana en curso (lun {lunes.strftime('%d/%m')} → ahora)", lunes, ahora, tramo.total_seconds() / 86400))
            P.append(periodo("Mismo tramo semana pasada", lun_ant, lun_ant + tramo, tramo.total_seconds() / 86400))
        P.append(periodo(f"Semana {lun_ant.strftime('%d/%m')}-{(lunes - timedelta(days=1)).strftime('%d/%m')}", lun_ant, lunes, 7))
        P.append(periodo(f"Semana {(lun_ant - timedelta(days=7)).strftime('%d/%m')}-{(lun_ant - timedelta(days=1)).strftime('%d/%m')}", lun_ant - timedelta(days=7), lun_ant, 7))
    elif tipo == "mes":
        if ahora.day == 1:  # mes cerrado
            fin = hoy
            ini = (fin - timedelta(days=1)).replace(day=1)
            ini_ant = (ini - timedelta(days=1)).replace(day=1)
            P = [periodo(f"Mes {ini.strftime('%m/%Y')}", ini, fin, (fin - ini).days),
                 periodo(f"Mes {ini_ant.strftime('%m/%Y')}", ini_ant, ini, (ini - ini_ant).days)]
        else:
            ini = hoy.replace(day=1)
            ini_ant = (ini - timedelta(days=1)).replace(day=1)
            fin_ant = ini_ant + (ahora - ini)
            P = [periodo("Mes en curso", ini, ahora, (ahora - ini).total_seconds() / 86400),
                 periodo("Mismo tramo mes anterior", ini_ant, fin_ant, (fin_ant - ini_ant).total_seconds() / 86400)]
    else:
        sys.exit(__doc__)
    if "--json" in sys.argv:
        print(json.dumps(P, ensure_ascii=False, indent=1, default=str))
    else:
        print(render(tipo, P))


if __name__ == "__main__":
    main()
