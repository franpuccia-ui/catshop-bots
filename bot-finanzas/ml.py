#!/usr/bin/env python3
"""Ventas de Mercado Libre para finanzas (SOLO LECTURA).

Credenciales: nunca en el repo. Viven en la base privada del dashboard
(data/users/<id>/mlsecret y data/users/<id>/mltoken) y, durante el trabajo, en la carpeta
local .privado/ (está en .gitignore):
  .privado/mlsecret.json  → {"client_id": ..., "secret": ...}
  .privado/mltoken.json   → respuesta de /oauth/token (+ "obtenido": epoch)

El refresh_token de ML es de UN SOLO USO: si este script renueva el acceso, escribe el token nuevo
en .privado/mltoken.json y avisa con la palabra RENOVADO, y hay que subirlo enseguida a la base
privada (db_write_files con ifVersion) para que el otro bot no use uno vencido.

Uso:
  python3 bot-finanzas/ml.py importar ARCHIVO_DB_GET SALIDA.json   # pasa un db_get(as_file) a JSON plano
  python3 bot-finanzas/ml.py token                                  # renueva si hace falta (imprime OK/RENOVADO)
  python3 bot-finanzas/ml.py dia [AAAA-MM-DD]                       # resumen de un día
"""
import collections
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "cerebro"))
import tiendanube as tn  # noqa: E402

PRIV = os.path.join(RAIZ, ".privado")
TOKEN = os.path.join(PRIV, "mltoken.json")
SECRET = os.path.join(PRIV, "mlsecret.json")
ENVIOS = os.path.join(PRIV, "ml_envios.json")  # caché del costo de envío por envío (no es secreto)
API = "https://api.mercadolibre.com"
ART = tn.ART


def disponible():
    return os.path.exists(TOKEN) and os.path.exists(SECRET)


def importar(blob, salida):
    """Convierte la salida de db_get(as_file=true) en el JSON plano del documento."""
    doc = None
    for linea in open(blob, encoding="utf-8"):
        i = linea.find("{")
        if i < 0:
            continue
        try:
            o = json.loads(linea[i:])
        except ValueError:
            continue
        doc = o.get("data", o)
    if not doc:
        raise SystemExit("no encontré el documento en " + blob)
    os.makedirs(PRIV, exist_ok=True)
    os.chmod(PRIV, 0o700)
    json.dump(doc, open(salida, "w"))
    os.chmod(salida, 0o600)
    print("ok", os.path.basename(salida), sorted(k for k in doc if k not in ("secret", "access_token", "refresh_token")))


def _post_token(datos):
    req = urllib.request.Request(API + "/oauth/token", data=urllib.parse.urlencode(datos).encode(),
                                 headers={"Content-Type": "application/x-www-form-urlencoded", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def token_vigente():
    """Devuelve (access_token, renovado). Renueva si faltan menos de 15 minutos."""
    t = json.load(open(TOKEN))
    if t.get("obtenido", 0) + t.get("expires_in", 0) - 900 > time.time():
        return t["access_token"], False
    s = json.load(open(SECRET))
    nuevo = _post_token({"grant_type": "refresh_token", "client_id": s["client_id"], "client_secret": s["secret"],
                         "refresh_token": t["refresh_token"]})
    nuevo["obtenido"] = int(time.time())
    json.dump(nuevo, open(TOKEN, "w"))
    os.chmod(TOKEN, 0o600)
    return nuevo["access_token"], True


def _get(tok, path, **q):
    url = API + path + ("?" + urllib.parse.urlencode(q) if q else "")
    req = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok})
    for intento in range(4):
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503):
                time.sleep(2 + 2 * intento)
                continue
            if e.code == 404:
                return {}
            raise
    raise RuntimeError("Mercado Libre: demasiados reintentos en " + path)


