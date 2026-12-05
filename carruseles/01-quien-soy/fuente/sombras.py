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
# ---- orilla nítida a resolución completa ----
# la IA da la silueta a 1024 px; aquí se recalcula la orilla con la foto original:
# en una franja angosta alrededor del contorno, cada píxel se compara con el color
# del fondo y el del modelo que tiene al lado (matting por proyección).
def mezcla(img, w, r):
    w = w.astype(np.float32); d = np.maximum(borroso(w, r), 1e-4)
    return np.dstack([borroso(img[..., c] * w, r) / d for c in range(3)])
duro = m > 0.5
def morf(x, k, f): return np.asarray(Image.fromarray(x.astype(np.uint8) * 255).filter(f(k))) > 0
franja = morf(duro, 9, ImageFilter.MaxFilter) & ~morf(duro, 9, ImageFilter.MinFilter)
dentro = morf(duro, 9, ImageFilter.MinFilter); fuera = ~morf(duro, 9, ImageFilter.MaxFilter)
B = mezcla(im, fuera, 12); F = mezcla(im, dentro, 12)
v = F - B; n2 = (v ** 2).sum(2)
t = ((im - B) * v).sum(2) / np.maximum(n2, 1)
t = np.clip((t - 0.5) * 1.25 + 0.5, 0, 1)
contraste = np.clip((np.sqrt(n2) - 25) / 30, 0, 1)                    # poco contraste: se usa la silueta de la IA
mi = np.clip((m - 0.5) * 3 + 0.5, 0, 1)
al = np.where(franja, contraste * t + (1 - contraste) * mi, duro.astype(np.float32))
al = np.where(m < 0.02, 0, al)
# color limpio en la orilla (sin el blanco de la pared pegado)
aa = np.maximum(al, 0.05)[..., None]
fg = np.where(((al > 0) & (al < 1))[..., None], np.clip((im - (1 - aa) * B) / aa, 0, 255), im)
# ---- cajón: quitar manchas grises y pedacitos de pared ----
caja = np.zeros(duro.shape, bool)
R, G, Bc = im[..., 0], im[..., 1], im[..., 2]
tan = (R - Bc > 45) & (R - G > 18) & (lum > 110) & duro
if tan.sum() > 5000:
    fil = tan.sum(1); col = tan.sum(0)
    # el cajón: filas casi todas de color madera (la persona nunca llena una fila así); el tramo más largo
    mf = duro.sum(1); ok = (fil > 0.85 * mf) & (fil > 150)
    tramos, ini, ult = [], None, None
    for y in np.where(ok)[0]:
        if ini is None or y - ult > 25: tramos.append([y, y]) if ini is None or True else None; ini = y
        tramos[-1][1] = y; ult = y
    y0, y1 = max(tramos, key=lambda t: t[1] - t[0])
    col = tan[y0:y1 + 1].sum(0); fx = np.where(col > 0.5 * col.max())[0]; x0, x1 = fx.min(), fx.max(); h = y1 - y0
    # incluir el borde superior del cajón (canto más oscuro), sin subir a la persona
    while y0 > 0 and tan[y0 - 1, x0:x1].mean() > 0.5: y0 -= 1
    h = y1 - y0
    caja = np.zeros_like(duro); caja[y0:y1 + 1, x0:x1 + 1] = True
    nrm = im / np.maximum(lum, 1)[..., None]
    ct = np.median(nrm[tan & caja], axis=0); vt = ct - 1
    vv = nrm - 1; sp = (vv * vt).sum(2) / (vt ** 2).sum()
    res = np.sqrt(((vv - sp[..., None] * vt) ** 2).sum(2)) / np.sqrt((vt ** 2).sum())
    abajo = np.arange(H)[:, None] > y0 + 0.3 * h                 # parte baja del cajón: ahí solo hay madera
    gris = caja & (lum > 60) & (abajo | ((res < 0.45) & (sp < 1.25)))   # toda la madera, menos piel y tenis
    adentro = np.zeros_like(duro); adentro[y0 + 3:y1 - 2, x0 + 3:x1 - 2] = True
    al = np.maximum(al, (adentro & abajo).astype(np.float32))      # sin huecos en la madera
    w = borroso(gris.astype(np.float32), 3) * gris
    nuevo = ct[None, None] * lum[..., None]
    L = lum; Lb = borroso(L, 45); med = np.median(L[tan & caja])
    lowt = np.clip((np.arange(H)[:, None] - (y0 + 0.04 * h)) / (0.06 * h), 0, 1)   # parejo en toda la cara del cajón
    Lf = L + (med - Lb) * 0.5 * lowt
    nuevo = ct[None, None] * Lf[..., None]
    fg = fg * (1 - w[..., None]) + nuevo * w[..., None]
    # pared clara metida en la parte de arriba del cajón
    croma = im.max(2) - im.min(2)
    zona = np.zeros_like(duro); zona[max(0, y0 - 40):int(y0 + 0.2 * h), x0:x1 + 1] = True
    pared = (croma < 22) & (lum > 185) & zona
    pared = morf(pared, 3, ImageFilter.MaxFilter)
    al = np.where(pared & ~morf(tan, 3, ImageFilter.MaxFilter), 0, al)
    print('cajón', (x0, y0, x1, y1), 'gris corregido', int(gris.sum()))
m = al
# sin línea oscura pegada al contorno (restos de la orilla vieja): la sombra empieza unos píxeles afuera
cajaz = morf(caja, 25, ImageFilter.MaxFilter)                      # junto al cajón la sombra sí lo toca
cerca = borroso((morf((al > 0.5) & ~cajaz, 11, ImageFilter.MaxFilter) & ~cajaz).astype(np.float32), 3)
osc = osc * (1 - cerca)
a_sh = np.clip(osc / (1 - K), 0, 1) * (1 - m)               # nunca encima de la persona
capa = np.zeros((H, W, 4), np.uint8); capa[..., :3] = (ARENA * K).astype(np.uint8); capa[..., 3] = (a_sh * 255).astype(np.uint8)
lienzo = Image.fromarray(capa, 'RGBA')
lienzo.alpha_composite(Image.fromarray(np.dstack([fg, al * 255]).clip(0, 255).astype(np.uint8), 'RGBA'))
al = np.asarray(lienzo)[..., 3]; ys, xs = np.where(al > 3)
bb = (0, 0)
lienzo = lienzo.crop((xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)); lienzo.save(sal)
print(sal, lienzo.size, "desfase_sujeto", bb[0] - xs.min(), bb[1] - ys.min())
