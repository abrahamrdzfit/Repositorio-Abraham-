# «Rutina en casa · 4 semanas» · un nivel · 3 días · 2 fases de 2 semanas, sin descarga.
# Equipo: peso corporal, una silla firme y una mochila (opcional) como peso.
# Uso: cd productos-pdf/fuente && python3 gen_casa.py && node render.js rutina-casa-principiante.html ../rutina-en-casa-4-semanas.pdf
from programa import generar, HEADER, _footer

def tu_espacio(prog):
    progresion = [
      ('01', 'Más repeticiones', 'Si completas todas las series en el tope del rango con el RIR indicado, la siguiente semana haz 1 o 2 reps más.'),
      ('02', 'Bajada más lenta', 'Baja en 3 segundos. El mismo ejercicio cuesta más sin cambiar nada más.'),
      ('03', 'Pausa abajo', 'Detente 1 o 2 segundos en la parte más difícil del movimiento antes de subir.'),
      ('04', 'Carga la mochila', 'Agrega libros o botellas de agua. Anota cuánto pesa (pésala en la báscula contigo y sin ella).'),
    ]
    p = ''.join(f'<div class="paso"><b>{n}</b><div><strong>{h}</strong>{d}</div></div>' for n, h, d in progresion)
    return f'''<div class="page">{HEADER}
<div class="kick">Lo que necesitas</div>
<h1>TU ESPACIO Y TU EQUIPO</h1>
<p class="t" style="margin-top:12px">No necesitas un gym ni comprar nada para empezar. Con lo que ya tienes en casa alcanza para estas 4 semanas.</p>
<h2>Prepara tu espacio</h2>
<div class="mp">
 <div><b>Espacio</b><p>Unos 2 × 2 metros libres. Un tapete o una toalla para los ejercicios en el piso.</p></div>
 <div><b>Silla firme</b><p>Sin ruedas y <b>pegada a la pared</b> para que no se mueva. La usas para lagartijas, fondos, búlgaras y hip thrust.</p></div>
 <div><b>Mochila</b><p>Opcional, para agregar peso. Llénala con libros o botellas de agua y usa las dos correas.</p></div>
 <div><b>Escalón</b><p>Un escalón de la casa o una banca baja y firme para los step ups.</p></div>
</div>
<h2>Cómo progresar sin pesas</h2>
<div class="pasos">{p}</div>
{_footer(prog)}</div>'''

