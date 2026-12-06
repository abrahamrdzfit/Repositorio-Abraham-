# «Casa con mancuernas · 8 semanas» en 3 niveles · 3 días · fases de 3, 3 y 2 semanas (la 8 es descarga).
# Equipo: un par de mancuernas + banca o silla firme.
# Uso: cd productos-pdf/fuente && python3 gen_mancuernas.py && for n in principiante intermedio avanzado; do node render.js casa-mancuernas-$n.html ../casa-mancuernas-8-semanas-$n.pdf; done
from programa import generar, HEADER, _footer

def progresar_en_casa(prog):
    pasos = [
      ('01', 'Más repeticiones', 'Si llegas al tope del rango con el RIR indicado y no tienes un par más pesado, haz 2 reps más en cada serie la siguiente semana.'),
      ('02', 'Bajada más lenta', 'Baja en 3 o 4 segundos. Con el mismo peso, cada repetición cuesta más.'),
      ('03', 'Pausas', 'Detente 1 o 2 segundos en la parte más difícil (abajo en la sentadilla, con el pecho cerca del piso en las lagartijas).'),
      ('04', 'Reps de 1½', 'Bajas completo, subes a la mitad, vuelves a bajar y subes completo. Eso es una repetición.'),
      ('05', 'A una pierna o un brazo', 'Pasar de sentadilla a búlgara o de rumano a rumano a una pierna duplica el peso que mueve cada lado.'),
    ]
    p = ''.join(f'<div class="paso"><b>{n}</b><div><strong>{h}</strong>{d}</div></div>' for n, h, d in pasos)
    return f'''<div class="page">{HEADER}
<div class="kick">El truco de entrenar en casa</div>
<h1>CÓMO PROGRESAR SIN MÁS PESO</h1>
<p class="t" style="margin-top:12px">En el gym, cuando algo se vuelve fácil, agarras más peso. En casa no siempre se puede. Este programa ya trae estas herramientas acomodadas por fase; aquí te explico qué hace cada una para que sepas usarlas cuando te quedes corto de peso.</p>
<div class="pasos">{p}</div>
<h2>Tu equipo</h2>
<div class="mp">
 <div><b>Mancuernas</b><p>Un par con el que hagas 12 sentadillas goblet con RIR 2. Si son ajustables, mejor: sube de par cuando el programa lo pida.</p></div>
 <div><b>Banca o silla</b><p>Una silla firme <b>pegada a la pared</b> para que no se mueva. Sin ruedas. Un sofá firme sirve para hip thrust.</p></div>
</div>
{_footer(prog)}</div>'''

