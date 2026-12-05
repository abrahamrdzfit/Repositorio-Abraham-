# Junta todos los carruseles de productos en un solo PPTX (una lámina por slide, 1080 × 1350).
# El caption de cada carrusel va en las notas de su primera lámina.
import glob, os
from pptx import Presentation
from pptx.util import Emu

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)
PX = 9525  # EMU por pixel a 96 dpi

CAPTIONS = {
 '01-rutina-express': '¿Quieres ver cómo programo antes de pagar algo? Te regalo una semana completa: 3 rutinas, tabla de registro y cómo usar el RIR. Comenta RUTINA y te la mando por DM.',
 '02-recetario': 'Comer bien no es vivir a pechuga y arroz. 16 recetas, el plan del domingo y el modo posada. Es diciembre. Se vale. Comenta RECETAS y te lo mando.',
 '03-gluteo-12': 'Ya vas al gym, te falta el plan. 12 semanas en 3 fases, versión principiante, intermedio y avanzado. Precio fundador $449 por 72 horas, luego $699. Comenta GLUTEO y te aparto lugar.',
 '04-asesoria': '¿Quieres que te ayude a entrenar y comer con un plan hecho para ti? Plan en la app en 48 horas y seguimiento cada semana. $1,500 al mes o $3,900 el trimestre. Cupos limitados. Comenta ASESORIA. Estructura primero.',
 '05-guia-tecnica': 'Antes de subirle peso, hazlo bien. Los 10 básicos con los errores más comunes y cómo corregirlos, en PDF y video. Precio fundador $129 por 72 horas, luego $199. Comenta TECNICA.',
 '06-rutina-casa': '¿No te da el tiempo de ir al gym? 4 semanas en casa con progresión, poco equipo y poco espacio. Precio fundador $159 por 72 horas, luego $249. Comenta CASA.',
 '07-torso-brazos': 'Llevas meses igual y no es por falta de ganas, es por falta de estructura. 10 semanas con series, reps y RIR claros y progresión de cargas. Precio fundador $449 por 72 horas, luego $699. Comenta TORSO.',
 '08-full-body': 'Solo tienes 3 días a la semana. Con eso alcanza si están bien armados. 8 semanas de cuerpo completo. Precio fundador $359 por 72 horas, luego $549. Comenta FULLBODY.',
 '09-gym-desde-cero': 'Llegas al gym y no sabes ni por dónde empezar. Normal. 8 semanas con qué hacer cada día y la técnica en video. Precio fundador $329 por 72 horas, luego $499. Comenta CERO.',
 '10-casa-mancuernas': 'Un par de mancuernas y una silla. Es todo para 8 semanas con progresión. Precio fundador $329 por 72 horas, luego $499. Comenta MANCUERNAS.',
 '11-pack-gluteo-pro': 'Glúteo 12 semanas + videos de técnica + plan en la app + cupón para asesoría. Todo junto. Precio fundador $849 por 72 horas, luego $1,199. Comenta GLUTEOPRO.',
 '12-pack-hipertrofia-pro': 'Torso y Brazos 10 semanas + videos de técnica + plan en la app + cupón para asesoría. Todo junto. Precio fundador $849 por 72 horas, luego $1,199. Comenta TORSOPRO.',
 '13-team-ar': 'Entrenar solo cuesta más. Rutinas en la app, grupo privado y dudas resueltas por mí. Precio fundador $249 al mes, luego $349. Comenta TEAM.',
}

prs = Presentation()
prs.slide_width, prs.slide_height = Emu(1080 * PX), Emu(1350 * PX)
blank = prs.slide_layouts[6]
for c in sorted(d for d in os.listdir(BASE) if d[:2].isdigit()):
    for i, img in enumerate(sorted(glob.glob(os.path.join(BASE, c, 'slide-*.png')))):
        s = prs.slides.add_slide(blank)
        s.shapes.add_picture(img, 0, 0, prs.slide_width, prs.slide_height)
        nota = f'{c} · slide {i+1}'
        if i == 0:
            nota += '\n\nCAPTION:\n' + CAPTIONS[c]
        s.notes_slide.notes_text_frame.text = nota
out = os.path.join(BASE, 'carruseles-productos-AR.pptx')
prs.save(out)
print(out, len(prs.slides), 'láminas')
