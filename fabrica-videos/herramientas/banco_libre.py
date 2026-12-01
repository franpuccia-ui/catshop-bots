#!/usr/bin/env python3
"""Banco libre de la fábrica: busca y baja videos de Pixabay (licencia libre, uso comercial sin crédito).

Uso:
    python3 fabrica-videos/herramientas/banco_libre.py buscar "cat sofa" [--n 10]
    python3 fabrica-videos/herramientas/banco_libre.py bajar ID [ID ...]

La clave va en la variable de entorno PIXABAY_API_KEY (se carga en la configuración del entorno de
Claude Code, NUNCA en el repo). Los videos quedan en fabrica-videos/banco-libre/ (fuera de git).
Buscá en inglés: hay muchos más resultados. Revisá cada clip antes de usarlo: sin marcas ni logos
visibles y sin personas reconocibles en situaciones raras.
"""
import json, os, sys, urllib.parse, urllib.request

API = "https://pixabay.com/api/videos/"
UA = {"User-Agent": "catshop-fabrica/1.0"}  # sin esto Pixabay devuelve 403
DESTINO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "banco-libre")


def clave():
    k = os.environ.get("PIXABAY_API_KEY", "").strip()
    if not k:
        sys.exit("Falta PIXABAY_API_KEY en el entorno (configuración del entorno de Claude Code).")
    return k


def pedir(params):
    params = dict(params, key=clave())
    with urllib.request.urlopen(urllib.request.Request(API + "?" + urllib.parse.urlencode(params), headers=UA), timeout=30) as r:
        return json.load(r)


def mejor_archivo(hit):
    # Preferimos el archivo más grande que no pase de 1920 de lado (alcanza para 720x1280).
    vids = [v for v in hit["videos"].values() if v.get("url")]
    vids.sort(key=lambda v: v["width"] * v["height"], reverse=True)
    for v in vids:
        if max(v["width"], v["height"]) <= 1920:
            return v
    return vids[-1]


def buscar(q, n=10):
    data = pedir({"q": q, "per_page": max(3, min(n, 200)), "safesearch": "true"})
    print(f'{data.get("totalHits", 0)} resultados para "{q}"')
    for h in data.get("hits", [])[:n]:
        v = mejor_archivo(h)
        orient = "vertical" if v["height"] > v["width"] else "horizontal"
        print(f'{h["id"]:>10}  {h["duration"]:>3}s  {v["width"]}x{v["height"]} {orient:<10}  {h["tags"]}  {h["pageURL"]}')


def bajar(ids):
    os.makedirs(DESTINO, exist_ok=True)
    for i in ids:
        data = pedir({"id": i})
        if not data.get("hits"):
            print(f"{i}: no encontrado"); continue
        h = data["hits"][0]
        v = mejor_archivo(h)
        ruta = os.path.join(DESTINO, f"pixabay-{i}.mp4")
        with urllib.request.urlopen(urllib.request.Request(v["url"], headers=UA), timeout=120) as r, open(ruta, "wb") as f:
            f.write(r.read())
        print(f'{i}: {os.path.relpath(ruta)}  ({h["duration"]}s, {v["width"]}x{v["height"]}, {h["tags"]})')


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "buscar":
        n = int(a[a.index("--n") + 1]) if "--n" in a else 10
        buscar(a[1], n)
    elif len(a) >= 2 and a[0] == "bajar":
        bajar(a[1:])
    else:
        print(__doc__)
