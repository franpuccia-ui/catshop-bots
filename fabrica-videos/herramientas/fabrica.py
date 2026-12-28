#!/usr/bin/env python3
"""Fábrica de videos Cat Shop — arma un anuncio a partir de una "receta" JSON.

Hace todo el pipeline con el estilo de la marca (ver fabrica-videos/ESTILO.md):
  1. Recorta y une los clips (todo a 720x1280, 30 fps).
  2. Limpia la voz en off (tramos buenos, sin errores), la normaliza y la sincroniza.
  3. Transcribe la voz con ElevenLabs (palabra por palabra) y genera subtítulos minimalistas.
  4. Agrega el gancho (primeros segundos, tipografía distinta) y la placa final con el logo.

Uso:
    python3 fabrica-videos/herramientas/fabrica.py transcribir AUDIO        # muestra palabras con tiempos (para elegir tramos)
    python3 fabrica-videos/herramientas/fabrica.py armar RECETA.json        # genera el video en fabrica-videos/salidas/

Receta de ejemplo: fabrica-videos/herramientas/receta-ejemplo.json

La clave de ElevenLabs la inyecta el proxy del entorno (api.elevenlabs.io); no va en el código.
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import uuid

HERE = os.path.dirname(os.path.abspath(__file__))
FAB = os.path.dirname(HERE)
FUENTES = os.path.join(FAB, "fuentes")
SALIDAS = os.path.join(FAB, "salidas")
CACHE = os.path.join(SALIDAS, ".cache")
PLACA = os.path.join(FAB, "placa-final.png")
W, H, FPS = 720, 1280, 30

ESTILOS = {
    # Subtítulos minimalistas (Poppins Medium blanca). "plano" = sombra suave; "caja" = fondo azul #1F3A5F semitransparente.
    "plano": "Style: Txt,Poppins Medium,46,&H00FFFFFF,&H00FFFFFF,&H96000000,&H96000000,0,0,0,0,100,100,0,0,1,0,2,5,60,60,0,1",
    "caja": "Style: Txt,Poppins Medium,46,&H00FFFFFF,&H00FFFFFF,&H5A5F3A1F,&H96000000,0,0,0,0,100,100,0,0,3,10,0,5,60,60,0,1",
    # 02/12: el dueño pidió subtítulos chicos, al centro un poco abajo, sin bloques. Estos son los preferidos.
    "mini": "Style: Txt,Poppins Medium,38,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,0,0,0,100,100,0,0,1,1.2,1.5,5,70,70,0,1",
    "mini-inter": "Style: Txt,Inter Medium,38,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,0,0,0,100,100,0,0,1,1.2,1.5,5,70,70,0,1",
    # 28/12: estilo de la referencia del dueño: Montserrat SemiBold chica, 1-3 palabras, al 75% de la altura (y≈960)
    "ref": "Style: Txt,Montserrat SemiBold,30,&H00FFFFFF,&H00FFFFFF,&H78000000,&H8C000000,0,0,0,0,100,100,0,0,1,0.8,1.2,5,60,60,0,1",
    "mini-semibold": "Style: Txt,Poppins SemiBold,36,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,0,0,0,100,100,0.5,0,1,1.2,1.5,5,70,70,0,1",
}
GANCHOS = {
    # Tipografías para el gancho (rotar entre tandas y anotar cuál funciona).
    "inter-black-italica": "Style: Hook,Inter Display Black,62,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,1,0,0,100,100,0,0,1,0,3,8,60,60,230,1",
    "poppins-extrabold": "Style: Hook,Poppins ExtraBold,58,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,0,3,8,60,60,230,1",
    "poppins-caja-azul": "Style: Hook,Poppins SemiBold,50,&H00FFFFFF,&H00FFFFFF,&H005F3A1F,&H005F3A1F,0,0,0,0,100,100,0,0,3,14,0,8,60,60,230,1",
    "inter-light-grande": "Style: Hook,Inter Display Medium,64,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,-1,0,1,0,3,8,60,60,230,1",
    # 02/12 minimalistas (se ubican con "altura" en el centro, no arriba: arriba va el cartel)
    "inter-light": "Style: Hook,Inter Display Light,52,&H00FFFFFF,&H00FFFFFF,&H50000000,&H70000000,0,0,0,0,100,100,0,0,1,1.6,2.5,5,60,60,0,1",
    "inter-semibold": "Style: Hook,Inter Display SemiBold,50,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,0,0,0,100,100,-0.5,0,1,1,2,5,60,60,0,1",
    "poppins-semibold": "Style: Hook,Poppins SemiBold,48,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,0,0,0,100,100,0,0,1,1,2,5,60,60,0,1",
    "serif-italica": "Style: Hook,Caladea,56,&H00FFFFFF,&H00FFFFFF,&H64000000,&H82000000,0,1,0,0,100,100,0,0,1,1,2,5,60,60,0,1",
}

# Cartel fijo arriba, dentro de la zona segura de Reels (debajo del 14 % superior). Colores de marca, chico y prolijo.
CARTELES = {
    "celeste": {"fondo": (220, 230, 242, 235), "texto": (31, 58, 95, 255)},
    "azul": {"fondo": (79, 124, 172, 235), "texto": (255, 255, 255, 255)},
    "blanco": {"fondo": (255, 255, 255, 225), "texto": (31, 58, 95, 255)},
    "azul-oscuro": {"fondo": (31, 58, 95, 215), "texto": (255, 255, 255, 255)},
    "linea": {"fondo": None, "texto": (255, 255, 255, 255)},
}


EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def emoji_img(emoji, alto):
    """Emoji a color (Noto Color Emoji solo se dibuja a 109 px; después se escala)."""
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype(EMOJI_FONT, 109)
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), emoji, font=f, embedded_color=True)
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def cartel_png(texto, estilo, destino, tam=24, y=290, emoji=None):
    """PNG 720x1280 transparente con una píldora redondeada arriba. Si lleva emoji, va pegado a la derecha
    (apenas montado sobre el borde) y el conjunto píldora + emoji queda centrado en pantalla."""
    from PIL import Image, ImageDraw, ImageFont
    c = CARTELES[estilo]
    font = ImageFont.truetype(os.path.join(FUENTES, "Poppins-SemiBold.ttf"), tam)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = d.textbbox((0, 0), texto, font=font)
    tw, th = x1 - x0, y1 - y0
    px, py = int(tam * 0.9), int(tam * 0.5)
    pw, ph = tw + 2 * px, th + 2 * py
    e = emoji_img(emoji, int(ph * 0.95)) if emoji else None
    sobra = int(e.width * 0.75) if e else 0          # lo que el emoji sobresale a la derecha
    bx0 = (W - (pw + sobra)) // 2
    by0 = y - ph // 2
    bx1, by1 = bx0 + pw, by0 + ph
    tx, ty = bx0 + px - x0, by0 + py - y0
    if c["fondo"]:
        d.rounded_rectangle([bx0, by0, bx1, by1], radius=min(ph // 2, int(tam * 0.9)), fill=c["fondo"])
    else:
        sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sombra).text((tx + 1, ty + 2), texto, font=font, fill=(0, 0, 0, 110))
        img = Image.alpha_composite(img, sombra)
        d = ImageDraw.Draw(img)
        d.line([(bx0 + pw // 2 - tw // 4, by1 + 2), (bx0 + pw // 2 + tw // 4, by1 + 2)], fill=c["texto"], width=2)
    d.text((tx, ty), texto, font=font, fill=c["texto"], align="center")
    if e:
        img.alpha_composite(e, (bx1 - e.width // 4, by0 + (ph - e.height) // 2))
    img.save(destino)


def sh(*cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"Error en {' '.join(cmd[:3])}...:\n{r.stderr[-1500:]}")
    return r.stdout


def instalar_fuentes():
    dest = os.path.expanduser("~/.fonts")
    os.makedirs(dest, exist_ok=True)
    nuevas = False
    for f in os.listdir(FUENTES):
        if f.endswith(".ttf") and not os.path.exists(os.path.join(dest, f)):
            shutil.copy(os.path.join(FUENTES, f), dest)
            nuevas = True
    if nuevas:
        subprocess.run(["fc-cache", "-f"], capture_output=True)


def tiene_audio(path):
    return bool(sh("ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", path).strip())


def duracion(path):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path))


def transcribir(audio):
    """Transcribe con ElevenLabs Speech-to-Text (cacheado por hash del archivo)."""
    os.makedirs(CACHE, exist_ok=True)
    h = hashlib.sha1(open(audio, "rb").read()).hexdigest()[:16]
    cache = os.path.join(CACHE, f"stt-{h}.json")
    if os.path.exists(cache):
        return json.load(open(cache))
    mp3 = os.path.join(CACHE, f"stt-{h}.mp3")
    sh("ffmpeg", "-v", "error", "-y", "-i", audio, "-vn", "-ac", "1", "-c:a", "libmp3lame", "-q:a", "4", mp3)
    b = uuid.uuid4().hex
    partes = []
    for k, v in [("model_id", "scribe_v1"), ("language_code", "spa"), ("timestamps_granularity", "word")]:
        partes.append(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    partes.append(f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="voz.mp3"\r\nContent-Type: audio/mpeg\r\n\r\n'.encode()
                  + open(mp3, "rb").read() + b"\r\n")
    partes.append(f"--{b}--\r\n".encode())
    req = urllib.request.Request("https://api.elevenlabs.io/v1/speech-to-text", data=b"".join(partes), method="POST",
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}"})
    with urllib.request.urlopen(req, timeout=300) as r:
        d = json.load(r)
    json.dump(d, open(cache, "w"), ensure_ascii=False)
    return d


def ts(x):
    x = max(x, 0)
    return "%d:%02d:%05.2f" % (int(x // 3600), int(x % 3600 // 60), x % 60)


def armar_subtitulos(palabras, tramos, retraso, gap, desde, max_palabras=5):
    """Pasa las palabras de los tramos elegidos al tiempo del video y las agrupa en frases cortas."""
    keep, acum = [], 0.0
    for i, (a, b) in enumerate(tramos):
        for x in palabras:
            # entra si la palabra termina dentro del tramo (el STT a veces marca mal el inicio de la primera palabra)
            if x.get("type") != "word" or not (x["end"] > a + 0.05 and x["start"] < b - 0.05):
                continue
            s = max(x["start"], a) - a + acum + retraso
            e = min(x["end"], b) - a + acum + retraso
            t = x["text"].replace('"', "")
            keep.append((s, e, t))
        acum += (b - a) + gap
    grupos, cur = [], []
    for s, e, t in keep:
        cur.append((s, e, t))
        if t[-1:] in ".,?!:;" or len(cur) >= max_palabras:
            grupos.append(cur)
            cur = []
    if cur:
        grupos.append(cur)
    # no dejar una palabra sola en pantalla ("verdad", "tira"): se pega al grupo anterior si la frase seguía
    unidos = []
    for g in grupos:
        if unidos and len(g) == 1 and unidos[-1][-1][2][-1:] not in ".?!" and len(unidos[-1]) <= max_palabras:
            unidos[-1] = unidos[-1] + g
        else:
            unidos.append(g)
    grupos = unidos
    lineas = []
    for i, g in enumerate(grupos):
        s, e = g[0][0], g[-1][1] + 0.15
        if i + 1 < len(grupos):
            e = min(e + 0.25, grupos[i + 1][0][0] - 0.02)
        if e <= desde:
            continue
        s = max(s, desde)
        txt = re.sub(r"\s+", " ", " ".join(t for _, _, t in g)).lower().rstrip(".,;:")
        lineas.append((s, e, txt))
    fin_voz = keep[-1][1] if keep else 0
    return lineas, fin_voz


def armar(receta_path):
    instalar_fuentes()
    r = json.load(open(receta_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(receta_path))
    ruta = lambda p: p if os.path.isabs(p) else os.path.join(base, p)
    nombre = r["nombre"]
    os.makedirs(SALIDAS, exist_ok=True)
    tmp = os.path.join(CACHE, nombre)
    os.makedirs(tmp, exist_ok=True)

    # 1) Clips → video base 720x1280 + audio de fondo
    inputs, fv, fa = [], [], []
    for i, c in enumerate(r["clips"]):
        src = ruta(c["src"])
        inputs += ["-i", src]
        s, e = c.get("desde", 0), c.get("hasta", duracion(src))
        vel = c.get("velocidad", 1.0)
        # zoom > 1 recorta (p. ej. para sacar textos quemados del clip); foco_y 0 = arriba, 0.5 = centro, 1 = abajo; foco_x igual en horizontal (clips apaisados)
        z, fy, fx = c.get("zoom", 1.0), c.get("foco_y", 0.5), c.get("foco_x", 0.5)
        zw, zh = int(W * z) // 2 * 2, int(H * z) // 2 * 2
        fv.append(f"[{i}:v]trim={s}:{e},setpts=(PTS-STARTPTS)/{vel},scale={zw}:{zh}:force_original_aspect_ratio=increase,"
                  f"crop={W}:{H}:(iw-{W})*{fx}:(ih-{H})*{fy},setsar=1,fps={FPS}[v{i}]")
        if tiene_audio(src) and vel == 1.0:
            fa.append(f"[{i}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo[a{i}]")
        else:
            fa.append(f"anullsrc=r=44100:cl=stereo,atrim=0:{(e - s) / vel}[a{i}]")
    n = len(r["clips"])
    conc = "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[vb][ab]"
    base_mp4 = os.path.join(tmp, "base.mp4")
    sh("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fv + fa + [conc]), "-map", "[vb]", "-map", "[ab]",
       "-c:v", "libx264", "-crf", "18", "-preset", "fast", "-c:a", "aac", base_mp4)
    dur_video = duracion(base_mp4)

    # 2) Voz en off limpia
    voz = r.get("voz")
    lineas, fin_voz, voz_wav = [], 0.0, None
    gancho = r.get("gancho", {})
    desde_subs = gancho.get("hasta", 0.0) if gancho.get("texto") else 0.0
    if voz:
        src = ruta(voz["src"])
        tramos = voz.get("tramos") or [[0, duracion(src)]]
        retraso, gap = voz.get("retraso", 0.5), voz.get("pausa_entre_tramos", 0.3)
        f, parts = [], []
        for i, (a, b) in enumerate(tramos):
            f.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS[t{i}]")
            parts.append(f"[t{i}]")
            if i + 1 < len(tramos):
                f.append(f"anullsrc=r=44100:cl=mono,atrim=0:{gap}[g{i}]")
                parts.append(f"[g{i}]")
        f.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1,highpass=f=80,"
                 "acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5:LRA=7[o]")
        voz_wav = os.path.join(tmp, "voz.wav")
        sh("ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex", ";".join(f), "-map", "[o]", "-ar", "44100", voz_wav)
        if r.get("subtitulos", "auto") == "auto":
            d = transcribir(src)
            lineas, fin_voz = armar_subtitulos(d.get("words", []), tramos, retraso, gap, desde_subs)
        else:
            fin_voz = retraso + sum(b - a for a, b in tramos) + gap * (len(tramos) - 1)
    if isinstance(r.get("subtitulos"), list):
        lineas = [tuple(x) for x in r["subtitulos"]]

    # 3) Duración final y placa
    placa_dur = r.get("placa_duracion", 3.3) if r.get("placa", True) else 0
    fin_contenido = max(fin_voz + 0.2, r.get("placa_desde", 0)) if voz else r.get("placa_desde", dur_video - placa_dur)
    total = round(fin_contenido + placa_dur, 2) if r.get("placa", True) else round(max(dur_video, fin_voz + 0.3), 2)

    # 4) Subtítulos .ass
    estilo = ESTILOS[r.get("estilo", "plano")]
    hook = GANCHOS[gancho.get("tipografia", "inter-black-italica")]
    ass = os.path.join(tmp, "subs.ass")
    ev = []
    if gancho.get("texto"):
        pos = f"\\an5\\pos(360,{gancho['altura']})" if gancho.get("altura") else ""
        ev.append(f"Dialogue: 1,{ts(0)},{ts(gancho.get('hasta', 3.0))},Hook,,0,0,0,,{{{pos}\\fad(100,200)}}{gancho['texto']}")
    for s, e, t in lineas:
        ev.append(f"Dialogue: 0,{ts(s)},{ts(e)},Txt,,0,0,0,,{{\\pos(360,{r.get('altura_subtitulos', 560)})\\fad(80,80)}}{t}")
    open(ass, "w", encoding="utf-8").write(
        f"[Script Info]\nScriptType: v4.00+\nPlayResX: {W}\nPlayResY: {H}\nWrapStyle: 0\n\n[V4+ Styles]\n"
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, "
        "StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
        f"{hook}\n{estilo}\n\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n"
        + "\n".join(ev) + "\n")

    # 5) Render final
    out = os.path.join(SALIDAS, f"{nombre}.mp4")
    pad = max(0.0, total - dur_video)
    inputs = ["-i", base_mp4]
    fc = [f"[0:v]tpad=stop_mode=clone:stop_duration={pad + 0.1},ass={ass}:fontsdir={FUENTES}[vs]"]
    vlast = "[vs]"
    if r.get("placa", True):
        inputs += ["-loop", "1", "-i", PLACA]
        fc.append(f"[1:v]format=rgba,fade=t=in:st={fin_contenido}:d=0.4:alpha=1[pl]")
        fc.append(f"{vlast}[pl]overlay=0:0:shortest=1:enable='gte(t,{fin_contenido})'[vo]")
        vlast = "[vo]"
    # Un cartel (gancho u oferta) o varios en secuencia ("carteles": formato POV/historia con textos que se van sucediendo)
    carteles = r.get("carteles") or ([r["cartel"]] if r.get("cartel") and r["cartel"].get("texto") else [])
    for j, cartel in enumerate(carteles):
        png = os.path.join(tmp, f"cartel{j}.png")
        cartel_png(cartel["texto"], cartel.get("estilo", "celeste"), png, cartel.get("tam", 24), cartel.get("altura", 290), cartel.get("emoji"))
        k = inputs.count("-i")
        inputs += ["-loop", "1", "-i", png]
        # 02/12: el gancho dura los primeros 3 s y se va con un fundido; un cartel de oferta puede quedar todo el video
        desde = cartel.get("desde", 0)
        hasta = cartel.get("hasta", 3.0 if cartel.get("tipo", "gancho") == "gancho" else fin_contenido)
        fc.append(f"[{k}:v]format=rgba,fade=t=in:st={desde}:d=0.25:alpha=1,"
                  f"fade=t=out:st={max(hasta - 0.3, 0)}:d=0.3:alpha=1[ct{j}]")
        fc.append(f"{vlast}[ct{j}]overlay=0:0:shortest=1:enable='between(t,{desde},{hasta})'[vc{j}]")
        vlast = f"[vc{j}]"
    # Audio: clip original (normalmente 0: la música de los clips puede tener derechos) + música propia bajita + voz
    vol = r.get("volumen_fondo", 0.0 if r.get("musica") else (0.12 if voz else 1.0))
    fc.append(f"[0:a]volume={vol},apad[bg]")
    mezcla = ["[bg]"]
    mus = r.get("musica")
    if mus:
        k = inputs.count("-i")
        inputs += ["-stream_loop", "-1", "-i", ruta(mus["src"])]
        fc.append(f"[{k}:a]atrim={mus.get('desde', 0)},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,"
                  f"loudnorm=I=-16,volume={mus.get('volumen', 0.2)},afade=t=in:d=0.5,afade=t=out:st={max(total - 1.2, 0)}:d=1.2[mu]")
        mezcla.append("[mu]")
    if voz_wav:
        k = inputs.count("-i")
        inputs += ["-i", voz_wav]
        ms = int(voz.get("retraso", 0.5) * 1000)
        fc.append(f"[{k}:a]adelay={ms}|{ms},aformat=channel_layouts=stereo[vz]")
        mezcla.append("[vz]")
    fc.append("".join(mezcla) + f"amix=inputs={len(mezcla)}:duration=first:normalize=0[a]" if len(mezcla) > 1 else "[bg]anull[a]")
    sh("ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", vlast, "-map", "[a]",
       "-t", str(total), "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
       "-movflags", "+faststart", out)

    # Subtítulos .srt para editar a mano si hace falta
    srt = os.path.join(SALIDAS, f"{nombre}.srt")
    def t2(x):
        return "%02d:%02d:%02d,%03d" % (x // 3600, x % 3600 // 60, int(x % 60), round((x % 1) * 1000))
    items = ([(0, gancho.get("hasta", 3.0), gancho["texto"])] if gancho.get("texto") else []) + list(lineas)
    open(srt, "w", encoding="utf-8").write("\n".join(f"{i}\n{t2(s)} --> {t2(e)}\n{t}\n" for i, (s, e, t) in enumerate(items, 1)))
    print(f"OK {out} ({total:.1f} s, {len(lineas)} subtítulos)")


if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[1] not in ("armar", "transcribir"):
        sys.exit(__doc__)
    if sys.argv[1] == "transcribir":
        d = transcribir(sys.argv[2])
        print(d.get("text", ""))
        print()
        print(" | ".join("%.2f %s" % (w["start"], w["text"]) for w in d.get("words", []) if w.get("type") == "word"))
    else:
        armar(sys.argv[2])
