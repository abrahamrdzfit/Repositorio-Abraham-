# PDFs para Hotmart · Marca AR

Cada carpeta numerada es **un producto en Hotmart**. Sube todos los PDFs de esa carpeta al mismo producto (en el área de miembros, un módulo «Elige tu nivel» con una clase por nivel funciona bien).

| Carpeta | Producto en Hotmart | Precio → fundador | Palabra (ManyChat) | Archivos |
|---|---|---|---|---|
| `01-gluteo-12-semanas` | Glúteo 12 semanas | $699 → $449 | GLUTEO | 3 niveles |
| `02-torso-y-brazos-10-semanas` | Torso y Brazos 10 semanas | $699 → $449 | TORSO | 3 niveles |
| `03-full-body-8-semanas` | Full Body 3 días · 8 semanas | $549 → $359 | FULLBODY | 3 niveles |
| `04-gym-desde-cero-8-semanas` | Gym desde cero · 8 semanas | $499 → $329 | CERO | 1 |
| `05-casa-con-mancuernas-8-semanas` | Casa con mancuernas · 8 semanas | $499 → $329 | MANCUERNAS | 3 niveles |
| `06-rutina-en-casa-4-semanas` | Rutina en casa · 4 semanas | $249 → $159 | CASA | 1 |
| `07-guia-de-tecnica` | Guía de técnica · 10 ejercicios | $199 → $129 | TECNICA | 1 |

`gratis-manychat`: Rutina Express (RUTINA) y Recetario (RECETAS). Son gratis: no van en Hotmart, se mandan por ManyChat como enlace de descarga.

**Packs (Glúteo Pro, Hipertrofia Pro):** en Hotmart se arman juntando los archivos de los productos que incluyan; no llevan PDF propio.

## Antes de subir
- Rutina Express: llenar o quitar la «Fecha límite del precio fundador» de la última página.
- Definir el descuento de los códigos de Asesoría: GLUTEO12, TORSO10, FULLBODY8, CERO8, MANCUERNAS8, CASA4, TECNICA10 (y EXPRESS en la Rutina Express).
- Estas son copias: si cambias algo, se regenera en `productos-pdf/` y se vuelve a copiar aquí.

## PPTX editables para Canva
Junto al PDF van en PPTX editable (texto y formas nativas) para importarlos a Canva (Crear diseño → Importar archivo): `gratis-manychat/Rutina-Express-7-dias-AR.pptx` y los 3 niveles de `01-gluteo-12-semanas/` (por separado y juntos en `Gluteo-12-semanas-3-niveles-AR.pptx`, 30 láminas). Se generan con `cd productos-pdf/fuente && NODE_PATH=$(npm root -g) node pptx/extraer.js datos.json gluteo-intermedio.html && python3 pptx/construir.py datos.json salida.pptx`.
