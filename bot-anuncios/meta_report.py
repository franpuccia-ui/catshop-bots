#!/usr/bin/env python3
"""Bot de anuncios — extrae datos de Meta Ads y genera un resumen en Markdown + JSON.

No contiene ningún token: el proxy del entorno inyecta la credencial en los pedidos a
graph.facebook.com. Solo lectura (permiso ads_read).

Uso:
    python3 bot-anuncios/meta_report.py            # escribe bot-anuncios/reportes/datos-AAAA-MM-DD.{md,json}
    python3 bot-anuncios/meta_report.py --stdout   # solo imprime
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
CONFIG = json.load(open(os.path.join(HERE, "config.json"), encoding="utf-8"))
BASE = f"https://graph.facebook.com/{CONFIG['api_version']}"
ACT = CONFIG["ad_account_id"]
ART = timezone(timedelta(hours=-3))


def get(path, **params):
    url = f"{BASE}/{path}?{urllib.parse.urlencode(params)}"
    out = []
    while url:
        with urllib.request.urlopen(url, timeout=60) as r:
            d = json.load(r)
        if "error" in d:
            raise RuntimeError(d["error"])
        out.extend(d.get("data", []))
        url = d.get("paging", {}).get("next")
    return out


def metrics(row):
    acts = {a["action_type"]: float(a["value"]) for a in row.get("actions", [])}
    vals = {a["action_type"]: float(a["value"]) for a in row.get("action_values", [])}
    spend = float(row.get("spend", 0))
    purchases = acts.get("purchase", 0.0)
    value = vals.get("purchase", 0.0)
    return {
        "gasto": round(spend),
        "compras": int(purchases),
        "facturacion": round(value),
        "roas": round(value / spend, 2) if spend else 0,
        "cpa": round(spend / purchases) if purchases else None,
        "ctr": round(float(row.get("ctr", 0)), 2),
        "cpm": round(float(row.get("cpm", 0))),
        "frecuencia": round(float(row.get("frequency", 0)), 2),
        "carrito": int(acts.get("add_to_cart", 0)),
        "inicio_pago": int(acts.get("initiate_checkout", 0)),
        # Intención de compra: lo que cuesta cada carrito y cada pago iniciado (señal temprana, antes de las ventas)
        "costo_carrito": round(spend / acts["add_to_cart"]) if acts.get("add_to_cart") else None,
        "costo_pago": round(spend / acts["initiate_checkout"]) if acts.get("initiate_checkout") else None,
    }


FIELDS = "spend,actions,action_values,ctr,cpm,frequency"
ACTIVE = json.dumps([{"field": "ad.effective_status", "operator": "IN", "value": ["ACTIVE"]}])


def flags(m, c):
    """Etiquetas automáticas según criterios de config.json."""
    out = []
    target_cpa = c["cpa_objetivo"]
    if m["compras"] == 0 and m["gasto"] >= c["gasto_sin_venta_alerta_x_cpa"] * target_cpa:
        out.append("GASTA SIN VENDER")
    elif m["compras"] >= c["compras_minimas_para_juzgar"]:
        if m["roas"] < c["roas_equilibrio"]:
            out.append("PIERDE PLATA")
        elif m["roas"] < c["roas_objetivo"]:
            out.append("BAJO OBJETIVO")
        elif m["roas"] >= c["roas_escalar"]:
            out.append("GANADOR")
    else:
        out.append("POCOS DATOS")
    if m["frecuencia"] >= c["frecuencia_fatiga"]:
        out.append("FATIGA")
    return out


def main():
    c = CONFIG["criterios"]
    today = datetime.now(ART).date()
    data = {"fecha": str(today), "cuenta": ACT}

    # Alertas de entrega: cuenta frenada (pago, bloqueo) u horas recientes sin gasto.
    alertas = []
    try:
        cta = json.load(urllib.request.urlopen(f"{BASE}/{ACT}?fields=account_status,disable_reason", timeout=60))
        if cta.get("account_status") != 1:
            alertas.append(f"CUENTA NO ACTIVA (estado {cta.get('account_status')}, motivo {cta.get('disable_reason')}): revisar pago en Meta.")
    except Exception as e:  # no frenar el reporte por esto
        alertas.append(f"No se pudo leer el estado de la cuenta: {e}")
    horas = get(f"{ACT}/insights", date_preset="today", fields="spend",
                breakdowns="hourly_stats_aggregated_by_advertiser_time_zone")
    gasto_hora = {int(h["hourly_stats_aggregated_by_advertiser_time_zone"][:2]): float(h["spend"]) for h in horas}
    ahora = datetime.now(ART).hour
    sin_gasto = [h for h in range(max(7, ahora - 4), ahora) if gasto_hora.get(h, 0) < 100]
    if len(sin_gasto) >= 2:
        alertas.append(f"Sin gasto entre las {sin_gasto[0]}:00 y las {sin_gasto[-1] + 1}:00: ¿anuncios frenados (pago, rechazo, presupuesto)?")
    data["alertas"] = alertas

    data["hoy_parcial"] = metrics((get(f"{ACT}/insights", date_preset="today", fields=FIELDS) or [{}])[0])
    data["ayer"] = [metrics(r) for r in get(f"{ACT}/insights", date_preset="yesterday", fields=FIELDS)] or [metrics({})]
    data["ult_7d"] = metrics((get(f"{ACT}/insights", date_preset="last_7d", fields=FIELDS) or [{}])[0])
    prev_until = today - timedelta(days=8)
    prev_since = today - timedelta(days=14)
    data["7d_anteriores"] = metrics((get(f"{ACT}/insights", fields=FIELDS,
                                         time_range=json.dumps({"since": str(prev_since), "until": str(prev_until)})) or [{}])[0])
    data["diario_14d"] = [dict(fecha=r["date_start"], **metrics(r)) for r in
                          get(f"{ACT}/insights", date_preset="last_14d", time_increment=1, fields=FIELDS)]
    data["campanias_activas"] = [
        {"id": x["id"], "nombre": x["name"], "presupuesto_diario": int(x["daily_budget"]) // 100 if x.get("daily_budget") else None}
        for x in get(f"{ACT}/campaigns", fields="name,daily_budget,effective_status",
                     filtering=json.dumps([{"field": "effective_status", "operator": "IN", "value": ["ACTIVE"]}]))
    ]
    n = c.get("dias_decision_anuncios", 5)
    ads_range = json.dumps({"since": str(today - timedelta(days=n)), "until": str(today - timedelta(days=1))})
    data["dias_anuncios"] = n
    ads = []
    for r in get(f"{ACT}/insights", level="ad", time_range=ads_range, filtering=ACTIVE, limit=100,
                 fields="campaign_name,ad_id,ad_name," + FIELDS):
        m = metrics(r)
        ads.append({"campania": r.get("campaign_name"), "anuncio": r.get("ad_name"), "ad_id": r.get("ad_id"),
                    **m, "etiquetas": flags(m, c)})
    ads.sort(key=lambda a: -a["gasto"])

    # Anuncios nuevos (subidos hace <= 7 días): gasto desde que se subieron.
    # Sirve para la prueba acordada: si a los 3 días gastaron < umbral, pasar a campañas de testeo de $30k.
    desde = today - timedelta(days=7)
    nuevos = []
    for ad in get(f"{ACT}/ads", fields="id,name,created_time,campaign{name}", filtering=ACTIVE, limit=200):
        creado = datetime.strptime(ad["created_time"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc).astimezone(ART)
        if creado.date() < desde:
            continue
        ins = get(f"{ad['id']}/insights", date_preset="maximum", fields=FIELDS)
        m = metrics(ins[0] if ins else {})
        dias = (datetime.now(ART) - creado).days
        nuevos.append({"anuncio": ad["name"], "campania": ad.get("campaign", {}).get("name"), "creado": str(creado.date()),
                       "dias": dias, **m,
                       "sin_presupuesto": dias >= 3 and m["gasto"] < c.get("gasto_minimo_nuevo_3d", 10000)})
    nuevos.sort(key=lambda a: a["creado"])
    data["anuncios_nuevos"] = nuevos
    data["anuncios_activos"] = ads

    # Candidatos a Bid Cap (METODO-BIDCAP-COSTCAP.md, sección 6): últimos 14 días, agrupado por nombre de anuncio,
    # con el desglose por segmento de público (prospecting = público nuevo).
    es_jueves = today.weekday() == 3 or "--bidcap" in sys.argv  # decisión del dueño 12/12: solo los jueves
    r14 = json.dumps({"since": str(today - timedelta(days=14)), "until": str(today - timedelta(days=1))})
    seg = {}
    try:
        for r in (get(f"{ACT}/insights", level="ad", time_range=r14, limit=500, breakdowns="user_segment_key",
                     fields="ad_name," + FIELDS) if es_jueves else []):
            s = seg.setdefault(r["ad_name"], {"rows": [], "nuevo": 0.0})
            s["rows"].append(r)
            if r.get("user_segment_key") == "prospecting":
                s["nuevo"] += float(r.get("spend", 0))
    except Exception as e:
        data.setdefault("alertas", []).append(f"No se pudo leer el desglose por público: {e}")
    ref_pago = data["ult_7d"].get("costo_pago") or 0
    cands = []
    for name, s in seg.items():
        tot = {"spend": 0.0, "actions": {}, "action_values": {}}
        for r in s["rows"]:
            tot["spend"] += float(r.get("spend", 0))
            for k in ("actions", "action_values"):
                for a in r.get(k, []) or []:
                    tot[k][a["action_type"]] = tot[k].get(a["action_type"], 0) + float(a["value"])
        row = {"spend": tot["spend"], **{k: [{"action_type": t, "value": v} for t, v in tot[k].items()] for k in ("actions", "action_values")}}
        m = metrics(row)
        if m["gasto"] < c.get("bidcap_gasto_min", 150000):
            continue
        pct_nuevo = round(100 * s["nuevo"] / m["gasto"]) if m["gasto"] else 0
        ok = (m["roas"] >= c.get("roas_escalar", 2.6) and (m["costo_pago"] or 1e12) <= ref_pago and pct_nuevo >= 70)
        cands.append({"anuncio": name, **m, "pct_nuevo": pct_nuevo, "califica": ok})
    cands.sort(key=lambda x: (-x["califica"], -x["roas"]))
    data["bidcap_candidatos"] = cands

    md = render(data, c)
    if "--stdout" in sys.argv:
        print(md)
        return
    outdir = os.path.join(HERE, "reportes")
    os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, f"datos-{today}")
    json.dump(data, open(base + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    open(base + ".md", "w", encoding="utf-8").write(md)
    print(md)
    print(f"\n[guardado en {base}.md/.json]")


def money(x):
    return "-" if x is None else "$" + f"{x:,.0f}".replace(",", ".")


def render(d, c):
    h, a, w, p = d["hoy_parcial"], d["ayer"][0], d["ult_7d"], d["7d_anteriores"]

    def delta(new, old):
        return f"{(new - old) / old * 100:+.0f}%" if old else "n/d"

    L = [f"# Datos Meta Ads — {d['fecha']}", "",
         *([f"⚠️ {a}" for a in d.get("alertas", [])] + ([""] if d.get("alertas") else [])),
         f"Criterios: ROAS equilibrio {c['roas_equilibrio']} · objetivo {c['roas_objetivo']} · escalar {c['roas_escalar']} · CPA objetivo {money(c['cpa_objetivo'])}", "",
         "| | Hoy (parcial) | Ayer | Últ. 7 días | 7 días anteriores | Cambio 7d |", "|---|---|---|---|---|---|"]
    for k, lab, f in [("gasto", "Gasto", money), ("compras", "Compras", str), ("facturacion", "Facturación", money),
                      ("roas", "ROAS", str), ("cpa", "Costo por venta", money),
                      ("carrito", "Carritos", str), ("costo_carrito", "Costo por carrito", money),
                      ("inicio_pago", "Pagos iniciados", str), ("costo_pago", "Costo por pago iniciado", money),
                      ("ctr", "CTR %", str), ("cpm", "CPM", money)]:
        L.append(f"| {lab} | {f(h[k])} | {f(a[k])} | {f(w[k])} | {f(p[k])} | {delta(w[k] or 0, p[k] or 0)} |")
    L += ["", "## Campañas activas", ""]
    for x in d["campanias_activas"]:
        L.append(f"- {x['nombre']} — presupuesto diario {money(x['presupuesto_diario'])}")
    L += ["", f"## Anuncios activos (últimos {d['dias_anuncios']} días completos)", "",
          "| Anuncio | Campaña | Gasto | Compras | ROAS | CPA | Carritos | $/carrito | Pagos inic. | $/pago inic. | CTR | Frec. | Etiquetas |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in d["anuncios_activos"]:
        L.append(f"| {x['anuncio']} | {x['campania']} | {money(x['gasto'])} | {x['compras']} | {x['roas']} | {money(x['cpa'])} | {x['carrito']} | {money(x['costo_carrito'])} | {x['inicio_pago']} | {money(x['costo_pago'])} | {x['ctr']} | {x['frecuencia']} | {', '.join(x['etiquetas'])} |")
    L += ["", f"## Anuncios nuevos (últimos 7 días) — gasto desde que se subieron", "",
          f"Dato: anuncios que a los 3 días gastaron menos de {money(c.get('gasto_minimo_nuevo_3d', 10000))} (Meta casi no les da presupuesto). Por decisión del dueño, todo sigue en la Madre.", "",
          "| Anuncio | Campaña | Subido | Días | Gasto | Compras | ROAS | Carritos | $/carrito | Pagos inic. | $/pago inic. | CTR | Alerta |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for x in d.get("anuncios_nuevos", []):
        L.append(f"| {x['anuncio']} | {x['campania']} | {x['creado']} | {x['dias']} | {money(x['gasto'])} | {x['compras']} | {x['roas']} | {x['carrito']} | {money(x['costo_carrito'])} | {x['inicio_pago']} | {money(x['costo_pago'])} | {x['ctr']} | {'SIN PRESUPUESTO' if x['sin_presupuesto'] else ''} |")
    cs = d.get("bidcap_candidatos", [])
    if cs:
        n_ok = sum(x["califica"] for x in cs)
        cpas = [x["cpa"] for x in cs if x["califica"] and x["cpa"]]
        L += ["", "## Candidatos a Bid Cap (últimos 14 días, todas las campañas)", "",
              f"Criterio: ≥ {money(c.get('bidcap_gasto_min', 150000))} gastados, ROAS ≥ {c.get('roas_escalar', 2.6)}, pago iniciado ≤ promedio de la cuenta ({money(d['ult_7d'].get('costo_pago'))}) y ≥ 70% del gasto en público nuevo.",
              f"Califican: **{n_ok}** (ideal 6)." + (f" CPA promedio {money(sum(cpas) / len(cpas))} → puja central ×2 ≈ {money(2 * sum(cpas) / len(cpas))}." if cpas else ""), "",
              "| Anuncio | Gasto | Compras | ROAS | CPA | $/pago inic. | % gasto público nuevo | Califica |", "|---|---|---|---|---|---|---|---|"]
        for x in cs:
            L.append(f"| {x['anuncio']} | {money(x['gasto'])} | {x['compras']} | {x['roas']} | {money(x['cpa'])} | {money(x['costo_pago'])} | {x['pct_nuevo']}% | {'✅' if x['califica'] else ''} |")
    return "\n".join(L)


if __name__ == "__main__":
    main()
