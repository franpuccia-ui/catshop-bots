"""Infografías 1200x1200 con el estilo de las publicaciones (fondo celeste, Poppins, tarjetas).
Uso desde Python: infografia(salida, titulo1, titulo2, subtitulo, foto, items, numerado=False)"""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
F = os.path.join(os.path.dirname(__file__), "..", "..", "fabrica-videos", "fuentes")
def font(w, s): return ImageFont.truetype(os.path.join(F, f"Poppins-{w}.ttf"), s)
NAVY = (18, 33, 92); BLUE = (78, 124, 222); YEL = (255, 205, 60); CARD = (255, 255, 255); TXT = (70, 80, 110)

def fondo(S=1200):
    im = Image.new("RGB", (S, S), (236, 243, 255)); d = ImageDraw.Draw(im, "RGBA")
    d.ellipse((-260, -220, 420, 360), fill=(214, 228, 255, 255))
    d.ellipse((S - 360, S - 380, S + 260, S + 200), fill=(255, 236, 170, 255))
    d.ellipse((S - 300, -200, S + 200, 260), fill=(221, 232, 255, 255))
    for (x, y, r) in []:
        d.ellipse((x - r, y - r, x + r, y + r), outline=BLUE + (180,), width=4)
    return im

def wrap(d, text, f, w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=f) <= w: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def foto_redonda(foto, size, radio=48):
    im = Image.open(foto).convert("RGB")
    w, h = im.size; s = min(w, h); im = im.crop(((w - s) // 2, (h - s) // 2, (w + s) // 2, (h + s) // 2)).resize((size, size), Image.LANCZOS)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size, size), radio, fill=255)
    return im, m

def infografia(salida, t1, t2, sub, foto, items, numerado=False, pie="Menos pelos, más mimos."):
    S = 1200; im = fondo(S); d = ImageDraw.Draw(im, "RGBA")
    d.text((70, 55), t1, font=font("ExtraBold", 74), fill=NAVY)
    d.text((70, 140), t2, font=font("ExtraBold", 74), fill=BLUE)
    d.text((72, 240), sub, font=font("Medium", 34), fill=TXT)
    # foto
    sz = 520; ph, m = foto_redonda(foto, sz)
    sh = Image.new("RGBA", (sz + 60, sz + 60), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((30, 40, sz + 30, sz + 50), 48, fill=(40, 60, 120, 70))
    im.paste(sh.filter(ImageFilter.GaussianBlur(14)), (40, 315), sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle((62, 332, 62 + sz + 16, 332 + sz + 16), 56, fill=(255, 255, 255))
    im.paste(ph, (70, 340), m)
    # tarjetas
    x0, x1 = 640, 1140; n = len(items); top, bot = 330, 900; gap = 22
    ch = (bot - top - gap * (n - 1)) // n
    for k, (tit, txt) in enumerate(items):
        y = top + k * (ch + gap)
        d.rounded_rectangle((x0 + 4, y + 6, x1 + 4, y + ch + 6), 28, fill=(60, 80, 140, 35))
        d.rounded_rectangle((x0, y, x1, y + ch), 28, fill=CARD)
        cx, cy, r = x0 + 52, y + ch // 2, 32
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=BLUE if numerado else (232, 240, 255))
        lab = str(k + 1) if numerado else "✓"
        fl = font("ExtraBold", 34) if numerado else ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
        d.text((cx, cy), lab, font=fl, fill=(255, 255, 255) if numerado else BLUE, anchor="mm")
        ft, fx = font("Bold", 30), font("Regular", 23)
        tl = wrap(d, tit, ft, x1 - x0 - 130); xl = wrap(d, txt, fx, x1 - x0 - 130)
        hh = len(tl) * 36 + len(xl) * 30; yy = y + (ch - hh) // 2
        for l in tl: d.text((x0 + 105, yy), l, font=ft, fill=NAVY); yy += 36
        for l in xl: d.text((x0 + 105, yy), l, font=fx, fill=TXT); yy += 30
    # pie
    d.rounded_rectangle((70, 1000, 1130, 1120), 36, fill=(255, 255, 255))
    d.text((110, 1060), "CatShop", font=font("ExtraBold", 46), fill=NAVY, anchor="lm")
    d.text((1090, 1060), pie, font=font("SemiBold", 32), fill=BLUE, anchor="rm")
    im.save(salida, quality=94)
