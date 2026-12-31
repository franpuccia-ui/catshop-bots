#!/usr/bin/env python3
"""Recordatorios de Mercado Libre (SOLO LECTURA). Sin datos de compradores en la salida.

Antes de usarlo: token vigente en .privado/mltoken.json (ver "Acceso a la API" en INSTRUCCIONES.md).
Uso:
  python3 bot-mercadolibre/recordatorio.py despachos [todo|flex|agencia]
  python3 bot-mercadolibre/recordatorio.py preguntas
  python3 bot-mercadolibre/recordatorio.py reclamos
  python3 bot-mercadolibre/recordatorio.py reputacion
  python3 bot-mercadolibre/recordatorio.py bienvenida [--enviar]   # mensaje post-venta a ventas nuevas (sin --enviar solo muestra)
  python3 bot-mercadolibre/recordatorio.py novedades   # solo lo nuevo desde el último aviso (estado en .privado/ml_avisos.json)
"""
import json
import os
import urllib.error
import urllib.request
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


ESTADO = os.path.join(ml.PRIV, "ml_avisos.json")


def novedades():
    """Mensajes post-venta, preguntas, reclamos y ventas nuevas desde el último aviso."""
    nuevo_estado = not os.path.exists(ESTADO)
    st = {} if nuevo_estado else json.load(open(ESTADO))
    vq, vc, vm, vo = set(st.get("q", [])), dict(st.get("c", {})), dict(st.get("m", {})), set(st.get("o", []))
    corte = ahora() - timedelta(hours=2)  # primera vez: solo lo de las últimas 2 h

    def viejo(fecha):
        return nuevo_estado and datetime.fromisoformat(fecha.replace("Z", "+00:00")) < corte
    out = []
    # preguntas
    qs = g("/questions/search", seller_id=YO, status="UNANSWERED", api_version=4, limit=50).get("questions", [])
    for q in qs:
        if str(q["id"]) in vq:
            continue
        vq.add(str(q["id"]))
        if viejo(q["date_created"]):
            continue
        tit = g(f"/items/{q['item_id']}").get("title", q["item_id"])[:45]
        out.append(f"❓ PREGUNTA · {tit} · id {q['id']} · \"{q['text'][:250]}\"")
    # reclamos (nuevos o con mensajes nuevos)
    cs = g("/post-purchase/v1/claims/search", player_role="respondent", player_user_id=YO, status="opened",
           limit=50, sort="date_created:desc").get("data", [])
    for c in cs:
        cid = str(c["id"])
        msgs = g(f"/post-purchase/v1/claims/{cid}/messages")
        n = len(msgs) if isinstance(msgs, list) else 0
        if cid not in vc:
            if not viejo(c["date_created"]):
                motivo = g(f"/post-purchase/v1/claims/reasons/{c['reason_id']}").get("detail", c["reason_id"])
                a = g(f"/post-purchase/v1/claims/{cid}/affects-reputation").get("affects_reputation")
                out.append(f"⚠️ RECLAMO NUEVO · {motivo} · {c['resource']} · reputación: {a} · id {cid}")
        elif n > vc[cid]:
            ult = sorted(msgs, key=lambda x: x.get("date_created", ""))[-1]
            out.append(f"💬 RECLAMO {cid} · mensaje nuevo de {ult.get('sender_role')}: \"{(ult.get('message') or '')[:250]}\"")
        vc[cid] = n
    # ventas de los últimos 10 días: ventas nuevas y mensajes post-venta del comprador
    desde = (ahora() - timedelta(days=10)).strftime("%Y-%m-%dT%H:%M:%S.000-03:00")
    ords = []
    off = 0
    while True:
        r = g("/orders/search", seller=YO, sort="date_desc", limit=50, offset=off, **{"order.date_created.from": desde})
        ords += r.get("results", [])
        off += 50
        if off >= r.get("paging", {}).get("total", 0):
            break
    ventas = []
    for o in ords:
        if str(o["id"]) not in vo:
            vo.add(str(o["id"]))
            if o["status"] == "paid" and not viejo(o["date_created"]):
                ventas.append(", ".join(f"{i['quantity']}x {i['item']['title'][:35]}" for i in o["order_items"]))

    def msgs_de(o):
        pack = str(o.get("pack_id") or o["id"])
        m = g(f"/messages/packs/{pack}/sellers/{YO}", tag="post_sale", mark_as_read="false")
        return pack, o, (m.get("messages") or []) if isinstance(m, dict) else []

    with ThreadPoolExecutor(6) as ex:
        res = list(ex.map(msgs_de, ords))
    for pack, o, msgs in res:
        if not msgs:
            continue
        msgs = sorted(msgs, key=lambda x: x["message_date"]["created"])
        ult = msgs[-1]
        if vm.get(pack) == ult["id"]:
            continue
        vm[pack] = ult["id"]
        if str(ult["from"]["user_id"]) == str(YO):
            continue
        if viejo(ult["message_date"]["created"]):
            continue
        prod = ", ".join(i["item"]["title"][:35] for i in o["order_items"])
        adj = len(ult.get("message_attachments") or [])
        out.append(f"📩 MENSAJE DE COMPRADOR · venta {o['id']} ({prod}) · \"{ult['text'][:300]}\"" + (f" · {adj} adjunto(s)" if adj else ""))
    if ventas:
        out.append(f"🛒 {len(ventas)} VENTA(S) NUEVA(S): " + " | ".join(ventas))
    json.dump({"q": sorted(vq), "c": vc, "m": vm, "o": sorted(vo)[-2000:]}, open(ESTADO, "w"))
    print("\n".join(out) if out else "SIN NOVEDADES")


