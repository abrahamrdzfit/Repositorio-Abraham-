# Fotos · recortes

Fotos de sesión con el fondo quitado (tela gris, pared, piso y cama fuera).

- `recortes/IMG_XXXX.png`: fondo transparente, para Canva, PowerPoint o historias.
- `recortes/IMG_XXXX-arena.png`: sobre el arena de la marca (#EDE8DE).

## Cómo se hicieron

1. `recortar_ia.py`: recorte con IA (ISNet `isnet-general-use.onnx`, modelo libre de rembg, con onnxruntime). Orillas firmes, sin difuminado.
   Además: detecta el cajón de madera y lo deja como rectángulo limpio, y quita tela gris que el modelo deje pegada.
2. `retoque.py`: retoques puntuales (IMG_3714, tela detrás del codo) y limpieza de restos sueltos.

```bash
curl -L -o isnet.onnx https://github.com/danielgatis/rembg/releases/download/v0.0.0/isnet-general-use.onnx
python3 recortar_ia.py isnet.onnx recortes <fotos...> && python3 retoque.py
```

Nota: IMG_3637 tiene grabado el logo "Zona Nutrición" en el cajón.
