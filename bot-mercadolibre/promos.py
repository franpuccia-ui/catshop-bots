#!/usr/bin/env python3
"""Reintenta las promociones aprobadas por el dueño hasta que ML las acepte (las publicaciones nuevas tardan en ser "candidatas").
Pendientes en bot-mercadolibre/promos-pendientes.json: [{item, deal_price, start, finish, nota}]. Imprime solo lo que cambió."""
import json, os, sys, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone
ART = timezone(timedelta(hours=-3))
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(RAIZ, "bot-mercadolibre", "promos-pendientes.json")
tok = json.load(open(os.path.join(RAIZ, ".privado", "mltoken.json")))["access_token"]
H = {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}
pend = json.load(open(P)) if os.path.exists(P) else []
quedan = []
for x in pend:
    ahora = datetime.now(ART).replace(tzinfo=None)
    if x.get("no_antes") and ahora < datetime.fromisoformat(x["no_antes"]):
        quedan.append(x)  # todavía no (ej.: esperar que venza la promo anterior)
        continue
    inicio = max(datetime.fromisoformat(x["start"]), ahora + timedelta(minutes=2)).strftime("%Y-%m-%dT%H:%M:%S")
    body = {"promotion_type": "PRICE_DISCOUNT", "deal_price": x["deal_price"], "start_date": inicio, "finish_date": x["finish"]}
    r = urllib.request.Request(f"https://api.mercadolibre.com/seller-promotions/items/{x['item']}?app_version=v2",
                               data=json.dumps(body).encode(), method="POST", headers=H)
    try:
        with urllib.request.urlopen(r, timeout=40) as resp:
            resp.read()
        print(f"PROMO OK {x['item']} ({x.get('nota','')}) → ${x['deal_price']:,} hasta {x['finish'][:10]}")
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:200]
        if "No candidates" not in msg:
            print(f"PROMO ERROR {x['item']}: {e.code} {msg}")
        quedan.append(x)
json.dump(quedan, open(P, "w"), indent=1)
