#!/usr/bin/env python3
"""Datos del dashboard "Cat Shop en vivo" (solo lectura).

Genera dos archivos JSON {rows, meta} para el dashboard:
  dias.json  → un renglón por día (últimos 95 días, hoy incluido hasta ahora):
               pedidos, facturación, ventas netas, ganancia bruta, Meta, TikTok, fijos, ganancia neta.
  horas.json → pedidos y facturación acumulados hora por hora, hoy vs. ayer.

Fuentes: pedidos pagos de Tiendanube (cerebro/tiendanube.py), ventas pagas de Mercado Libre (bot-finanzas/ml.py,
si hay credenciales en .privado/; si ML renueva el acceso imprime "ML: RENOVADO" y hay que subir el token a la base privada), gasto de Meta (Graph API, por día),
gasto de TikTok (cerebro/tiktok_gasto.json, que se actualiza con bot-finanzas/cargar_tiktok.py),
costos fijos de cerebro/costos.json prorrateados por día (/30).

Uso: python3 bot-finanzas/dashboard_datos.py CARPETA_SALIDA
"""
import collections
import json
import os
import sys
import urllib.parse
import urllib.request

def canal(o):
    """Canal del pedido según el link por el que entró el cliente (landing_url de Tiendanube)."""
    u = o.get("landing_url") or ""
    q = urllib.parse.parse_qs(urllib.parse.urlparse(u).query)
    src = (q.get("utm_source", [""])[0] or "").lower()
    med = (q.get("utm_medium", [""])[0] or "").lower()
    if "ttclid" in q or src in ("tiktok", "tt"):
        return "tiktok"
    if med in ("social", "referral") and "fbclid" not in q:
        return "otros"
    if "fbclid" in q or src in ("fb", "ig", "facebook", "instagram", "meta"):
        return "meta"
    return "otros"
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "cerebro"))
import tiendanube as tn  # noqa: E402
sys.path.insert(0, os.path.join(RAIZ, "bot-finanzas"))
import ml  # noqa: E402  (Mercado Libre, solo lectura; credenciales en .privado/)

ART = tn.ART
DIAS = 95  # alcanza para comparar "mes pasado" con el mes anterior
cfg = json.load(open(os.path.join(RAIZ, "bot-anuncios", "config.json"), encoding="utf-8"))


def meta_por_dia(desde, hasta):
    q = {"time_range": json.dumps({"since": desde.isoformat(), "until": hasta.isoformat()}),
         "time_increment": 1, "fields": "spend", "limit": 100}
    url = f"https://graph.facebook.com/{cfg['api_version']}/{cfg['ad_account_id']}/insights?{urllib.parse.urlencode(q)}"
    with urllib.request.urlopen(url, timeout=60) as r:
        return {x["date_start"]: float(x["spend"]) for x in json.load(r).get("data", [])}


def tiktok_por_dia():
    try:
        dias = json.load(open(os.path.join(RAIZ, "cerebro", "tiktok_gasto.json"), encoding="utf-8")).get("dias", {})
    except (OSError, ValueError):
        dias = {}
    return {k: float(v.get("gasto", 0)) for k, v in dias.items()}


