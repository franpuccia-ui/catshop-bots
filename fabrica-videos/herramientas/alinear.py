#!/usr/bin/env python3
"""Alinea un texto conocido con su audio, sin transcribir (para voces generadas, p. ej. Kiara en Higgsfield).

Uso: python3 fabrica-videos/herramientas/alinear.py AUDIO "texto completo" [--max 3] [--desfase 0.2]
Imprime una lista JSON [[inicio, fin, "texto"], ...] lista para "subtitulos" en la receta.
Método: detecta los tramos con voz (silencedetect) y reparte las palabras en orden por su largo
dentro del tiempo con voz. Grupos de 1 a --max palabras; corta siempre en signos de puntuación.
"""
import json, re, subprocess, sys

def tramos_voz(audio, umbral="-32dB", minsil=0.15):
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", audio, "-af", f"silencedetect=n={umbral}:d={minsil}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", out).groups()[2]) + 60 * float(re.search(r"Duration: (\d+):(\d+)", out).group(2))
    sil = [(float(a), float(b)) for a, b in zip(re.findall(r"silence_start: ([\d.]+)", out), re.findall(r"silence_end: ([\d.]+)", out))]
    voz, t = [], 0.0
    for a, b in sil:
        if a > t + 0.05:
            voz.append((t, a))
        t = b
    if dur > t + 0.05:
        voz.append((t, dur))
    return voz

def alinear(audio, texto, maxp=3, desfase=0.0):
    voz = tramos_voz(audio)
    palabras = texto.split()
    pesos = [len(re.sub(r"\W", "", p)) + 2 for p in palabras]
    total_voz = sum(b - a for a, b in voz)
    escala = total_voz / sum(pesos)
    # recorrer el tiempo con voz asignando cada palabra
    tiempos, i, pos = [], 0, voz[0][0]
    for w in pesos:
        d = w * escala
        ini = pos
        while d > 1e-6:
            a, b = voz[i]
            disp = b - pos
            if d <= disp:
                pos += d; d = 0
            else:
                d -= disp; i = min(i + 1, len(voz) - 1); pos = voz[i][0] if d > 0 else b
        tiempos.append((ini, pos))
    # grupos de hasta maxp palabras; no terminar un grupo en una palabra "de enlace" (el, la, y, no, sin…)
    enlace = {"el", "la", "los", "las", "lo", "y", "o", "no", "en", "se", "de", "del", "que", "con", "sin", "una", "un", "al", "a", "por", "para", "tu", "mi", "es"}
    grupos, cur = [], []
    for k, p in enumerate(palabras):
        cur.append(k)
        fin_frase = bool(re.search(r"[.,:;?!]$", p))
        if fin_frase or len(cur) >= maxp:
            if not fin_frase and len(cur) > 1 and palabras[cur[-1]].lower() in enlace:
                grupos.append(cur[:-1]); cur = [cur[-1]]
            else:
                grupos.append(cur); cur = []
    if cur:
        grupos.append(cur)
    subs = []
    for g in grupos:
        s, e = tiempos[g[0]][0] + desfase, tiempos[g[-1]][1] + desfase
        txt = " ".join(palabras[k] for k in g).lower().rstrip(".,:;")
        subs.append([round(s, 2), round(e, 2), txt])
    for j in range(len(subs) - 1):            # sin huecos cortos entre subtítulos
        if subs[j + 1][0] - subs[j][1] < 0.25:
            subs[j][1] = round(subs[j + 1][0] - 0.02, 2)
    return subs

if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    maxp = int(a[a.index("--max") + 1]) if "--max" in a else 3
    des = float(a[a.index("--desfase") + 1]) if "--desfase" in a else 0.0
    print(json.dumps(alinear(a[0], a[1], maxp, des), ensure_ascii=False))
