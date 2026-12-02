#!/usr/bin/env python3
"""Ingresa clips nuevos del dueño a la carpeta permanente fabrica-videos/clips/.

Uso:
    python3 fabrica-videos/herramientas/ingresar.py ARCHIVO [ARCHIVO ...] [--desc "pasada-sillon"] [--origen "dueño"]

Para cada archivo:
  1. Lo comprime a un tamaño de trabajo (lado mayor 1280, H.264 CRF 26, audio AAC 96k) para que
     entre en git sin inflar el repo (~1-4 MB por clip). El original no se guarda.
  2. Lo nombra clip-NNN-desc.mp4 (numeración correlativa, nunca se reutiliza un número).
  3. Arma una hoja de contacto (6 cuadros) en el scratchpad para mirarlo y describirlo.
  4. Agrega una fila a BANCO.md con "DESCRIBIR" para completar después de mirarlo.
Después: completar la fila de BANCO.md, commit y push.
"""
import json, os, re, subprocess, sys, tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIPS = os.path.join(BASE, "clips")
BANCO = os.path.join(BASE, "BANCO.md")


def duracion(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "json", ruta],
                         capture_output=True, text=True, check=True).stdout
    return float(json.loads(out)["format"]["duration"])


def tiene_audio(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                          "-of", "csv=p=0", ruta], capture_output=True, text=True).stdout
    return bool(out.strip())


def siguiente_numero():
    nums = [int(m.group(1)) for f in os.listdir(CLIPS) if (m := re.match(r"clip-(\d+)", f))]
    return max(nums, default=0) + 1


def hoja_contacto(ruta, dur, destino):
    t = [dur * k / 7 for k in range(1, 7)]
    tmp = tempfile.mkdtemp()
    for i, s in enumerate(t):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.2f}", "-i", ruta, "-frames:v", "1",
                        "-vf", "scale=-2:400", os.path.join(tmp, f"{i}.png")], check=True)
    entradas = sum((["-i", os.path.join(tmp, f"{i}.png")] for i in range(6)), [])
    subprocess.run(["ffmpeg", "-v", "error", "-y", *entradas, "-filter_complex", "hstack=inputs=6", destino], check=True)


def ingresar(archivo, desc, origen):
    os.makedirs(CLIPS, exist_ok=True)
    n = siguiente_numero()
    slug = re.sub(r"[^a-z0-9]+", "-", desc.lower()).strip("-") or "sin-desc"
    nombre = f"clip-{n:03d}-{slug}.mp4"
    salida = os.path.join(CLIPS, nombre)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", archivo,
           "-vf", "scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))',fps=30",
           "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-pix_fmt", "yuv420p", "-movflags", "+faststart"]
    cmd += ["-c:a", "aac", "-b:a", "96k"] if tiene_audio(archivo) else ["-an"]
    subprocess.run(cmd + [salida], check=True)
    dur = duracion(salida)
    scratch = os.environ.get("FABRICA_SCRATCH", tempfile.gettempdir())
    hoja = os.path.join(scratch, nombre.replace(".mp4", "-hoja.png"))
    hoja_contacto(salida, dur, hoja)
    with open(BANCO, "a") as f:
        f.write(f"| clips/{nombre} ({origen}) | {dur:.1f} s | DESCRIBIR | DESCRIBIR | |\n")
    print(f"{nombre}  {dur:.1f}s  {os.path.getsize(salida)/1e6:.1f} MB  hoja: {hoja}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__); sys.exit()
    def opt(k, d):
        if k in a:
            i = a.index(k); v = a[i + 1]; del a[i:i + 2]; return v
        return d
    desc, origen = opt("--desc", ""), opt("--origen", "dueño")
    for arch in a:
        ingresar(arch, desc or os.path.splitext(os.path.basename(arch))[0], origen)
