# Junta todos los carruseles de productos en un solo PPTX EDITABLE (texto y formas nativas, 1080 × 1350).
# El caption de cada carrusel va en las notas de su primera lámina.
# Uso: cd carruseles/productos/fuente && T=$(mktemp -d) && NODE_PATH=$(npm root -g) node extraer_editable.js $T && python3 hacer_pptx.py $T
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'productos-pdf', 'fuente', 'pptx'))
import construir

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(AQUI)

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

data = json.load(open(os.path.join(sys.argv[1], 'datos.json'), encoding='utf-8'))
for doc in data:
    for i, pg in enumerate(doc['paginas']):
        pg['nota'] = f"{doc['archivo']} · slide {i+1}" + (('\n\nCAPTION:\n' + CAPTIONS[doc['archivo']]) if i == 0 else '')
construir.main(data, os.path.join(BASE, 'carruseles-productos-AR.pptx'), 1080, 1350)