def pedidos(tok, desde, hasta=None):
    """Pedidos pagos (no cancelados) creados desde `desde` (datetime con zona)."""
    q = {"seller": json.load(open(TOKEN))["user_id"], "order.status": "paid", "sort": "date_asc", "limit": 50,
         "order.date_created.from": desde.strftime("%Y-%m-%dT%H:%M:%S.000-03:00")}
    if hasta:
        q["order.date_created.to"] = hasta.strftime("%Y-%m-%dT%H:%M:%S.000-03:00")
    out, off = [], 0
    while True:
        r = _get(tok, "/orders/search", offset=off, **q)
        res = r.get("results", [])
        out.extend(res)
        off += len(res)
        if not res or off >= r.get("paging", {}).get("total", 0) or off >= 9950:
            break
    return out


def unidades(titulo, cantidad):
    """Productos de costos.json que lleva una publicación de ML (las publicaciones X2 y los combos traen más de uno)."""
    t = titulo.lower()
    lleva = collections.Counter()
    if "guante" in t:
        lleva["guante"] += cantidad * (2 if ("x2" in t or "x 2" in t or "pack 2" in t) else 1)
    if "cepillo" in t:
        lleva["cepillo"] += cantidad
    if not lleva:
        _, clave = tn.costo_producto(titulo)
        if clave:
            lleva[clave] += cantidad
    return lleva


def costo_envio(tok, envio_id, cache):
    k = str(envio_id)
    if k in cache:
        return cache[k]
    c = _get(tok, f"/shipments/{envio_id}/costs")
    yo = json.load(open(TOKEN))["user_id"]
    costo = sum(float(s.get("cost") or 0) for s in c.get("senders", []) if s.get("user_id") == yo)
    cache[k] = costo
    return costo


def por_dia(desde, hasta=None):
    """{AAAA-MM-DD: {ml_pedidos, ml_facturacion, ml_comision, ml_envio, ml_mercaderia, ml_ganancia_bruta}}.
    Devuelve también si se renovó el token y los productos sin costo."""
    tok, renovado = token_vigente()
    try:
        cache = json.load(open(ENVIOS))
    except (OSError, ValueError):
        cache = {}
    dias = collections.defaultdict(lambda: collections.defaultdict(float))
    sin_costo = collections.Counter()
    envios_vistos = set()
    for o in pedidos(tok, desde, hasta):
        if o.get("status") != "paid":
            continue
        local = datetime.fromisoformat(o["date_created"]).astimezone(ART)
        d = dias[local.date().isoformat()]
        momento = local.strftime("%Y-%m-%dT%H:%M")
        d["ml_pedidos"] += 1
        d["ml_facturacion"] += float(o.get("total_amount") or 0)
        for it in o.get("order_items", []):
            q = int(it.get("quantity") or 1)
            d["ml_comision"] += float(it.get("sale_fee") or 0) * q
            lleva = unidades(it["item"]["title"], q)
            if not lleva:
                sin_costo[it["item"]["title"][:50]] += q
            for clave, n in lleva.items():
                c, _ = tn.costo_producto(clave, momento)
                d["ml_mercaderia"] += (c or 0) * n
        env = (o.get("shipping") or {}).get("id")
        if env and env not in envios_vistos:
            envios_vistos.add(env)
            d["ml_envio"] += costo_envio(tok, env, cache)
    os.makedirs(PRIV, exist_ok=True)
    json.dump(cache, open(ENVIOS, "w"))
    salida = {}
    for k, d in dias.items():
        d["ml_ganancia_bruta"] = d["ml_facturacion"] - d["ml_comision"] - d["ml_envio"] - d["ml_mercaderia"]
        salida[k] = {x: round(v) for x, v in d.items()}
    return salida, renovado, sin_costo


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "importar":
        importar(sys.argv[2], sys.argv[3])
        return
    if len(sys.argv) > 1 and sys.argv[1] == "token":
        _, renovado = token_vigente()
        print("RENOVADO" if renovado else "OK")
        return
    dia = sys.argv[2] if len(sys.argv) > 2 else datetime.now(ART).date().isoformat()
    ini = datetime.fromisoformat(dia).replace(tzinfo=ART)
    datos, renovado, sin = por_dia(ini, ini + timedelta(days=1))
    print(json.dumps(datos.get(dia, {}), ensure_ascii=False))
    if sin:
        print("sin costo:", dict(sin))
    if renovado:
        print("RENOVADO")


if __name__ == "__main__":
    main()
