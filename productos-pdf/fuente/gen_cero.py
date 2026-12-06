# «Gym desde cero · 8 semanas» · un solo nivel (principiante absoluto) · 3 días · fases de 3, 3 y 2 semanas (la 8 es descarga).
# Uso: cd productos-pdf/fuente && python3 gen_cero.py && node render.js gym-desde-cero-principiante.html ../gym-desde-cero-8-semanas.pdf
from programa import generar, HEADER, _footer

def primer_dia(prog):
    conceptos = [
      ('Repetición', 'Hacer el movimiento una vez, de ida y vuelta. «12 reps» = 12 veces seguidas.'),
      ('Serie', 'Un grupo de repeticiones seguidas. «2 × 12» = 2 series de 12 reps, con descanso entre ellas.'),
      ('Descanso', 'El tiempo entre series. Usa el cronómetro del celular: descansar de más o de menos cambia el entrenamiento.'),
      ('RIR', 'Las repeticiones que te quedan en reserva. RIR 3 = terminas la serie sintiendo que podías hacer 3 más.'),
    ]
    c = ''.join(f'<div><b>{h}</b><p>{d}</p></div>' for h, d in conceptos)
    maquina = [
      ('01', 'Ajusta el asiento', 'La mayoría tiene una perilla o un pasador. Ajústalo antes de poner peso.'),
      ('02', 'Alinea la articulación', 'En máquinas de pierna o brazo, la rodilla o el codo va a la altura del eje de giro (casi siempre marcado con un punto de color).'),
      ('03', 'Empieza ligero', 'Pon un peso con el que hagas todas las reps con calma. Si te sobran más de 3, sube un poco en la siguiente serie.'),
      ('04', 'Controla la bajada', 'Sube en 1 segundo, baja en 2 o 3. Sin aventar el peso ni dejar que choquen las placas.'),
    ]
    m = ''.join(f'<div class="paso"><b>{n}</b><div><strong>{h}</strong>{d}</div></div>' for n, h, d in maquina)
    return f'''<div class="page">{HEADER}
<div class="kick">Lo básico</div>
<h1>ANTES DE TU PRIMER DÍA</h1>
<p class="t" style="margin-top:12px">A todos nos pasó: llegar al gym y no saber ni por dónde empezar. Con esta página ya llegas sabiendo lo que significa cada cosa de la tabla.</p>
<h2>Las palabras que vas a ver</h2>
<div class="mp">{c}</div>
<h2>Cómo usar una máquina</h2>
<div class="pasos">{m}</div>
<h2>Qué llevar y reglas del gym</h2>
<div class="mp">
 <div><b>Lleva</b><p>Toalla · botella de agua · tenis de suela firme · audífonos · esta hoja o una foto de tu día.</p></div>
 <div><b>Reglas no escritas</b><p>Limpia la máquina al terminar · regresa discos y mancuernas · si alguien la está usando, pregunta «¿cuántas te faltan?» y alternan.</p></div>
</div>
{_footer(prog)}</div>'''

