# Recorte nítido: PNG transparente con la silueta sin difuminar.
# El fondo de estudio se detecta por relleno desde los bordes (claro y sin color);
# las sombras cercanas se conservan como sombra translúcida, como en la foto.
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
def recortar(src, dst, umbral=175, cerrar=0):
    im = Image.open(src).convert('RGB'); a = np.asarray(im).astype(np.float32)
    lum = a.mean(2); chroma = a.max(2) - a.min(2)
    fondo_like = (lum > umbral) & (chroma < 14)
    # relleno desde los bordes sobre píxeles tipo fondo
    m = Image.fromarray(np.where(fondo_like, 128, 0).astype(np.uint8)).copy()
    W, H = m.size
    for x in range(0, W, 7):
        for y in (0, H-1):
            if m.getpixel((x, y)) == 128: ImageDraw.floodfill(m, (x, y), 255)
    for y in range(0, H, 7):
        for x in (0, W-1):
            if m.getpixel((x, y)) == 128: ImageDraw.floodfill(m, (x, y), 255)
    bg = np.asarray(m) == 255
    if cerrar:  # B/N: cierra el contorno y rellena huecos para no perder piel clara
        suj = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8))
        suj = suj.filter(ImageFilter.MaxFilter(cerrar)).filter(ImageFilter.MinFilter(cerrar)).copy()
        inv = Image.fromarray(np.where(np.asarray(suj) > 0, 0, 128).astype(np.uint8)).copy()
        for x in range(0, W, 7):
            for y in (0, H-1):
                if inv.getpixel((x, y)) == 128: ImageDraw.floodfill(inv, (x, y), 255)
        for y in range(0, H, 7):
            for x in (0, W-1):
                if inv.getpixel((x, y)) == 128: ImageDraw.floodfill(inv, (x, y), 255)
        bg = np.asarray(inv) == 255
    # huecos encerrados (entre brazo y cuerpo, entre piernas): fondo claro que no toca la orilla.
    # Solo zonas grandes (apertura 15 px) para no tocar reloj, lentes ni pulseras.
    hueco = fondo_like & ~bg
    hueco = np.asarray(Image.fromarray((hueco * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(15)).filter(ImageFilter.MaxFilter(17))) > 0
    bg = bg | (hueco & fondo_like)
    sujeto = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8))
    # cercanía al sujeto (para conservar solo sombras pegadas a él)
    cerca = np.asarray(sujeto.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(70))).astype(np.float32) / 255
    cerca = np.clip(cerca * 3, 0, 1)
    # oscuridad del fondo respecto al blanco de estudio local
    ref = np.percentile(lum[bg], 90)
    sombra = np.clip((ref - lum) / ref, 0, 1) * 1.15
    sombra = np.where(sombra < 0.04, 0, sombra)
    alpha = np.where(bg, sombra * cerca, 1.0)
    rgb = np.where(bg[..., None], np.array([27, 32, 19], np.float32), a)  # sombra en carbón
    out = np.dstack([rgb, alpha * 255]).astype(np.uint8)
    o = Image.fromarray(out, 'RGBA'); o = o.crop(o.getbbox()); o.save(dst); print(dst, o.size)
# uso: recortar.py origen destino [umbral] ...  [cierre]  (B/N: 175 31)
args = sys.argv[1:]; i = 0
while i < len(args):
    s, d = args[i], args[i+1]; i += 2
    u = 175
    c = 0
    if i < len(args) and args[i].isdigit(): u = int(args[i]); i += 1
    if i < len(args) and args[i].isdigit(): c = int(args[i]); i += 1
    recortar(s, d, u, c)
