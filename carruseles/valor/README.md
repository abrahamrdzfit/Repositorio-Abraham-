# Carruseles de valor · Marca AR

Carruseles de confianza y pre-lanzamiento (no de producto), con el mismo sistema de diseño que `carruseles/productos/`.

**Todo junto:** `carruseles-valor-AR.pptx` (18 láminas, editable; el caption va en las notas de la primera lámina de cada carrusel).

**Para Canva:** cada carpeta trae su PPTX editable de 6 láminas (p. ej. `01-sentadilla-mismo-peso/01-sentadilla-mismo-peso.pptx`). En Canva: Crear diseño → Importar archivo.

| Fecha | Carpeta | Tema | Tipo | Palabra clave |
|---|---|---|---|---|
| Mié 16 dic 2026 | `01-sentadilla-mismo-peso/` | Meses con el mismo peso en sentadilla | Confianza | RUTINA |
| Mié 23 dic 2026 | `02-enero-febrero/` | Empiezas enero con todo y en febrero lo dejas | Confianza · pre-lanzamiento Glúteo | GLUTEO |
| Mié 30 dic 2026 | `03-semana-gluteo/` | Así se ve una semana de Glúteo 12 semanas | Venta · pre-lanzamiento | GLUTEO |

El 03 muestra la fase 1 del nivel intermedio tal como está en el PDF de Glúteo 12 semanas.

## Regenerar
Textos en `carruseles/productos/fuente/contenido_valor.js`; captions en `hacer_pptx.py` (`CAPTIONS_VALOR`).
- PNG: `cd carruseles/productos/fuente && SET=valor node render.js`
- PPTX: `cd carruseles/productos/fuente && T=$(mktemp -d) && SET=valor NODE_PATH=$(npm root -g) node extraer_editable.js $T && SET=valor python3 hacer_pptx.py $T`
