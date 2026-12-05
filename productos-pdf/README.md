# PDFs de productos · Marca AR

| PDF | Producto | Estado |
|---|---|---|
| `rutina-express-7-dias.pdf` | Rutina Express 7 días (gratis, palabra RUTINA) | Listo para revisión |

Formato: plantilla aprobada de rutinas (`fuente/rutina.html`), carta vertical. Sin ilustraciones de Feast (no se usan en productos sin su autorización); se pueden agregar fotos propias o un QR a videos.

Antes de entregarlo: llenar la «Fecha límite del precio fundador» en la última página o quitarla.

Regenerar:
```bash
cd productos-pdf/fuente
python3 gen_rutina_express.py
node render.js rutina-express.html ../rutina-express-7-dias.pdf
```
