# Retrato B/N: lleva el blanco del estudio al arena de la marca (equivale a "multiplicar"),
# sin recorte ni difuminado. Uso: tono_bn.py origen destino
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L')).astype(np.float32)
lo, hi = 200, 243  # solo altas luces: el fondo queda en blanco puro
a = np.where(a >= hi, 255, np.where(a > lo, lo + (a - lo) * (255 - lo) / (hi - lo), a))
arena = np.array([237, 232, 222], np.float32)
out = (a[..., None] / 255.0) * arena
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(sys.argv[2]); print(sys.argv[2])
