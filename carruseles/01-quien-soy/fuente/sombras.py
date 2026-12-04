# Sombras naturales que siguen el tono del fondo de la marca.
# Toma la foto original, la máscara de la IA (persona + cajón) y el recorte nítido;
# mide cuánto oscurece cada zona del fondo respecto a la luz general de la pared
# (así el degradado de la pared no deja manchas) y lo convierte en una capa de sombra
# en tono arena oscuro, que se desvanece antes de las orillas de la foto.
# A la persona y al cajón no se les toca nada.
# Uso: python3 sombras.py original.png mascara.png recorte.png salida.png
import sys, numpy as np
from PIL import Image, ImageFilter
orig, masc, rec, sal = sys.argv[1:5]
ARENA = np.array([237, 232, 222], np.float32); K = 0.35        # tono de la sombra = arena × 0.35
im = np.asarray(Image.open(orig).convert('RGB')).astype(np.float32); H, W = im.shape[:2]
m = np.asarray(Image.open(masc)).astype(np.float32) / 255
lum = im.mean(2)
suj = Image.fromarray((m > 0.05).astype(np.uint8) * 255).filter(ImageFilter.MaxFilter(7))
bg = (np.asarray(suj) == 0).astype(np.float32)
def _caja(x, k, eje):
    p = k // 2; x = np.pad(x, [(p, p) if i == eje else (0, 0) for i in range(2)], mode='edge')
    c = np.cumsum(x, axis=eje, dtype=np.float64); c = np.concatenate([np.zeros_like(np.take(c, [0], axis=eje)), c], axis=eje)
    n = x.shape[eje] - 2 * p
    return ((np.take(c, range(k, k + n), axis=eje) - np.take(c, range(0, n), axis=eje)) / k).astype(np.float32)
def borroso(x, r):                                            # gaussiano aproximado (3 cajas)
    k = max(1, int(round(r * 1.73)) | 1); x = x.astype(np.float32)
    for _ in range(3): x = _caja(_caja(x, k, 0), k, 1)
    return x
def luz(w, r):
    return borroso(lum * w, r) / np.maximum(borroso(w, r), 1e-4)
il = luz(bg, 220)
w2 = bg * (lum > il * 0.93)                                  # sin las sombras, para estimar solo la luz de la pared
il = np.maximum(luz(w2, 220), 1)
osc = np.clip(1 - lum / il, 0, 1)
osc = borroso(osc, 2.5)                                      # quita el grano del JPG, no la forma
osc = np.clip((osc - 0.025) / 0.975, 0, 1)
# desvanecer antes de las orillas de la foto (sin recuadro)
yy, xx = np.mgrid[0:H, 0:W]; d = np.minimum.reduce([xx, yy, W - 1 - xx, H - 1 - yy]).astype(np.float32)
osc *= np.clip(d / 180, 0, 1) ** 1.5
a_sh = np.clip(osc / (1 - K), 0, 1) * (1 - m)               # nunca encima de la persona
capa = np.zeros((H, W, 4), np.uint8); capa[..., :3] = (ARENA * K).astype(np.uint8); capa[..., 3] = (a_sh * 255).astype(np.uint8)
lienzo = Image.fromarray(capa, 'RGBA')
r = Image.open(rec); bb = Image.fromarray((m * 255).astype(np.uint8)).getbbox()
lienzo.alpha_composite(r, (bb[0], bb[1]))
al = np.asarray(lienzo)[..., 3]; ys, xs = np.where(al > 3)
lienzo = lienzo.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); lienzo.save(sal)
print(sal, lienzo.size, "desfase_sujeto", bb[0] - xs.min(), bb[1] - ys.min())
