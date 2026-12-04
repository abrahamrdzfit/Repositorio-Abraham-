# Recorte con IA (ISNet, modelo libre de rembg) usando onnxruntime.
# Uso: python3 recortar_ia.py modelo.onnx salida_dir foto1.jpg foto2.jpg ...
# Saca: <nombre>.png (transparente) y <nombre>-arena.png (fondo arena de la marca)
import sys, os, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter, ImageOps, ImageDraw
modelo, out = sys.argv[1], sys.argv[2]
ses = ort.InferenceSession(modelo, providers=['CPUExecutionProvider']); inp = ses.get_inputs()[0].name
ARENA = (237, 232, 222)

def rellenar_desde(mask_l, seeds, val=255):
    for sx, sy in seeds:
        if mask_l.getpixel((sx, sy)) == 128: ImageDraw.floodfill(mask_l, (sx, sy), val)
    return mask_l

def cajon(rgb, persona):
    # el cajón de madera: color tan (R-B alto), conectado debajo de la persona
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]; lum = rgb.mean(2)
    cand = ((R - B) > 45) & ((R - G) > 18) & (lum > 110) & ~persona
    H, W = cand.shape; k = 4
    c = Image.fromarray((cand * 255).astype(np.uint8)).resize((W // k, H // k), Image.NEAREST)
    c = c.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))   # limpia ruido
    cs = (np.asarray(c) > 0)
    p = np.asarray(Image.fromarray((persona * 255).astype(np.uint8)).resize((W // k, H // k), Image.NEAREST).filter(ImageFilter.MaxFilter(15))) > 0
    lab = Image.fromarray(np.where(cs, 128, 0).astype(np.uint8)).copy()
    mejor, mejor_n = None, 0
    ys, xs = np.where(cs & p)
    vistos = set()
    for y, x in zip(ys[::7], xs[::7]):
        if lab.getpixel((int(x), int(y))) != 128: continue
        ImageDraw.floodfill(lab, (int(x), int(y)), 200)
        comp = np.asarray(lab) == 200; n = comp.sum()
        if n > mejor_n: mejor, mejor_n = comp.copy(), n
        lab = Image.fromarray(np.where(comp, 1, np.asarray(lab)).astype(np.uint8)).copy()
    if mejor is None or mejor_n < 2000: return np.zeros(cand.shape, np.float32)
    # rectángulo robusto: el frente del cajón es una caja, bordes rectos y sin huecos
    filas = mejor.sum(1); cols = mejor.sum(0)
    fy = np.where(filas > 0.35 * filas.max())[0]; fx = np.where(cols > 0.35 * cols.max())[0]
    y0, y1, x0, x1 = fy.min(), fy.max(), fx.min(), fx.max()
    big = Image.new('L', (W, H), 0); ImageDraw.Draw(big).rectangle([x0 * k, y0 * k, (x1 + 1) * k - 1, (y1 + 1) * k - 1], fill=255)
    # la parte de arriba del cajón queda bajo la persona: sube el rectángulo hasta tocarla
    pm = persona[:, x0 * k:(x1 + 1) * k]
    col_bottom = [np.where(pm[:y0 * k + 40, j])[0] for j in range(pm.shape[1])]
    tops = [c.max() for c in col_bottom if len(c)]
    if tops:
        ytop = int(np.percentile(tops, 50))
        if 0 < y0 * k - ytop < 120:
            ext = Image.new('L', (W, H), 0); ImageDraw.Draw(ext).rectangle([x0 * k, ytop, (x1 + 1) * k - 1, y0 * k], fill=255)
            claro = (rgb.mean(2) > 200) & ((rgb.max(2) - rgb.min(2)) < 20)   # fondo blanco entre pies: no es cajón
            big = Image.fromarray(np.maximum(np.asarray(big), np.where(claro, 0, np.asarray(ext))).astype(np.uint8))
    return (np.asarray(big).astype(np.float32) / 255 > 0.5).astype(np.float32)
for f in sys.argv[3:]:
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB'); W, H = im.size
    x = np.asarray(im.resize((1024, 1024), Image.BILINEAR)).astype(np.float32) / 255.0
    x = (x - 0.5) / 1.0
    x = x.transpose(2, 0, 1)[None]
    p = ses.run(None, {inp: x})[0][0, 0]
    p = (p - p.min()) / (p.max() - p.min() + 1e-8)
    m = Image.fromarray((p * 255).astype(np.uint8)).resize((W, H), Image.LANCZOS)
    a = np.asarray(m).astype(np.float32) / 255
    a = np.clip((a - 0.35) / 0.3, 0, 1)            # orilla firme, sin halo difuminado
    rgb = np.asarray(im).astype(np.float32)
    # quita pedazos grandes de tela gris azulada que el modelo haya dejado
    R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    croma = rgb.max(2) - rgb.min(2); lm = rgb.mean(2)
    tela = ((B - G) > 3) & (croma < 18) & (lm > 70) & (lm < 215) & (a > 0)
    tela = np.asarray(Image.fromarray((tela * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(61)).filter(ImageFilter.MaxFilter(67))) > 0
    cerca = np.asarray(Image.fromarray((tela * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(41))) > 0
    suelta = ((B - G) >= 0) & (croma < 28) & (lm > 60)
    a = np.where(tela | (cerca & suelta), 0, a)
    # tiras de tela pegadas al fondo: se quitan solo si tocan la zona ya transparente
    tira = ((B - G) > 3) & (croma < 18) & (lm > 115) & (a > 0)
    mk = Image.fromarray(np.where((a == 0) | tira, 128, 0).astype(np.uint8)).copy()
    Hh, Ww = a.shape
    for xx in range(0, Ww, 9):
        for yy in (0, Hh - 1):
            if mk.getpixel((xx, yy)) == 128: ImageDraw.floodfill(mk, (xx, yy), 255)
    for yy in range(0, Hh, 9):
        for xx in (0, Ww - 1):
            if mk.getpixel((xx, yy)) == 128: ImageDraw.floodfill(mk, (xx, yy), 255)
    a = np.where((np.asarray(mk) == 255) & tira, 0, a)
    caja = cajon(rgb, a > 0.5)
    a = np.maximum(a, caja)
    if caja.any():  # nada por debajo del cajón (sombras o el piso)
        yb = np.where(caja.any(1))[0].max(); a[yb + 1:] = 0
    # quita el gris del fondo que queda en las orillas semitransparentes
    bg = np.asarray(im.filter(ImageFilter.BoxBlur(25))).astype(np.float32)
    edge = (a > 0.02) & (a < 0.98)
    aa = np.maximum(a, 1e-3)[..., None]
    fg = np.where(edge[..., None], np.clip((rgb - (1 - aa) * bg) / aa, 0, 255), rgb)
    rgba = np.dstack([fg, a * 255]).astype(np.uint8)
    if os.environ.get('MASCARA'): Image.fromarray((a * 255).astype(np.uint8)).save(os.path.join(out, os.path.splitext(os.path.basename(f))[0] + '-mascara.png'))
    o = Image.fromarray(rgba, 'RGBA'); o = o.crop(o.getbbox())
    n = os.path.splitext(os.path.basename(f))[0]
    o.save(os.path.join(out, n + '.png'))
    fondo = Image.new('RGB', (o.width + 160, o.height + 160), ARENA); fondo.paste(o, (80, 80), o)
    fondo.save(os.path.join(out, n + '-arena.png')); print(n, o.size)
