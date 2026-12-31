#!/usr/bin/env python3
"""Recordatorios de Mercado Libre (SOLO LECTURA). Sin datos de compradores en la salida.

Antes de usarlo: token vigente en .privado/mltoken.json (ver "Acceso a la API" en INSTRUCCIONES.md).
Uso:
  python3 bot-mercadolibre/recordatorio.py despachos [todo|flex|agencia]
  python3 bot-mercadolibre/recordatorio.py preguntas
  python3 bot-mercadolibre/recordatorio.py reclamos
  python3 bot-mercadolibre/recordatorio.py reputacion
"""
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "bot-finanzas"))
import ml  # noqa: E402

YO = 47326466
TOK = json.load(open(ml.TOKEN))["access_token"]
ART = ml.ART
TIPO = {"self_service": "Flex", "xd_drop_off": "Agencia/colecta", "drop_off": "Correo", "cross_docking": "Colecta"}


def g(path, **q):
    return ml._get(TOK, path, **q)


def ahora():
    return datetime.now(ART)


def despachos(filtro="todo"):
    r = g("/orders/search", seller=YO, **{"order.status": "paid"}, sort="date_desc", limit=50)
    ords = [o for o in r.get("results", []) if (o.get("shipping") or {}).get("id")]

    def uno(o):
        sid = o["shipping"]["id"]
        s = g(f"/shipments/{sid}")
        if s.get("status") not in ("ready_to_ship", "pending", "handling"):
            return None
        if s.get("substatus") in ("dropped_off", "picked_up", "in_hub"):
            return None
        sla = g(f"/shipments/{sid}/sla")
        tipo = s.get("logistic_type")
        if filtro == "flex" and tipo != "self_service":
            return None
        if filtro == "agencia" and tipo == "self_service":
            return None
        prods = ", ".join(f"{i['quantity']}x {i['item']['title'][:40]}" for i in o["order_items"])
        lim = sla.get("expected_date")
        return (lim or "9999", TIPO.get(tipo, tipo), s.get("substatus"), prods, o["id"])

    with ThreadPoolExecutor(6) as ex:
        pend = sorted(p for p in ex.map(uno, ords) if p)
    hoy = ahora().date()
    print(f"DESPACHOS ({filtro}) — {len(pend)} pendientes — {ahora():%d/%m %H:%M}")
    for lim, tipo, sub, prods, oid in pend:
        marca = ""
        if lim != "9999":
            d = datetime.fromisoformat(lim).astimezone(ART)
            marca = "VENCIDO" if d < ahora() else ("HOY" if d.date() == hoy else "")
            lim = f"{d:%a %d/%m %H:%M}"
        print(f"- [{marca or 'ok'}] límite {lim} · {tipo} · {sub} · {prods} · venta {oid}")


def preguntas():
    r = g("/questions/search", seller_id=YO, status="UNANSWERED", api_version=4, limit=50)
    qs = r.get("questions", [])
    print(f"PREGUNTAS SIN RESPONDER — {len(qs)}")
    titulos = {}
    for q in qs:
        it = q["item_id"]
        if it not in titulos:
            titulos[it] = g(f"/items/{it}").get("title", it)[:45]
        print(f"- {q['date_created'][:16]} · {titulos[it]} · id {q['id']} · \"{q['text'][:200]}\"")


def reclamos():
    r = g("/post-purchase/v1/claims/search", player_role="respondent", player_user_id=YO, status="opened",
          limit=50, sort="date_created:desc")
    cs = r.get("data", [])
    print(f"RECLAMOS ABIERTOS — {len(cs)}")
    for c in cs:
        a = g(f"/post-purchase/v1/claims/{c['id']}/affects-reputation").get("affects_reputation")
        motivo = g(f"/post-purchase/v1/claims/reasons/{c['reason_id']}").get("detail", c["reason_id"])
        print(f"- {c['date_created'][:10]} · {c['type']}/{c['stage']} · {motivo} · {c['resource']} · "
              f"reputación: {a} · id {c['id']}")


def reputacion():
    rep = g(f"/users/{YO}")["seller_reputation"]
    m = rep["metrics"]
    print(f"REPUTACIÓN — nivel {rep['level_id']} · ventas 60 d: {m['sales']['completed']}")
    for k, tope in (("claims", 0.015), ("delayed_handling_time", 0.10), ("cancellations", 0.01)):
        x = m[k]
        print(f"- {k}: {x['rate']*100:.2f}% ({x['value']}) · tope verde aprox. {tope*100:.1f}%")


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "despachos"
    if modo == "despachos":
        despachos(sys.argv[2] if len(sys.argv) > 2 else "todo")
    else:
        {"preguntas": preguntas, "reclamos": reclamos, "reputacion": reputacion}[modo]()
