#!/usr/bin/env python3
"""Tiendanube — pedidos reales de Cat Shop (solo lectura).

No contiene ningún token: el proxy del entorno inyecta el header `Authentication: bearer ...`
en los pedidos a api.tiendanube.com. No guarda datos personales de clientes: solo montos,
productos, medio de pago y envío.

Uso:
    python3 cerebro/tiendanube.py --dias 30            # resumen en Markdown
    python3 cerebro/tiendanube.py --dias 30 --json     # resumen en JSON (para otros bots)
"""
import argparse
import collections
import json
import os
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

STORE = 6976546
BASE = f"https://api.tiendanube.com/v1/{STORE}"
UA = "CatShop Bots (catshop.com.ar)"
ART = timezone(timedelta(hours=-3))
HERE = os.path.dirname(os.path.abspath(__file__))
COSTOS = json.load(open(os.path.join(HERE, "costos.json"), encoding="utf-8"))

ORDER_FIELDS = ("id,number,created_at,status,payment_status,subtotal,discount,discount_coupon,discount_gateway,"
                "total,shipping_cost_owner,shipping_cost_customer,shipping_option,gateway,gateway_name,"
                "payment_details,products,cancelled_at,landing_url")


def get(path, **params):
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for intento in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            if e.code == 429:
                time.sleep(2 + intento * 2)
                continue
            raise
    raise RuntimeError("Tiendanube: demasiados reintentos")


def pedidos(desde, hasta=None):
    out, page = [], 1
    params = {"created_at_min": desde.isoformat(), "per_page": 200, "fields": ORDER_FIELDS}
    if hasta:
        params["created_at_max"] = hasta.isoformat()
    while True:
        lote = get("orders", page=page, **params)
        if not lote:
            break
        out.extend(lote)
        if len(lote) < 200:
            break
        page += 1
        time.sleep(0.6)  # límite de la API: 2 pedidos por segundo
    return out