PROG = dict(
  nombre='Rutina en casa · 4 semanas', slug='rutina-casa',
  semanas_por_fase=[2, 2],
  portada_titulo='RUTINA<br>EN CASA', portada_sub='4 SEMANAS',
  portada_desc='Cuerpo completo con tu peso, una silla y una mochila. Cuatro semanas para agarrar el hábito y empezar a progresar sin salir de casa.',
  chips=['3 DÍAS / SEMANA', 'SIN EQUIPO'],
  semana=[('L', 'DÍA A'), ('M', ''), ('M', 'DÍA B'), ('J', ''), ('V', 'DÍA C'), ('S', ''), ('D', '')],
  semana_texto='Deja <b>al menos un día entre sesiones</b>. Haz siempre A, B y C en ese orden; si un día no puedes, sigue con el que te toca.',
  extras=[tu_espacio],
  sin_descarga=True,
  calent_tag='+ SERIE DE PRUEBA',
  reglas=[
    ('Regla base', 'Cuando completes <b>todas las series en el tope del rango</b> con el RIR indicado, la siguiente semana haz 1 o 2 reps más o agrega peso a la mochila.'),
    ('Si no llegas', 'Si no llegas al mínimo del rango, repite el mismo objetivo la siguiente semana. Si un ejercicio no te sale, usa la versión más fácil de la nota.'),
    ('Al cambiar de fase', 'En la semana 3 los ejercicios cambian a versiones más difíciles. Empieza en la parte baja del rango y desde ahí sube.'),
    ('Constancia', 'Llegar a los 3 días cada semana vale más que hacer muchas reps un solo día.'),
  ],
  recuerda='<li>Anota en cada semana las reps que hiciste en cada serie (o el peso de la mochila).</li><li>Todas las series en el tope del rango con el RIR indicado = suma reps o peso a la mochila.</li>',
  cierre_txt='Compara tus reps de la semana 1 con las de la semana 4.',
  calentamiento=[
    ('3 min', 'General', 'Marcha en el lugar subiendo rodillas, jumping jacks suaves o subir y bajar un escalón.'),
    ('4 min', 'Movilidad', 'Sentadilla profunda con pausa de 3 s (5) · bisagra de cadera con las manos en la cintura (8) · círculos de brazos (10 por lado) · gato-camello (8).'),
    ('3 min', 'Activación', 'Puente de glúteo (12) · lagartijas en la pared (10).'),
    ('Serie', 'De prueba', 'En el primer ejercicio del día haz 6 reps tranquilas antes de tus series de trabajo.'),
  ],
  ofertas=[
    ('TU SIGUIENTE PASO EN CASA', 'CASA CON MANCUERNAS · 8 SEMANAS', 'Con un par de mancuernas y la misma silla, 8 semanas en 3 niveles. Comenta <b>MANCUERNAS</b>.'),
    ('PARA SEGUIR EN EQUIPO', 'TEAM AR', 'Rutinas nuevas cada mes en la app y un grupo que no te deja aflojar. Comenta <b>TEAM</b>.'),
    ('SI QUIERES QUE LO HAGAMOS JUNTOS', 'ASESORÍA 1 A 1', 'Plan de entrenamiento y alimentación hecho para ti en la app Feast, con seguimiento cada semana. Por haber terminado la rutina tienes un <b>descuento en tu primer mes</b>: mándame <b>CASA4</b> por DM.'),
  ],
)

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Quieres empezar a entrenar en casa sin equipo, o llevas tiempo sin hacer ejercicio y quieres retomar.', dur='30–40 MIN',
  fases=[
   ('Base', 'Aprende cada movimiento y agarra el ritmo de 3 días por semana.', [
     ('Día A', [
       ('Sentadilla con peso corporal', 'Talones apoyados, baja controlado', '3', '12–15', '3', '1 min', None),
       ('Lagartijas inclinadas en la silla', 'Cuerpo en línea recta', '3', '8–12', '2', '1 min', None),
       ('Remo inclinado con mochila', 'Mochila con las dos manos, jala hacia el abdomen', '3', '12–15', '2', '1 min', None),
       ('Puente de glúteo', 'Pausa de 1 s arriba', '3', '15', '2', '1 min', None),
       ('Plancha frontal', 'Segundos; en rodillas si hace falta', '2', '20–30 s', '—', '1 min', 'A'),
       ('Superman', 'Brazos y piernas arriba, pausa de 1 s', '2', '10', '—', '1 min', 'A')]),
     ('Día B', [
       ('Zancada hacia atrás', 'Reps por pierna, apóyate en la pared si hace falta', '3', '8–10', '2', '1 min', None),
       ('Press de hombro con mochila', 'Sentado en la silla, abdomen firme', '3', '12', '2', '1 min', None),
       ('Peso muerto rumano con mochila', 'Espalda neutra, baja en 3 s', '3', '12–15', '2', '1 min', None),
       ('Fondos en la silla con rodillas dobladas', 'Baja solo hasta donde te sientas estable', '2', '8–10', '2', '1 min', None),
       ('Elevación de talones', 'En un escalón, pausa de 1 s arriba', '2', '15', '2', '45 s', None),
       ('Dead bug', 'Reps por lado, espalda baja pegada al piso', '2', '8', '—', '45 s', None)]),
     ('Día C', [
       ('Sentadilla a la silla con pausa', 'Toca la silla 1 s y sube', '3', '12', '2', '1 min', None),
       ('Lagartijas inclinadas en la silla', 'Baja en 2 s', '3', '8–12', '2', '1 min', None),
       ('Remo a una mano con mochila', 'Reps por lado, mano libre en la silla', '3', '12', '2', '1 min', None),
       ('Step up a un escalón', 'Reps por pierna, sube sin impulso', '2', '10', '2', '1 min', None),
       ('Puente de glúteo a una pierna', 'Reps por pierna', '2', '8–10', '2', '1 min', None),
       ('Plancha lateral', 'Segundos por lado; en rodillas si hace falta', '2', '20 s', '—', '45 s', None)])]),
   ('Progresión', 'Versiones más difíciles de los mismos movimientos. Usa la mochila cuando el rango te quede corto.', [
     ('Día A', [
       ('Sentadilla con mochila al pecho', 'Abrázala, baja en 3 s', '3', '12–15', '2', '1 min', None),
       ('Lagartijas', 'En el piso; inclinadas en la silla si no salen 6', '3', '6–12', '1–2', '1 min', None),
       ('Remo inclinado con mochila', 'Pausa de 1 s arriba', '3', '12–15', '1–2', '1 min', None),
       ('Hip thrust con hombros en la silla', 'Mochila en la cadera, pausa de 1 s', '3', '12–15', '1–2', '1 min', None),
       ('Plancha frontal', 'Segundos', '3', '30–40 s', '—', '1 min', 'A'),
       ('Superman', 'Pausa de 2 s arriba', '3', '12', '—', '1 min', 'A')]),
     ('Día B', [
       ('Sentadilla búlgara con el pie atrás en la silla', 'Reps por pierna, mano en la pared si hace falta', '3', '8–10', '1–2', '1 min', None),
       ('Press de hombro con mochila', 'De pie, glúteo y abdomen firmes', '3', '10–12', '1–2', '1 min', None),
       ('Peso muerto rumano a una pierna', 'Reps por pierna, mochila en la mano contraria', '3', '8–10', '1–2', '1 min', None),
       ('Fondos en la silla', 'Piernas más estiradas si sale fácil', '3', '8–12', '1–2', '1 min', None),
       ('Elevación de talones a una pierna', 'Reps por pierna, en un escalón', '2', '10–12', '1–2', '45 s', None),
       ('Dead bug', 'Reps por lado, baja en 3 s', '3', '10', '—', '45 s', None)]),
     ('Día C', [
       ('Sentadilla en 1½', 'Bajas, subes a la mitad, bajas y subes', '3', '10', '1–2', '1 min', None),
       ('Lagartijas con bajada lenta', 'Baja en 3 s; inclinadas si hace falta', '3', '6–10', '1–2', '1 min', None),
       ('Remo a una mano con mochila', 'Reps por lado, pausa de 1 s arriba', '3', '12–15', '1–2', '1 min', None),
       ('Step up a la silla', 'Reps por pierna, silla contra la pared', '3', '10', '1–2', '1 min', None),
       ('Hip thrust a una pierna en la silla', 'Reps por pierna', '3', '10', '1–2', '1 min', None),
       ('Plancha lateral', 'Segundos por lado', '3', '30 s', '—', '45 s', None)])]),
  ]),
}

generar(PROG, NIVELES)
