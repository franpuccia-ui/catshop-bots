#!/usr/bin/env python3
"""Métricas a pedir: spend, complete_payment, total_complete_payment_rate (= valor de las compras CompletePayment).

Carga en cerebro/tiktok_gasto.json la respuesta de report_integrated_get (TikTok for Business).

Uso: python3 bot-finanzas/cargar_tiktok.py DESDE HASTA < respuesta.json
  DESDE/HASTA: AAAA-MM-DD (el mismo rango que se consultó). Los días del rango sin filas
  se cargan con gasto 0 (desde el 12/12/2026, cuando arrancó TikTok Ads).
"""
import json
import os
import sys
from datetime import date, datetime, timedelta, timezone

ARCH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cerebro", "tiktok_gasto.json")
INICIO = date(2026, 12, 12)

desde, hasta = (date.fromisoformat(x) for x in sys.argv[1:3])
resp = json.load(sys.stdin)
filas = (resp.get("data") or resp).get("list", [])
datos = json.load(open(ARCH, encoding="utf-8"))
dias = datos.setdefault("dias", {})
d = max(desde, INICIO)
while d <= hasta:
    dias[d.isoformat()] = {"gasto": 0.0, "compras": 0, "valor": 0.0}
    d += timedelta(days=1)
for f in filas:
    dia = f["dimensions"]["stat_time_day"][:10]
    m = f["metrics"]
    dias[dia] = {"gasto": float(m.get("spend") or 0), "compras": int(float(m.get("complete_payment") or 0)),
                 "valor": float(m.get("total_complete_payment_rate") or m.get("total_purchase_value") or 0)}
datos["dias"] = dict(sorted(dias.items()))
datos["actualizado"] = datetime.now(timezone(timedelta(hours=-3))).strftime("%d/%m/%Y %H:%M")
json.dump(datos, open(ARCH, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print({k: v for k, v in datos["dias"].items() if desde.isoformat() <= k <= hasta.isoformat()})