def f(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


def costo_producto(nombre, fecha=None):
    """Costo unitario del producto. Si tiene "cambios" [{desde: AAAA-MM-DD o AAAA-MM-DDTHH:MM (hora argentina), costo}], usa el vigente en `fecha`."""
    n = nombre.lower()
    for clave, c in COSTOS["productos"].items():
        if clave in n:
            costo = c["costo"]
            for cambio in sorted(c.get("cambios", []), key=lambda x: x["desde"]):
                if fecha and fecha >= cambio["desde"]:
                    costo = cambio["costo"]
            return costo, clave
    return None, None


def comision(o):
    pd = o.get("payment_details") or {}
    metodo = pd.get("method") or "desconocido"
    cuotas = int(pd.get("installments") or 1)
    c = COSTOS["comisiones"]
    if metodo == "wire_transfer":
        pct = c["transferencia"]
    elif metodo in ("credit_card", "debit_card"):
        pct = c["cuotas"].get(str(cuotas), c["cuotas"]["3"]) if metodo == "credit_card" else c["cuotas"]["1"]
    else:
        pct = c["cuotas"]["1"]
    return pct, metodo, cuotas


def analizar(orders):
    validos = [o for o in orders if o.get("status") != "cancelled" and o.get("payment_status") in ("paid", "authorized")]
    r = {"pedidos_totales": len(orders), "pedidos_pagos": len(validos),
         "cancelados": sum(1 for o in orders if o.get("status") == "cancelled"),
         "pendientes_de_pago": sum(1 for o in orders if o.get("payment_status") == "pending")}
    por_dia = collections.defaultdict(lambda: {"pedidos": 0, "facturacion": 0.0, "ganancia_bruta": 0.0})
    mix_pago = collections.Counter()
    combos = collections.Counter()
    con = collections.Counter()
    sin_costo = collections.Counter()
    unidades = 0
    tot = collections.defaultdict(float)
    envio_gratis = 0
    for o in validos:
        local = datetime.fromisoformat(o["created_at"].replace("+0000", "+00:00")).astimezone(ART)
        dia = local.date().isoformat()
        momento = local.strftime("%Y-%m-%dT%H:%M")  # para cambios de costo con hora (ej. "2026-12-29T10:52")
        sub, desc, total = f(o["subtotal"]), f(o["discount"]), f(o["total"])
        env_cli, env_owner = f(o.get("shipping_cost_customer")), f(o.get("shipping_cost_owner"))
        pct, metodo, cuotas = comision(o)
        mix_pago[f"{metodo} {cuotas}c" if metodo == "credit_card" else metodo] += 1
        costo_merc = 0.0
        nombres = []
        n_guantes = 0
        for p in o.get("products", []):
            q = int(p.get("quantity") or 1)
            unidades += q
            c, clave = costo_producto(p.get("name", ""), momento)
            if c is None:
                sin_costo[p.get("name", "?")[:50]] += q
                c, clave = 0, "otro"
            costo_merc += c * q
            nombres += [clave] * q
            if clave == "guante":
                n_guantes += q
        for clave in set(nombres):
            con[clave] += 1
        if n_guantes >= 2:
            con["2+ guantes"] += 1
        combos[" + ".join(sorted(nombres))] += 1
        # Lo que paga el envío Cat Shop = costo del envío - lo que pagó el cliente
        envio_a_cargo = max(env_owner - env_cli, 0.0)
        if env_cli == 0 and env_owner > 0:
            envio_gratis += 1
        comision_monto = total * pct / 100
        ganancia = (sub - desc) - costo_merc - comision_monto - envio_a_cargo - COSTOS.get("packaging_por_pedido", 0)
        tot["productos_neto"] += sub - desc
        tot["descuentos"] += desc
        tot["total_cobrado"] += total
        tot["costo_mercaderia"] += costo_merc
        tot["comisiones"] += comision_monto
        tot["envio_a_cargo"] += envio_a_cargo
        tot["ganancia_bruta"] += ganancia
        d = por_dia[dia]
        d["pedidos"] += 1
        d["facturacion"] += total
        d["ganancia_bruta"] += ganancia
    n = len(validos) or 1
    r["totales"] = {k: round(v) for k, v in tot.items()}
    r["ticket_promedio_productos"] = round(tot["productos_neto"] / n)
    r["ticket_promedio_cobrado"] = round(tot["total_cobrado"] / n)
    r["ganancia_bruta_por_pedido"] = round(tot["ganancia_bruta"] / n)
    r["unidades_por_pedido"] = round(unidades / n, 2)
    r["pct_pedidos_con"] = {k: round(v / n * 100, 1) for k, v in con.most_common()}
    r["pct_envio_gratis"] = round(envio_gratis / n * 100, 1)
    r["mix_pago_pct"] = {k: round(v / n * 100, 1) for k, v in mix_pago.most_common()}
    r["combos_top"] = [(k, v) for k, v in combos.most_common(10)]
    r["productos_sin_costo"] = dict(sin_costo.most_common())
    r["por_dia"] = {k: {kk: round(vv) for kk, vv in v.items()} for k, v in sorted(por_dia.items())}
    return r


def money(x):
    return "$" + f"{x:,.0f}".replace(",", ".")


def render(r, dias):
    t = r["totales"]
    L = [f"# Tiendanube — últimos {dias} días", "",
         f"- Pedidos pagos: **{r['pedidos_pagos']}** (de {r['pedidos_totales']}; {r['cancelados']} cancelados, {r['pendientes_de_pago']} pendientes de pago)",
         f"- Ticket promedio (productos, con descuentos): **{money(r['ticket_promedio_productos'])}** · cobrado con envío: {money(r['ticket_promedio_cobrado'])}",
         f"- Unidades por pedido: **{r['unidades_por_pedido']}**",
         f"- **Ganancia bruta por pedido** (antes de publicidad y costos fijos): **{money(r['ganancia_bruta_por_pedido'])}**",
         f"- Pedidos con envío gratis: {r['pct_envio_gratis']}% · envío a cargo de Cat Shop en total: {money(t['envio_a_cargo'])}",
         "", "## Totales", ""]
    for k, v in t.items():
        L.append(f"- {k.replace('_', ' ')}: {money(v)}")
    L += ["", "## % de pedidos que incluyen", ""] + [f"- {k}: {v}%" for k, v in r["pct_pedidos_con"].items()]
    L += ["", "## Medios de pago", ""] + [f"- {k}: {v}%" for k, v in r["mix_pago_pct"].items()]
    L += ["", "## Combinaciones más comunes", ""] + [f"- {k}: {v}" for k, v in r["combos_top"]]
    if r["productos_sin_costo"]:
        L += ["", "## ⚠️ Productos sin costo cargado (se calcularon con costo 0)", ""] + \
             [f"- {k}: {v} u." for k, v in r["productos_sin_costo"].items()]
    L += ["", "## Por día", "", "| Día | Pedidos | Facturación | Ganancia bruta |", "|---|---|---|---|"]
    for k, v in r["por_dia"].items():
        L.append(f"| {k} | {v['pedidos']} | {money(v['facturacion'])} | {money(v['ganancia_bruta'])} |")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dias", type=int, default=30)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    hoy = datetime.now(ART).replace(hour=0, minute=0, second=0, microsecond=0)
    r = analizar(pedidos(hoy - timedelta(days=a.dias)))
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else render(r, a.dias))


if __name__ == "__main__":
    main()
