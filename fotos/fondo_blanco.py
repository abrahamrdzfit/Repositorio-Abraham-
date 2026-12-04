# Coloca cada recorte sobre un fondo blanco de estudio, lienzo 4:5 (2160×2700).
# Fondo: blanco con caída de luz muy suave; sombra de contacto bajo el cajón y sombra
# proyectada tenue hacia atrás (solo en el piso/fondo, la persona queda nítida).
import glob, os, numpy as np
from PIL import Image, ImageFilter
W, H = 2160, 2700
def fondo():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W * .5) / W) ** 2 + ((y - H * .42) / H) ** 2)
    v = 252 - 22 * np.clip(r / .75, 0, 1) ** 2          # centro casi blanco, orillas apenas gris
    piso = np.clip((y - H * .80) / (H * .2), 0, 1)        # ligero cambio de tono en el piso
    v = v - 6 * piso
    return np.dstack([v, v, v - 1]).clip(0, 255)
BG = fondo()
for f in sorted(glob.glob('recortes/IMG_*.png')):
    if f.endswith('-arena.png'): continue
    s = Image.open(f)
    # escala: que quepa con márgenes; base del cajón al 90% del alto
    esc = min((W * .86) / s.width, (H * .80) / s.height)
    s = s.resize((round(s.width * esc), round(s.height * esc)), Image.LANCZOS)
    x0 = (W - s.width) // 2; y0 = int(H * .90) - s.height
    lienzo = BG.copy()
    al = np.zeros((H, W), np.float32); al[y0:y0 + s.height, x0:x0 + s.width] = np.asarray(s)[..., 3] / 255
    # sombra proyectada: silueta inclinada hacia la derecha (como en las fotos de estudio), muy difusa y tenue
    sh = Image.fromarray((al * 255).astype(np.uint8)).transform((W, H), Image.AFFINE, (1, 0.14, -0.14 * (y0 + s.height) - 50, 0, 1, 10), Image.BILINEAR)
    sh = np.asarray(sh.filter(ImageFilter.GaussianBlur(60))).astype(np.float32) / 255 * .18
    # sombra de contacto: franja oscura y corta justo bajo la base
    base = np.zeros((H, W), np.float32); fila = al[y0 + s.height - 3]
    xs = np.where(fila > .5)[0]
    if len(xs):
        yb = y0 + s.height
        base[yb - 10:yb + 22, xs.min() - 10:xs.max() + 30] = 1
        base = np.asarray(Image.fromarray((base * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(14))).astype(np.float32) / 255 * .45
    som = np.clip(sh + base, 0, .6)[..., None]
    lienzo = lienzo * (1 - som) + np.array([60, 60, 62]) * som
    out = Image.fromarray(lienzo.astype(np.uint8))
    out.paste(s, (x0, y0), s)
    n = os.path.basename(f)[:-4]; out.save(f'estudio/{n}-estudio.jpg', quality=95, subsampling=0); print(n)