MSJ_GUANTE = ("¡Hola! Gracias por tu compra en Cat Shop. Tu guante es negro con tira amarilla y palma gris, y viene en "
              "bolsita sin logo impreso. Para que junte más pelo, pasalo sobre la tela siempre en una misma dirección y "
              "retirá el pelo con la mano. Si algo no te convence, escribinos por acá antes de abrir un reclamo y lo "
              "resolvemos rápido.")
MSJ_OTRO = ("¡Hola! Gracias por tu compra en Cat Shop. Ya estamos preparando tu pedido y te avisamos cuando salga. Si tenés "
            "cualquier duda o algo no te convence cuando lo recibas, escribinos por acá antes de abrir un reclamo y lo "
            "resolvemos rápido.")
BIENV = os.path.join(ml.PRIV, "ml_bienvenida.json")
DESDE_BIENV = "2026-12-31T15:00:00-03:00"  # solo ventas posteriores a la activación


def bienvenida(enviar=False):
    """Un mensaje por venta (opción OTHER de ML, máximo 1 por venta), antes del despacho."""
    hechos = set(json.load(open(BIENV))) if os.path.exists(BIENV) else set()
    r = g("/orders/search", seller=YO, sort="date_desc", limit=50, **{"order.status": "paid",
          "order.date_created.from": DESDE_BIENV.replace("-03:00", ".000-03:00")})
    tok = TOK
    n = 0
    for o in r.get("results", []):
        pack = str(o.get("pack_id") or o["id"])
        if pack in hechos:
            continue
        sid = (o.get("shipping") or {}).get("id")
        if sid and g(f"/shipments/{sid}").get("status") not in ("ready_to_ship", "pending", "handling"):
            hechos.add(pack)
            continue
        m = g(f"/messages/packs/{pack}/sellers/{YO}", tag="post_sale", mark_as_read="false")
        if any(str(x["from"]["user_id"]) == str(YO) for x in (m.get("messages") or [])):
            hechos.add(pack)  # ya le escribimos
            continue
        caps = g(f"/messages/action_guide/packs/{pack}/caps_available", tag="post_sale")
        if not any(c.get("option_id") == "OTHER" and c.get("cap_available", 0) > 0 for c in (caps or [])):
            hechos.add(pack)
            continue
        guante = any("guante" in i["item"]["title"].lower() for i in o["order_items"])
        texto = MSJ_GUANTE if guante else MSJ_OTRO
        prods = ", ".join(i["item"]["title"][:35] for i in o["order_items"])
        if not enviar:
            print(f"(simulación) venta {o['id']} · {prods} · {'guante' if guante else 'otro'}")
            continue
        req = urllib.request.Request(f"{ml.API}/messages/action_guide/packs/{pack}/option?tag=post_sale",
                                     data=json.dumps({"option_id": "OTHER", "text": texto}).encode(), method="POST",
                                     headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=40) as x:
                x.read()
            print(f"ENVIADO venta {o['id']} · {prods}")
            hechos.add(pack)
            n += 1
        except urllib.error.HTTPError as e:
            print(f"ERROR venta {o['id']}: {e.code} {e.read().decode()[:200]}")
    json.dump(sorted(hechos), open(BIENV, "w"))
    if enviar and not n:
        print("BIENVENIDA: nada para enviar")


if __name__ == "__main__":
    modo = sys.argv[1] if len(sys.argv) > 1 else "despachos"
    if modo == "bienvenida":
        bienvenida("--enviar" in sys.argv)
    elif modo == "despachos":
        despachos(sys.argv[2] if len(sys.argv) > 2 else "todo")
    else:
        {"preguntas": preguntas, "reclamos": reclamos, "reputacion": reputacion, "novedades": novedades}[modo]()
