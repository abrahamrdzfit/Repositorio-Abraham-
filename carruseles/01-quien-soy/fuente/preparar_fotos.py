# Lleva el fondo de estudio a blanco puro (solo altas luces) y recorta al sujeto,
# para que con mix-blend-mode:multiply el fondo se funda con el arena de la marca.
import sys
from PIL import Image, ImageChops
def prep(src, dst, lo=205, hi=240, pad=30):
    im = Image.open(src).convert('RGB')
    lut = [v if v < lo else (255 if v >= hi else int(lo + (v-lo)*(255-lo)/(hi-lo))) for v in range(256)]
    im = im.point(lut*3)
    diff = ImageChops.difference(im, Image.new('RGB', im.size, (255,255,255))).convert('L').point(lambda v: 255 if v > 12 else 0)
    x0,y0,x1,y1 = diff.getbbox()
    im = im.crop((max(0,x0-pad), max(0,y0-pad), min(im.width,x1+pad), min(im.height,y1+pad)))
    im.save(dst, quality=92); print(dst, im.size)
for s,d in zip(sys.argv[1::2], sys.argv[2::2]): prep(s,d)
