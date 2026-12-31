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


# Envíos Flex (logistic_type "self_service"): el costo real es lo que cobra el repartidor por zona
# (tabla del dueño, 31/12/2026). Reemplaza el costo que informa ML para esos envíos.
FLEX_TARIFA = {"CABA": 4500, "Cordón 1": 5500, "Cordón 2": 6000, "Cordón 3": 7500}
_FLEX_PARTIDOS = {
    "Cordón 1": ["san isidro", "vicente lopez", "san martin", "general san martin", "tres de febrero", "hurlingham",
                 "ituzaingo", "moron", "lomas de zamora", "lanus", "avellaneda",
                 # localidades de esos partidos
                 "martinez", "acassuso", "beccar", "boulogne", "villa adelina", "florida", "olivos", "munro",
                 "la lucila", "carapachay", "villa martelli", "villa ballester", "san andres", "jose leon suarez",
                 "caseros", "ciudadela", "santos lugares", "saenz pena", "villa bosch", "el palomar", "martin coronado",
                 "villa tesei", "william morris", "castelar", "haedo", "villa sarmiento", "banfield", "temperley",
                 "turdera", "llavallol", "remedios de escalada", "gerli", "valentin alsina", "monte chingolo",
                 "wilde", "villa dominico", "sarandi", "dock sud", "pineyro", "san justo", "ramos mejia",
                 "villa luzuriaga", "lomas del mirador", "la tablada", "tapiales", "aldo bonzi", "villa madero",
                 "isidro casanova", "ciudad evita", "villa lynch", "villa maipu", "billinghurst", "villa centenario",
                 "villa fiorito", "ingeniero budge", "villa insuperable", "lomas del palomar", "ciudad jardin",
                 "villa raffo", "loma hermosa", "pablo podesta", ],
    "Cordón 2": ["tigre", "san fernando", "malvinas argentinas", "jose c. paz", "jose c paz", "san miguel", "moreno",
                 "merlo", "ezeiza", "esteban echeverria", "almirante brown", "quilmes", "florencio varela",
                 "berazategui",
                 "don torcuato", "general pacheco", "benavidez", "el talar", "victoria", "virreyes", "grand bourg",
                 "los polvorines", "tortuguitas", "bella vista", "muniz", "paso del rey", "padua", "ituzaingo sur",
                 "monte grande", "luis guillon", "canning", "adrogue", "burzaco", "longchamps", "rafael calzada",
                 "jose marmol", "claypole", "bernal", "bernal este", "bernal oeste", "ezpeleta", "san francisco solano",
                 "gonzalez catan", "gregorio de laferrere", "laferrere", "virrey del pino", "rafael castillo",
                 "20 de junio", "veinte de junio"],
    "Cordón 3": ["zarate", "campana", "escobar", "pilar", "lujan", "general rodriguez", "marcos paz", "canuelas",
                 "san vicente", "guernica", "presidente peron", "la plata", "ensenada", "berisso",
                 "pte. derqui", "presidente derqui", "del viso", "garin", "ingeniero maschwitz", "belen de escobar",
                 "city bell", "gonnet", "tolosa", "los hornos", "villa elisa"],
}
_FLEX_ZONA = {loc: z for z, locs in _FLEX_PARTIDOS.items() for loc in locs}
_MATANZA_SUR_CP = {"1755", "1757", "1759", "1761", "1763", "1764"}


def _sin_tildes(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", (t or "").lower().strip()) if unicodedata.category(c) != "Mn")


def zona_flex(direccion):
    """Zona de la tabla Flex según la dirección de entrega (solo se usa en memoria, no se guarda)."""
    provincia = _sin_tildes((direccion.get("state") or {}).get("name"))
    ciudad = _sin_tildes((direccion.get("city") or {}).get("name"))
    cp = "".join(ch for ch in str(direccion.get("zip_code") or "") if ch.isdigit())[:4]
    if "capital federal" in provincia or provincia == "caba" or ciudad in ("caba", "capital federal"):
        return "CABA"
    if ciudad == "la matanza":
        return "Cordón 2" if cp in _MATANZA_SUR_CP else "Cordón 1"
    return _FLEX_ZONA.get(ciudad)


def costo_envio(tok, envio_id, cache):
    """Costo del envío para el vendedor. En la caché solo se guarda el costo por shipment id (nada del comprador)."""
    k = "v2:" + str(envio_id)
    if k in cache:
        return cache[k]
    costo = None
    s = _get(tok, f"/shipments/{envio_id}")
    if s.get("logistic_type") == "self_service":
        zona = zona_flex(s.get("receiver_address") or {})
        if zona:
            costo = FLEX_TARIFA[zona]
        else:
            print("ML: envío Flex sin zona en la tabla, uso el costo de ML (shipment", envio_id, ")", file=sys.stderr)
    if costo is None:
        c = _get(tok, f"/shipments/{envio_id}/costs")
        yo = json.load(open(TOKEN))["user_id"]
        costo = sum(float(x.get("cost") or 0) for x in c.get("senders", []) if x.get("user_id") == yo)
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
    cache = {k: v for k, v in cache.items() if k.startswith("v2:")}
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
