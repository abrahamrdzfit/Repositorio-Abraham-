# Agrega una sombra de contacto suave y uniforme bajo la base del cajón (solo piso, nunca sobre la persona).
# Uso: python3 sombra_base.py entrada.png salida.png
import sys, numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]); a = np.asarray(im)
H, W = a.shape[:2]; pad = 60
xs = np.where(a[H - 3, :, 3] > 200)[0]
out = Image.new('RGBA', (W + 2 * pad, H + pad), (0, 0, 0, 0))
if len(xs) > W * 0.2:   # hay cajón en la base
    m = Image.new('L', out.size, 0); mm = np.zeros((H + pad, W + 2 * pad), np.uint8)
    mm[H - 8:H + 14, xs.min() + pad - 6:xs.max() + pad + 24] = 255
    m = Image.fromarray(mm).filter(ImageFilter.GaussianBlur(12))
    sh = np.zeros((H + pad, W + 2 * pad, 4), np.uint8); sh[..., :3] = (27, 32, 19)
    sh[..., 3] = (np.asarray(m).astype(np.float32) * 0.38).astype(np.uint8)
    out = Image.fromarray(sh, 'RGBA')
out.alpha_composite(im, (pad, 0)); out = out.crop(out.getbbox()); out.save(sys.argv[2]); print(sys.argv[2], out.size)