PROG = dict(
  nombre='Gym desde cero · 8 semanas', slug='gym-desde-cero',
  semanas_por_fase=[3, 3, 2],
  portada_titulo='GYM<br>DESDE<br>CERO', portada_sub='8 SEMANAS',
  portada_desc='Qué hacer cada día, máquina por máquina. Ocho semanas para aprender la técnica, agarrar el hábito y llegar al gym con confianza.',
  chips=['3 DÍAS / SEMANA', 'MÁQUINAS'],
  semana=[('L', 'DÍA A'), ('M', ''), ('M', 'DÍA B'), ('J', ''), ('V', 'DÍA C'), ('S', ''), ('D', '')],
  semana_texto='Deja <b>al menos un día entre sesiones</b>. Si un día no puedes ir, no lo repongas doble: sigue con el que te toca.',
  extras=[primer_dia],
  sin_serie_tope=True,
  calentamiento=[
    ('5 min', 'General', 'Caminadora o bici a ritmo cómodo, que puedas platicar. La idea es subir la temperatura, no cansarte.'),
    ('3 min', 'Movilidad', 'Sentadilla a un banco (8) · círculos de brazos (10 por lado) · bisagra de cadera con las manos en la cintura (8).'),
    ('2 min', 'Activación', 'Puente de glúteo en el piso (10) · lagartijas en la pared (10).'),
    ('Serie', 'De prueba', 'En el primer ejercicio del día haz una serie de 10 con muy poco peso antes de tus series de trabajo.'),
  ],
  ofertas=[
    ('YA NO ERES PRINCIPIANTE DE CERO', 'GLÚTEO 12 O TORSO Y BRAZOS 10', 'Tu siguiente paso: los programas en versión principiante. Comenta <b>GLUTEO</b> o <b>TORSO</b>.'),
    ('SI TE GUSTA ENTRENAR 3 DÍAS', 'FULL BODY 8 SEMANAS', 'Mismo formato de 3 días, con más ejercicios libres y más progresión. Comenta <b>FULLBODY</b>.'),
    ('SI QUIERES QUE LO HAGAMOS JUNTOS', 'ASESORÍA 1 A 1', 'Plan de entrenamiento y alimentación hecho para ti en la app Feast, con seguimiento cada semana. Por haber terminado Gym desde cero tienes un <b>descuento en tu primer mes</b>: mándame <b>CERO8</b> por DM.'),
  ],
)

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Nunca has entrenado en un gym, o lo intentaste y no supiste qué hacer.', dur='40–50 MIN',
  fases=[
   ('Aprender', 'Pocas series y peso ligero. Lo único que importa estas semanas es aprender cada movimiento y llegar los 3 días.', [
     ('Día A', [
       ('Prensa 45°', 'Pies al ancho de cadera, no despegues la cadera', '2', '12–15', '3', '1:30', None),
       ('Press de pecho en máquina', 'Agarres a la altura del pecho', '2', '12–15', '3', '1:30', None),
       ('Jalón al pecho', 'Lleva la barra a la parte alta del pecho', '2', '12–15', '3', '1:30', None),
       ('Curl femoral sentado', 'Rodilla alineada con el eje', '2', '12–15', '3', '1:30', None),
       ('Press de hombro en máquina', '', '2', '12–15', '3', '1:30', None),
       ('Plancha frontal', 'Segundos en vez de reps; apóyate en rodillas si hace falta', '2', '20–30 s', '—', '1 min', None)]),
     ('Día B', [
       ('Extensión de pierna en máquina', 'Rodilla alineada con el eje', '2', '12–15', '3', '1:30', None),
       ('Remo sentado en máquina', 'Pecho alto, sin balancearte', '2', '12–15', '3', '1:30', None),
       ('Hip thrust en máquina o puente en el piso', 'Pausa de 1 s arriba', '2', '12–15', '3', '1:30', None),
       ('Aperturas en máquina', 'Codos ligeramente doblados', '2', '12–15', '3', '1:30', None),
       ('Abducción de cadera en máquina', '', '2', '15', '3', '1 min', None),
       ('Curl de bíceps en polea', 'Codos pegados al cuerpo', '2', '12–15', '3', '1 min', None)]),
     ('Día C', [
       ('Sentadilla a un banco', 'Baja hasta tocar el banco y sube', '2', '10–12', '3', '1:30', None),
       ('Press inclinado en máquina', '', '2', '12–15', '3', '1:30', None),
       ('Remo en polea baja', 'Jala hacia el ombligo', '2', '12–15', '3', '1:30', None),
       ('Curl femoral acostado', '', '2', '12–15', '3', '1:30', None),
       ('Extensión de tríceps en polea', 'Codos pegados al cuerpo', '2', '12–15', '3', '1 min', None),
       ('Dead bug', 'Reps por lado, espalda baja pegada al piso', '2', '8', '—', '1 min', None)])]),
   ('Agarrar ritmo', 'Sube a 3 series y empieza a anotar tus cargas. Si llegas al tope del rango con RIR 2, sube un poco.', [
     ('Día A', [
       ('Prensa 45°', '', '3', '10–12', '2', '1:30', None),
       ('Press de pecho en máquina', '', '3', '10–12', '2', '1:30', None),
       ('Jalón al pecho', '', '3', '10–12', '2', '1:30', None),
       ('Curl femoral sentado', '', '3', '10–12', '2', '1:30', None),
       ('Press de hombro en máquina', '', '2', '10–12', '2', '1:30', None),
       ('Plancha frontal', 'Segundos en vez de reps', '2', '30 s', '—', '1 min', None)]),
     ('Día B', [
       ('Sentadilla goblet con mancuerna', 'Talones apoyados, baja controlado', '3', '10', '2', '1:30', None),
       ('Remo sentado en máquina', '', '3', '10–12', '2', '1:30', None),
       ('Hip thrust en máquina', 'Pausa de 1 s arriba', '3', '10–12', '2', '1:30', None),
       ('Press inclinado con mancuernas', 'Banco a ~30°', '2', '10–12', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '2', '12', '2', '1 min', 'A'),
       ('Extensión de tríceps en polea', '', '2', '12', '2', '1 min', 'A')]),
     ('Día C', [
       ('Peso muerto rumano con mancuernas', 'Espalda neutra, baja en 3 s', '3', '10', '2', '1:30', None),
       ('Press de banca con mancuernas', '', '3', '10', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, apoyado en banco', '3', '10', '2', '1:30', None),
       ('Step up a banco bajo', 'Reps por pierna, sube sin impulso', '2', '10', '2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '2', '12–15', '2', '1 min', None),
       ('Dead bug', 'Reps por lado', '2', '10', '—', '1 min', None)])]),
   ('Primer reto', 'Un poco más de peso y menos reps. La semana 8 es de descarga: llegas fresca o fresco a tu siguiente programa.', [
     ('Día A', [
       ('Prensa 45°', '', '3', '8–10', '1–2', '2 min', None),
       ('Press de banca con mancuernas', '', '3', '8–10', '1–2', '2 min', None),
       ('Jalón al pecho', '', '3', '8–10', '1–2', '1:30', None),
       ('Curl femoral sentado', '', '3', '10', '1–2', '1:30', None),
       ('Press de hombro sentado con mancuernas', '', '2', '10', '2', '1:30', None),
       ('Plancha frontal', 'Segundos en vez de reps', '3', '30–40 s', '—', '1 min', None)]),
     ('Día B', [
       ('Sentadilla goblet con mancuerna', '', '3', '8–10', '1–2', '2 min', None),
       ('Remo sentado en máquina', '', '3', '8–10', '1–2', '1:30', None),
       ('Hip thrust con barra o en máquina', 'Pausa de 1 s arriba', '3', '8–10', '1–2', '2 min', None),
       ('Press inclinado con mancuernas', '', '3', '8–10', '1–2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '2', '10', '1–2', '1 min', 'A'),
       ('Extensión de tríceps en polea', '', '2', '10', '1–2', '1 min', 'A')]),
     ('Día C', [
       ('Peso muerto rumano con mancuernas', '', '3', '8–10', '1–2', '2 min', None),
       ('Press de pecho en máquina', '', '3', '8–10', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8–10', '1–2', '1:30', None),
       ('Step up a banco bajo', 'Reps por pierna', '3', '10', '1–2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '2', '12–15', '1–2', '1 min', None),
       ('Dead bug', 'Reps por lado', '2', '10', '—', '1 min', None)])]),
  ]),
}

generar(PROG, NIVELES)
