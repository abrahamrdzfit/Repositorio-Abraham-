# Junta todos los PDFs de productos en un solo PPTX (una diapositiva por página, tamaño carta vertical).
# Uso: python3 productos-pdf/fuente/hacer_pptx_pdfs.py <carpeta_temporal>
import sys, os, subprocess, glob
from pptx import Presentation
from pptx.util import Inches

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ORDEN = [
 ('Rutina Express 7 días (gratis, RUTINA)', 'rutina-express-7-dias.pdf'),
 ('Recetario 16 recetas (gratis, RECETAS)', 'recetario-16-recetas.pdf'),
] + [(f'Glúteo 12 semanas · {n.capitalize()} (GLUTEO)', f'gluteo-12-semanas-{n}.pdf') for n in ('principiante', 'intermedio', 'avanzado')] \
  + [(f'Torso y Brazos 10 semanas · {n.capitalize()} (TORSO)', f'torso-brazos-10-semanas-{n}.pdf') for n in ('principiante', 'intermedio', 'avanzado')] \
  + [(f'Full Body 8 semanas · {n.capitalize()} (FULLBODY)', f'full-body-8-semanas-{n}.pdf') for n in ('principiante', 'intermedio', 'avanzado')] \
  + [('Gym desde cero 8 semanas (CERO)', 'gym-desde-cero-8-semanas.pdf')] \
  + [(f'Casa con mancuernas 8 semanas · {n.capitalize()} (MANCUERNAS)', f'casa-mancuernas-8-semanas-{n}.pdf') for n in ('principiante', 'intermedio', 'avanzado')] \
  + [('Rutina en casa 4 semanas (CASA)', 'rutina-en-casa-4-semanas.pdf'),
     ('Guía de técnica 10 ejercicios (TECNICA)', 'guia-tecnica-10-ejercicios.pdf')]

tmp = sys.argv[1]
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(8.5), Inches(11)
blank = prs.slide_layouts[6]
total = 0
for i, (nombre, pdf) in enumerate(ORDEN):
    pref = os.path.join(tmp, f'{i:02d}')
    subprocess.run(['pdftoppm', '-r', '110', '-jpeg', '-jpegopt', 'quality=85', os.path.join(BASE, pdf), pref], check=True)
    for j, img in enumerate(sorted(glob.glob(pref + '-*.jpg'))):
        s = prs.slides.add_slide(blank)
        s.shapes.add_picture(img, 0, 0, prs.slide_width, prs.slide_height)
        s.notes_slide.notes_text_frame.text = f'{nombre} · página {j+1} · archivo {pdf}'
        total += 1
out = os.path.join(BASE, '..', 'Productos-AR-PDFs.pptx')
prs.save(out)
print('ok', total, 'diapositivas')
