# Retoques puntuales sobre los recortes (zonas que la IA dejó con tela del fondo).
# Uso: python3 retoque.py   (edita recortes/*.png y regenera *-arena.png)
import numpy as np
from PIL import Image
ARENA = (237, 232, 222)
# nombre: lista de (x_desde_derecha, y_desde, y_hasta, lum_min) — se borra la tela gris; se conservan piel y playera negra
ZONAS = {'IMG_3714': [(150, 600, None, 70)]}
for n, zonas in ZONAS.items():
    im = Image.open(f'recortes/{n}.png'); a = np.asarray(im).copy(); H, W = a.shape[:2]
    c = a[..., :3].astype(int); lum = c.mean(2)
    piel = (c[..., 0] - c[..., 2]) > 22   # piel y madera: rojizas; la tela es gris azulada
    for dx, y0, y1, lmin in zonas:
        y1 = y1 or H; sl = (slice(y0, y1), slice(W - dx, W))
        borrar = (lum[sl] > lmin) & ~piel[sl]
        a[sl][..., 3] = np.where(borrar, 0, a[sl][..., 3])
    o = Image.fromarray(a, 'RGBA'); o.save(f'recortes/{n}.png')
    f = Image.new('RGB', (o.width + 160, o.height + 160), ARENA); f.paste(o, (80, 80), o); f.save(f'recortes/{n}-arena.png'); print('retocado', n)

# IMG_3714: tela gris a la derecha de la esquina del cajón (x > borde del cajón, entre la short y el cajón)
im = Image.open('recortes/IMG_3714.png'); a = np.asarray(im).copy(); H, W = a.shape[:2]
c = a[..., :3].astype(int); croma = c.max(2) - c.min(2)
base = np.where(a[H - 5, :, 3] > 200)[0]; xb = base.max()
yy, xx = np.mgrid[0:H, 0:W]
gris = (croma < 16) & ((c[..., 2] - c[..., 1]) > 2)
zona = (xx > xb) & (yy > H - 560) & (yy < H - 400)
a[..., 3] = np.where(zona & gris, 0, a[..., 3])
madera = (c[:, xb - 10, 0] - c[:, xb - 10, 2]) > 45
ytop = int(np.where(madera[H // 2:])[0].min() + H // 2) if madera[H // 2:].any() else H
filas_caja = np.where(madera)[0]; ytop = int(filas_caja[filas_caja > H - 700].min()) if (filas_caja > H - 700).any() else H
a[ytop + 15:, xb + 2:, 3] = 0          # a la derecha del cajón, debajo de su borde: solo fondo
Image.fromarray(a, 'RGBA').save('recortes/IMG_3714.png')

# Paso final para todos: conserva solo la figura principal (persona + cajón) y quita restos sueltos
import glob
from PIL import ImageDraw
for f in sorted(glob.glob('recortes/*.png')):
    if f.endswith('-arena.png'): continue
    im = Image.open(f); a = np.asarray(im).copy(); H, W = a.shape[:2]
    m = Image.fromarray(np.where(a[..., 3] > 0, 128, 0).astype(np.uint8)).copy()
    ys, xs = np.where(a[..., 3] > 200)
    i = np.argmin((ys - H * 0.5) ** 2 + (xs - W * 0.5) ** 2)
    ImageDraw.floodfill(m, (int(xs[i]), int(ys[i])), 255)
    sueltos = (np.asarray(m) == 128)
    if sueltos.any():
        a[..., 3] = np.where(sueltos, 0, a[..., 3])
        o = Image.fromarray(a, 'RGBA'); o = o.crop(o.getbbox()); o.save(f)
        fo = Image.new('RGB', (o.width + 160, o.height + 160), ARENA); fo.paste(o, (80, 80), o); fo.save(f.replace('.png', '-arena.png'))
        print('limpio', f, int(sueltos.sum()), 'px sueltos')