PROG = dict(
  nombre='Casa con mancuernas · 8 semanas', slug='casa-mancuernas',
  semanas_por_fase=[3, 3, 2],
  portada_titulo='CASA CON<br>MANCUERNAS', portada_sub='8 SEMANAS',
  portada_desc='Un par de mancuernas y una banca o silla. Ocho semanas de cuerpo completo con progresión, pensadas para el equipo que ya tienes.',
  chips=['3 DÍAS / SEMANA', 'MANCUERNAS + SILLA'],
  semana=[('L', 'DÍA A'), ('M', ''), ('M', 'DÍA B'), ('J', ''), ('V', 'DÍA C'), ('S', ''), ('D', '')],
  semana_texto='Deja <b>al menos un día entre sesiones</b>. Haz siempre A, B y C en ese orden; si un día no puedes, sigue con el que te toca.',
  extras=[progresar_en_casa],
  sin_serie_tope=True,
  regla_extra=('Sin más peso', 'Si ya no tienes un par más pesado, usa la página 3: más reps, bajada lenta, pausas o reps de 1½.'),
  calentamiento=[
    ('5 min', 'General', 'Jumping jacks suaves, marcha en el lugar o subir y bajar un escalón. La idea es subir la temperatura, no cansarte.'),
    ('3 min', 'Movilidad', 'Sentadilla profunda con pausa de 3 s (5) · bisagra de cadera con las manos en la cintura (8) · círculos de brazos (10 por lado).'),
    ('2 min', 'Activación', 'Puente de glúteo (12) · lagartijas inclinadas en la silla (8).'),
    ('Serie', 'De prueba', 'En el primer ejercicio del día haz 8 reps ligeras antes de tus series de trabajo.'),
  ],
  ofertas=[
    ('SI QUIERES QUE LO HAGAMOS JUNTOS', 'ASESORÍA 1 A 1', 'Plan de entrenamiento y alimentación hecho para ti y para el equipo que tienes, con seguimiento cada semana en la app Feast. Por haber terminado el programa tienes un <b>descuento en tu primer mes</b>: mándame <b>MANCUERNAS8</b> por DM.'),
    ('PARA SEGUIR EN EQUIPO', 'TEAM AR', 'Rutinas nuevas cada mes en la app y un grupo que no te deja aflojar. Comenta <b>TEAM</b>.'),
    ('SI TE CAMBIAS AL GYM', 'FULL BODY 8 SEMANAS', 'Mismo formato de 3 días, ahora con barra y máquinas. Comenta <b>FULLBODY</b>.'),
  ],
)

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Llevas menos de 6 meses entrenando o vienes regresando después de mucho tiempo.', dur='35–45 MIN',
  fases=[
   ('Técnica y volumen', 'Aprende cada movimiento con calma y peso cómodo.', [
     ('Día A', [
       ('Sentadilla goblet', 'Talones apoyados, baja controlado', '3', '12–15', '3', '1:30', None),
       ('Press de piso con mancuernas', 'Acostado en el piso, codos a 45°', '3', '12', '3', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, mano en la silla', '3', '12', '2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Espalda neutra, baja en 3 s', '2', '12', '3', '1:30', None),
       ('Elevación lateral con mancuernas', '', '2', '12–15', '2', '1 min', 'A'),
       ('Plancha frontal', 'Segundos en vez de reps', '2', '30 s', '—', '1 min', 'A')]),
     ('Día B', [
       ('Puente de glúteo con mancuerna', 'Mancuerna en la cadera, pausa de 1 s', '3', '15', '2', '1:30', None),
       ('Lagartijas', 'Inclinadas en la silla si hace falta', '3', '8–12', '3', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Torso firme, jala hacia la cadera', '3', '12', '2', '1:30', None),
       ('Zancada hacia atrás', 'Reps por pierna', '2', '10', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '2', '12', '2', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', 'Una mancuerna con las dos manos', '2', '12', '2', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla a la silla con mancuernas', 'Toca la silla y sube', '3', '12', '3', '1:30', None),
       ('Press de hombro sentado en la silla', '', '3', '12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '12', '2', '1:30', None),
       ('Step up a un escalón firme', 'Reps por pierna', '2', '10', '2', '1:30', None),
       ('Pullover con mancuerna en el piso', '', '2', '12', '2', '1 min', None),
       ('Dead bug', 'Reps por lado, espalda baja pegada al piso', '2', '8', '—', '1 min', None)])]),
   ('Más esfuerzo', 'Sube de par si puedes. Si no, la bajada lenta y las pausas hacen el trabajo.', [
     ('Día A', [
       ('Sentadilla goblet', 'Baja en 3 s', '3', '10–12', '2', '1:30', None),
       ('Press de piso con mancuernas', 'Pausa de 1 s con los codos en el piso', '3', '10–12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '10–12', '2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 3 s', '3', '10–12', '2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '12–15', '1–2', '1 min', 'A'),
       ('Plancha frontal', 'Segundos en vez de reps', '3', '30–40 s', '—', '1 min', 'A')]),
     ('Día B', [
       ('Hip thrust con hombros en la silla o sofá', 'Mancuerna en la cadera, pausa de 1 s', '3', '12–15', '2', '1:30', None),
       ('Lagartijas', '', '3', '8–15', '2', '1:30', None),
       ('Remo inclinado con dos mancuernas', '', '3', '10–12', '2', '1:30', None),
       ('Zancada hacia atrás', 'Reps por pierna', '3', '10', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '3', '12', '1–2', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '12', '1–2', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna, sin peso si hace falta', '3', '8–10', '2', '1:30', None),
       ('Press de hombro sentado en la silla', '', '3', '10–12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Pausa de 1 s arriba', '3', '10–12', '2', '1:30', None),
       ('Step up a un escalón firme', 'Reps por pierna', '3', '10', '2', '1:30', None),
       ('Pullover con mancuerna en el piso', '', '2', '12', '2', '1 min', None),
       ('Dead bug', 'Reps por lado', '2', '10', '—', '1 min', None)])]),
   ('Intensificación', 'Pausas y reps de 1½ para sacar más de las mismas mancuernas. Semana 8: descarga.', [
     ('Día A', [
       ('Sentadilla goblet en 1½', 'Bajas, subes a la mitad, bajas y subes', '3', '8–10', '1–2', '1:30', None),
       ('Press de piso con mancuernas', 'Pausa de 2 s con los codos en el piso', '3', '10', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '10–12', '1', '1:30', None),
       ('Peso muerto rumano a una pierna', 'Reps por pierna, mano en la pared si hace falta', '3', '8–10', '1–2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '15', '0–1', '1 min', 'A'),
       ('Plancha frontal', 'Segundos en vez de reps', '3', '40 s', '—', '1 min', 'A')]),
     ('Día B', [
       ('Hip thrust a una pierna en la silla', 'Reps por pierna', '3', '10–12', '1', '1:30', None),
       ('Lagartijas', 'Baja en 3 s', '3', '8–12', '1', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Pausa de 1 s arriba', '3', '10–12', '1', '1:30', None),
       ('Zancada hacia atrás', 'Reps por pierna, pausa de 1 s abajo', '3', '10', '1', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '3', '10–12', '0–1', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '10–12', '0–1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna, baja en 3 s', '3', '10', '1', '1:30', None),
       ('Press de hombro sentado en la silla', '', '3', '10–12', '1', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '12', '1', '1:30', None),
       ('Step up a un escalón firme', 'Reps por pierna', '3', '10–12', '1', '1:30', None),
       ('Pullover con mancuerna en el piso', '', '3', '12', '1', '1 min', None),
       ('Dead bug', 'Reps por lado', '3', '10', '—', '1 min', None)])]),
  ]),
 'intermedio': dict(
  titulo='INTERMEDIO', quien='Llevas de 6 meses a 2 años entrenando y ya dominas sentadilla, rumano, remo y lagartijas.', dur='45–55 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen moderado en rangos altos para construir base.', [
     ('Día A', [
       ('Sentadilla goblet', 'Baja en 3 s', '4', '12', '2', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Pies firmes, escápulas juntas', '4', '10–12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '4', '10–12', '2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 3 s', '3', '10–12', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '3', '12', '1–2', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '12', '1–2', '1 min', 'A')]),
     ('Día B', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna', '3', '10–12', '2', '1:30', None),
       ('Press de hombro de pie con mancuernas', 'Glúteo y abdomen firmes', '3', '10–12', '2', '1:30', None),
       ('Remo inclinado con dos mancuernas', '', '3', '12', '2', '1:30', None),
       ('Hip thrust con hombros en la silla o sofá', 'Pausa de 1 s arriba', '3', '12–15', '2', '1:30', None),
       ('Lagartijas', '', '3', '10–15', '2', '1 min', 'A'),
       ('Plancha lateral', 'Segundos por lado', '2', '30 s', '—', '1 min', 'A')]),
     ('Día C', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna', '3', '10', '2', '1:30', None),
       ('Press en banca con agarre neutro', 'Palmas viéndose entre sí', '3', '10–12', '2', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Pausa de 1 s arriba', '3', '10–12', '2', '1:30', None),
       ('Step up a la silla', 'Reps por pierna, silla contra la pared', '3', '10', '2', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '12', '1–2', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '12', '1–2', '1 min', 'A')])]),
   ('Más esfuerzo', 'Sube de par cuando puedas; si no, bajada lenta y pausas.', [
     ('Día A', [
       ('Sentadilla goblet', 'Pausa de 2 s abajo', '4', '10', '1–2', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Baja en 3 s', '4', '8–10', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '4', '8–10', '1–2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 4 s', '3', '10', '1–2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '3', '10', '1', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '10', '1', '1 min', 'A')]),
     ('Día B', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna, baja en 3 s', '3', '8–10', '1–2', '1:30', None),
       ('Press de hombro de pie con mancuernas', '', '3', '8–10', '1–2', '1:30', None),
       ('Remo inclinado con dos mancuernas', '', '3', '10', '1–2', '1:30', None),
       ('Hip thrust a una pierna en la silla', 'Reps por pierna', '3', '10–12', '1–2', '1:30', None),
       ('Lagartijas con pies en la silla', '', '3', '8–12', '1–2', '1 min', 'A'),
       ('Plancha lateral', 'Segundos por lado', '3', '30 s', '—', '1 min', 'A')]),
     ('Día C', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna, baja en 3 s', '3', '8–10', '1–2', '1:30', None),
       ('Press en banca con agarre neutro', 'Pausa de 1 s abajo', '3', '8–10', '1–2', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Pausa de 2 s arriba', '3', '10', '1–2', '1:30', None),
       ('Step up a la silla', 'Reps por pierna', '3', '8–10', '1–2', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '10', '1', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '10', '1', '1 min', 'A')])]),
   ('Intensificación', 'Reps de 1½ y series extendidas. Semana 8: descarga.', [
     ('Día A', [
       ('Sentadilla goblet en 1½', 'Bajas, subes a la mitad, bajas y subes', '4', '8', '1', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Última serie: 10 s de descanso y 3–4 más', '4', '8–10', '0–1', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, pausa de 1 s', '4', '10', '1', '1:30', None),
       ('Peso muerto rumano a una pierna', 'Reps por pierna', '3', '8–10', '1', '1:30', None),
       ('Curl de bíceps con mancuernas', 'Al fallo técnico, pasa a curl martillo', '3', '10 + máx', '0', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '10–12', '0–1', '1 min', 'A')]),
     ('Día B', [
       ('Sentadilla búlgara en 1½', 'Reps por pierna', '3', '8', '1', '1:30', None),
       ('Press de hombro de pie con mancuernas', 'Última serie: 10 s de descanso y 3–4 más', '3', '8–10', '0–1', '1:30', None),
       ('Remo inclinado con dos mancuernas', '', '3', '10–12', '1', '1:30', None),
       ('Hip thrust a una pierna en la silla', 'Pausa de 2 s arriba', '3', '10', '1', '1:30', None),
       ('Lagartijas con pies en la silla', 'Baja en 3 s', '3', '8–10', '1', '1 min', 'A'),
       ('Plancha lateral', 'Segundos por lado', '3', '40 s', '—', '1 min', 'A')]),
     ('Día C', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna, pausa de 1 s abajo', '3', '8–10', '1', '1:30', None),
       ('Press en banca con agarre neutro en 1½', '', '3', '8', '1', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Última serie: 10 s de descanso y 3–4 más', '3', '10', '0–1', '1:30', None),
       ('Step up a la silla', 'Reps por pierna, baja en 3 s', '3', '8–10', '1', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '10–12', '0–1', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '10–12', '0–1', '1 min', 'A')])]),
  ]),
 'avanzado': dict(
  titulo='AVANZADO', quien='Llevas más de 2 años entrenando y quieres sacarle todo a tus mancuernas en casa.', dur='50–60 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen alto con ejercicios a una pierna y un brazo desde el inicio.', [
     ('Día A', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna', '4', '10–12', '2', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Baja en 3 s', '4', '10–12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '4', '10–12', '1–2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 3 s', '3', '12', '2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '15', '1', '1 min', None),
       ('Curl de bíceps con mancuernas', '', '3', '12', '1', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '12', '1', '1 min', 'A')]),
     ('Día B', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna', '4', '10', '2', '1:30', None),
       ('Press de hombro de pie con mancuernas', '', '4', '10–12', '1–2', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Pausa de 1 s arriba', '4', '12', '1–2', '1:30', None),
       ('Hip thrust a una pierna en la silla', 'Reps por pierna, pausa de 1 s', '3', '12', '1–2', '1:30', None),
       ('Lagartijas con pies en la silla', '', '3', '10–15', '1–2', '1 min', 'A'),
       ('Pullover con mancuerna en la banca', '', '3', '12', '1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla goblet con talones elevados', 'Talones sobre un libro o disco, baja en 3 s', '4', '12', '2', '1:30', None),
       ('Press en banca con agarre neutro', '', '4', '10–12', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Pausa de 1 s arriba', '3', '12', '1', '1:30', None),
       ('Step up a la silla', 'Reps por pierna', '3', '10–12', '1–2', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '12', '1', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '12', '1', '1 min', 'A')])]),
   ('Más esfuerzo', 'Tempo lento y pausas en todo. Sube de par en cuanto puedas.', [
     ('Día A', [
       ('Sentadilla búlgara con déficit', 'Pie de adelante sobre un libro, baja en 3 s', '4', '8–10', '1–2', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Pausa de 2 s abajo', '4', '8–10', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Baja en 3 s', '4', '8–10', '1', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 4 s', '3', '10', '1–2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '12–15', '0–1', '1 min', None),
       ('Curl de bíceps con mancuernas', 'Baja en 3 s', '3', '10', '1', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '10', '1', '1 min', 'A')]),
     ('Día B', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna, baja en 3 s', '4', '8–10', '1–2', '1:30', None),
       ('Press de hombro de pie con mancuernas', 'Pausa de 1 s abajo', '4', '8–10', '1', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Pausa de 2 s arriba', '4', '10', '1', '1:30', None),
       ('Hip thrust a una pierna en la silla', 'Pausa de 2 s arriba', '3', '10', '1', '1:30', None),
       ('Lagartijas con pies en la silla', 'Baja en 3 s', '3', '8–12', '1', '1 min', 'A'),
       ('Pullover con mancuerna en la banca', '', '3', '10–12', '1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla goblet con talones elevados', 'Pausa de 2 s abajo', '4', '10', '1–2', '1:30', None),
       ('Press en banca con agarre neutro', 'Baja en 3 s', '4', '8–10', '1', '1:30', None),
       ('Remo con mancuerna a una mano', 'Pausa de 2 s arriba', '3', '10', '1', '1:30', None),
       ('Step up a la silla', 'Reps por pierna, baja en 3 s', '3', '8–10', '1', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '10', '1', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '10', '1', '1 min', 'A')])]),
   ('Intensificación', 'Reps de 1½, series extendidas y descansos cortos. Semana 8: descarga.', [
     ('Día A', [
       ('Sentadilla búlgara en 1½', 'Reps por pierna', '4', '8', '1', '1:30', None),
       ('Press en banca o silla con mancuernas', 'Última serie: 10 s de descanso y 3–4 más, dos veces', '4', '8–10', '0', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, última serie al fallo técnico', '4', '10', '0–1', '1:30', None),
       ('Peso muerto rumano con mancuernas en 1½', '', '3', '8', '1', '1:30', None),
       ('Elevación lateral con mancuernas', 'Al fallo, sigue con medias reps', '3', '15 + parciales', '0', '1 min', None),
       ('Curl de bíceps con mancuernas', 'Al fallo técnico, pasa a curl martillo', '3', '10 + máx', '0', '1 min', 'A'),
       ('Extensión de tríceps sobre la cabeza', '', '3', '10–12', '0–1', '1 min', 'A')]),
     ('Día B', [
       ('Peso muerto rumano a una pierna', 'Reps por pierna, pausa de 2 s abajo', '4', '8', '1', '1:30', None),
       ('Press de hombro de pie en 1½', '', '4', '8', '1', '1:30', None),
       ('Remo inclinado con dos mancuernas', 'Última serie: 10 s de descanso y 3–4 más', '4', '10', '0–1', '1:30', None),
       ('Hip thrust a una pierna en la silla', 'Última serie: 20 s arriba sosteniendo', '3', '10–12', '0–1', '1:30', None),
       ('Lagartijas con pies en la silla', 'Al fallo, sigue con lagartijas normales', '3', 'máx + máx', '0', '1 min', 'A'),
       ('Pullover con mancuerna en la banca', '', '3', '12', '1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla goblet con talones elevados en 1½', '', '4', '8–10', '1', '1:30', None),
       ('Press en banca con agarre neutro', 'Pausa de 2 s abajo', '4', '8', '0–1', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, baja en 4 s', '3', '10', '0–1', '1:30', None),
       ('Step up a la silla', 'Reps por pierna, última serie al fallo técnico', '3', '10', '0–1', '1:30', None),
       ('Curl martillo con mancuernas', '', '3', '10–12', '0', '1 min', 'A'),
       ('Extensión de tríceps acostado con mancuernas', '', '3', '10–12', '0', '1 min', 'A')])]),
  ]),
}

generar(PROG, NIVELES)
