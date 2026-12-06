# PDFs de productos · Marca AR

| PDF | Producto | Estado |
|---|---|---|
| `rutina-express-7-dias.pdf` | Rutina Express 7 días (gratis, palabra RUTINA) | Listo para revisión |
| `gluteo-12-semanas-principiante.pdf` · `-intermedio.pdf` · `-avanzado.pdf` | Glúteo 12 semanas, 3 niveles, 2 días/semana, 3 fases + descarga (palabra GLUTEO, Hotmart) | Listo para revisión |
| `torso-brazos-10-semanas-principiante.pdf` · `-intermedio.pdf` · `-avanzado.pdf` | Torso y Brazos 10 semanas, 3 niveles, 2 días/semana, fases 4+3+3 (sem 10 descarga) (palabra TORSO, Hotmart) | Listo para revisión |
| `full-body-8-semanas-principiante.pdf` · `-intermedio.pdf` · `-avanzado.pdf` | Full Body 3 días · 8 semanas, 3 niveles, fases 3+3+2 (sem 8 descarga) (palabra FULLBODY, Hotmart) | Listo para revisión |
| `gym-desde-cero-8-semanas.pdf` | Gym desde cero · 8 semanas, un nivel, 3 días, con página «Antes de tu primer día» (palabra CERO, Hotmart) | Listo para revisión |
| `casa-mancuernas-8-semanas-{principiante,intermedio,avanzado}.pdf` | Casa con mancuernas · 8 semanas, 3 niveles, 3 días, con página «Cómo progresar sin más peso» (palabra MANCUERNAS, Hotmart) | Listo para revisión |
| `rutina-en-casa-4-semanas.pdf` | Rutina en casa · 4 semanas, un nivel, 3 días, sin equipo (silla y mochila), 2 fases de 2 semanas, página «Tu espacio y tu equipo» (palabra CASA, Hotmart) | Listo para revisión |
| `guia-tecnica-10-ejercicios.pdf` | Guía de técnica: 10 ejercicios (preparación, ejecución, errores comunes, señales clave y variantes) + página para revisarte en video (palabra TECNICA, Hotmart) | Listo para revisión |
| `recetario-16-recetas.pdf` | Recetario: 16 recetas + plan del domingo + menú semanal + modo posada (gratis, palabra RECETAS) | Listo para revisión |

Formato: plantilla aprobada de rutinas (`fuente/rutina.html`), carta vertical. Sin ilustraciones de Feast (no se usan en productos sin su autorización); se pueden agregar fotos propias o un QR a videos.

Antes de entregarlo: llenar la «Fecha límite del precio fundador» en la última página o quitarla.

Las kcal y macros del recetario se calculan en `fuente/gen_recetario.py` con una tabla de alimentos (valores aproximados por 100 g).

Los programas nuevos usan la plantilla general `fuente/programa.py` (cada `gen_*.py` solo trae textos y ejercicios).

Regenerar:
```bash
cd productos-pdf/fuente
python3 gen_fullbody.py && for n in principiante intermedio avanzado; do node render.js full-body-$n.html ../full-body-8-semanas-$n.pdf; done
python3 gen_cero.py && node render.js gym-desde-cero-principiante.html ../gym-desde-cero-8-semanas.pdf
python3 gen_mancuernas.py && for n in principiante intermedio avanzado; do node render.js casa-mancuernas-$n.html ../casa-mancuernas-8-semanas-$n.pdf; done
python3 gen_casa.py && node render.js rutina-casa-principiante.html ../rutina-en-casa-4-semanas.pdf
python3 gen_tecnica.py && node render.js tecnica.html ../guia-tecnica-10-ejercicios.pdf
bash pptx/hacer.sh   # PPTX editable con todo: Productos-AR-editable.pptx (requiere tener instalada la fuente Montserrat para verlo igual)
python3 gen_torso.py && for n in principiante intermedio avanzado; do node render.js torso-brazos-$n.html ../torso-brazos-10-semanas-$n.pdf; done
python3 gen_gluteo.py && for n in principiante intermedio avanzado; do node render.js gluteo-$n.html ../gluteo-12-semanas-$n.pdf; done
python3 gen_recetario.py && node render.js recetario.html ../recetario-16-recetas.pdf
python3 gen_rutina_express.py
node render.js rutina-express.html ../rutina-express-7-dias.pdf
```