def main(salida):
    ahora = datetime.now(ART)
    hoy = ahora.replace(hour=0, minute=0, second=0, microsecond=0)
    ini = hoy - timedelta(days=DIAS - 1)
    orders = tn.pedidos(ini, ahora)
    pagos = [o for o in orders if o.get("status") != "cancelled" and o.get("payment_status") in ("paid", "authorized")]
    por_dia = collections.defaultdict(list)
    for o in pagos:
        t = datetime.fromisoformat(o["created_at"].replace("+0000", "+00:00")).astimezone(ART)
        por_dia[t.date().isoformat()].append(o)
    meta = meta_por_dia(ini.date(), hoy.date())
    tt = tiktok_por_dia()
    ml_dias, ml_estado = {}, "sin conectar"
    if ml.disponible():
        try:
            ml_dias, renovado, _ = ml.por_dia(ini)
            ml_estado = "RENOVADO" if renovado else "ok"
        except Exception as e:  # si ML falla, el resto del dashboard sigue
            ml_estado = "error: " + str(e)[:120]
    fijos_dia = sum(v for v in (tn.COSTOS.get("fijos_mensuales") or {}).values() if isinstance(v, (int, float))) / 30

    filas = []
    for i in range(DIAS):
        d = (ini + timedelta(days=i)).date()
        k = d.isoformat()
        a = tn.analizar(por_dia.get(k, []))
        t = a["totales"]
        parte = (ahora - hoy).total_seconds() / 86400 if d == hoy.date() else 1
        m, k_tt = round(meta.get(k, 0)), round(tt.get(k, 0))
        mld = ml_dias.get(k, {})
        bruta = t.get("ganancia_bruta", 0) + mld.get("ml_ganancia_bruta", 0)
        fijos = round(fijos_dia * parte)
        neta = bruta - m - k_tt - fijos
        netas = t.get("productos_neto", 0) + mld.get("ml_facturacion", 0)
        porc = collections.defaultdict(lambda: [0, 0.0])
        for o in por_dia.get(k, []):
            c = canal(o)
            porc[c][0] += 1
            porc[c][1] += tn.f(o["total"])
        extra = {f"{c}_{n}": (round(porc[c][i]) if i else porc[c][i]) for c in ("meta", "tiktok", "otros") for i, n in ((0, "pedidos"), (1, "facturacion"))}
        for x in ("ml_pedidos", "ml_facturacion", "ml_comision", "ml_envio", "ml_mercaderia", "ml_ganancia_bruta"):
            extra[x] = mld.get(x, 0)
        extra["tienda_pedidos"] = a["pedidos_pagos"]
        extra["tienda_facturacion"] = t.get("total_cobrado", 0)
        filas.append({**extra, "fecha": k, "pedidos": a["pedidos_pagos"] + mld.get("ml_pedidos", 0),
                      "facturacion": t.get("total_cobrado", 0) + mld.get("ml_facturacion", 0),
                      "ventas_netas": netas, "ganancia_bruta": bruta, "meta": m, "tiktok": k_tt,
                      "publicidad": m + k_tt, "fijos": fijos, "ganancia_neta": round(neta),
                      "margen_pct": round(neta / netas * 100, 1) if netas else 0,
                      "es_hoy": d == hoy.date()})

    horas = []
    for nombre, dia in (("hoy", hoy), ("ayer", hoy - timedelta(days=1))):
        acum_p, acum_f = [0] * 24, [0.0] * 24
        for o in por_dia.get(dia.date().isoformat(), []):
            h = datetime.fromisoformat(o["created_at"].replace("+0000", "+00:00")).astimezone(ART).hour
            acum_p[h] += 1
            acum_f[h] += tn.f(o["total"])
        p = f_ = 0
        for h in range(24):
            p += acum_p[h]
            f_ += acum_f[h]
            if nombre == "hoy" and h > ahora.hour:
                break
            if nombre == "hoy":
                horas.append({"hora": h, "pedidos_hoy": p, "facturacion_hoy": round(f_)})
            else:
                horas[h].update({"pedidos_ayer": p, "facturacion_ayer": round(f_)}) if h < len(horas) else \
                    horas.append({"hora": h, "pedidos_ayer": p, "facturacion_ayer": round(f_)})
    for r in horas:
        r.setdefault("pedidos_hoy", None)
        r.setdefault("facturacion_hoy", None)

    codigo = open(os.path.abspath(__file__), encoding="utf-8").read()
    actualizado = ahora.isoformat(timespec="seconds")
    info = [{"label": "dashboard_datos.py", "value": codigo, "type": "code", "lang": "python"},
            {"label": "Fuentes", "value": "Pedidos pagos de Tiendanube · ventas pagas de Mercado Libre (comisión, envío y mercadería por venta) · gasto de Meta Ads (por día) · gasto de TikTok Ads · costos de cerebro/costos.json"},
            {"label": "Mercado Libre", "value": ml_estado},
            {"label": "Actualizado", "value": actualizado}]
    os.makedirs(salida, exist_ok=True)
    json.dump({"rows": filas, "meta": info}, open(os.path.join(salida, "dias.json"), "w"), ensure_ascii=False)
    json.dump({"rows": horas, "meta": info}, open(os.path.join(salida, "horas.json"), "w"), ensure_ascii=False)
    print(actualizado, "ML:", ml_estado, filas[-1])


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
