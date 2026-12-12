# Junta todos los carruseles de productos en un solo PPTX EDITABLE (texto y formas nativas, 1080 × 1350).
# El caption de cada carrusel va en las notas de su primera lámina.
# Uso: cd carruseles/productos/fuente && T=$(mktemp -d) && [SET=valor] ... (ver README)
# Productos: T=$(mktemp -d) && NODE_PATH=$(npm root -g) node extraer_editable.js $T && python3 hacer_pptx.py $T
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

# SET=valor: carruseles de valor (contenido_valor.js) → carruseles/valor/carruseles-valor-AR.pptx
CAPTIONS_VALOR = {
 '01-sentadilla-mismo-peso': 'Seguro te ha pasado esto: llevas meses con el mismo peso en sentadilla y no sabes por qué. Casi nunca es falta de ganas. Es que no anotas lo que haces, cambias de rutina cada semana o siempre terminas igual de lejos del fallo. Tres cosas: anota cada serie, usa el RIR para saber cuánto te quedó y sube reps antes que peso. ¿Quieres ver cómo se programa? Comenta RUTINA y te mando una semana gratis con tabla de registro.',
 '02-enero-febrero': 'Seguro te ha pasado esto: empiezas enero con todo y para febrero ya lo dejaste. No te faltó disciplina, te sobró plan. Seis días a la semana y dieta perfecta no los sostiene nadie. Mejor pocos días que sí vas a cumplir, un plan por fases para saber qué sigue y anotar tus cargas para ver que sí avanzas. El 4 de enero abro Glúteo 12 semanas: 2 días de pierna a la semana, con estructura. Comenta GLUTEO y te aviso primero.',
 '03-semana-gluteo': '¿Quieres que te ayude a entrenar pierna con orden? Así se ve una semana de Glúteo 12 semanas: 2 días, de 5 a 6 ejercicios cada uno, con series, reps, RIR y descansos ya puestos. Solo llegas, lo haces y anotas tu carga. Cada 4 semanas cambia la fase para que sigas avanzando. Hay versión principiante, intermedio y avanzado. Abre el 4 de enero con precio fundador. Comenta GLUTEO y te aparto lugar.',
}
SET = os.environ.get('SET', '')
if SET == 'valor':
    CAPTIONS = CAPTIONS_VALOR
    SALIDA = os.path.join(BASE, '..', 'valor', 'carruseles-valor-AR.pptx')
else:
    SALIDA = os.path.join(BASE, 'carruseles-productos-AR.pptx')

data = json.load(open(os.path.join(sys.argv[1], 'datos.json'), encoding='utf-8'))
for doc in data:
    for i, pg in enumerate(doc['paginas']):
        pg['nota'] = f"{doc['archivo']} · slide {i+1}" + (('\n\nCAPTION:\n' + CAPTIONS[doc['archivo']]) if i == 0 else '')
construir.main(data, SALIDA, 1080, 1350)
# Además, un PPTX por carrusel dentro de su carpeta (para importar a Canva cada uno como diseño de 6 páginas).
for doc in data:
    carpeta = os.path.join(os.path.dirname(SALIDA), doc['archivo'])
    construir.main([doc], os.path.join(carpeta, doc['archivo'] + '.pptx'), 1080, 1350)
