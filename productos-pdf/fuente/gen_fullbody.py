# «Full Body 3 días · 8 semanas» en 3 niveles · fases de 3, 3 y 2 semanas (la 8 es descarga).
# Uso: cd productos-pdf/fuente && python3 gen_fullbody.py && for n in principiante intermedio avanzado; do node render.js full-body-$n.html ../full-body-8-semanas-$n.pdf; done
from programa import generar

PROG = dict(
  nombre='Full Body 3 días · 8 semanas', slug='full-body',
  semanas_por_fase=[3, 3, 2],
  portada_titulo='FULL<br>BODY', portada_sub='3 DÍAS · 8 SEMANAS',
  portada_desc='Cuerpo completo en cada sesión, 3 días por semana y 3 fases con progresión. Para cuando tienes poco tiempo y quieres que cada día cuente.',
  chips=['3 DÍAS / SEMANA', '3 FASES'],
  semana=[('L', 'DÍA A'), ('M', ''), ('M', 'DÍA B'), ('J', ''), ('V', 'DÍA C'), ('S', ''), ('D', '')],
  semana_texto='Deja <b>al menos un día entre sesiones</b> (lunes, miércoles y viernes, o martes, jueves y sábado). Haz siempre A, B y C en ese orden.',
  calentamiento=[
    ('5 min', 'General', 'Caminadora inclinada, bici o remadora a ritmo cómodo. La idea es subir la temperatura, no cansarte.'),
    ('3 min', 'Movilidad', 'Sentadilla profunda con pausa de 3 s (5) · bisagra de cadera con palo (8) · círculos de brazos (10 por lado) · rotación torácica (6 por lado).'),
    ('2 min', 'Activación', 'Puente de glúteo (12) · face pull con banda (15) · lagartijas inclinadas (8).'),
    ('Series', 'Aproximación', 'En el primer ejercicio del día: 8 reps con ~50% de tu peso de trabajo, 5 reps con ~70% y 2 reps con ~85%. Después, tus series de trabajo.'),
  ],
  ofertas=[
    ('PARA QUIEN TERMINÓ EL PROGRAMA', 'ASESORÍA 1 A 1', 'Tu siguiente bloque armado para ti, con tu alimentación y seguimiento cada semana en la app Feast. Por haber terminado Full Body tienes un <b>descuento en tu primer mes</b>: mándame <b>FULLBODY8</b> por DM.'),
    ('PARA SEGUIR EN EQUIPO', 'TEAM AR', 'Rutinas nuevas cada mes en la app y un grupo que no te deja aflojar. Comenta <b>TEAM</b>.'),
    ('SI AHORA TIENES 4 DÍAS', 'GLÚTEO 12 + TORSO Y BRAZOS 10', '2 días de pierna y 2 de torso. Comenta <b>GLUTEO</b> o <b>TORSO</b>.'),
  ],
)

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Llevas menos de 6 meses entrenando o vienes regresando después de mucho tiempo.', dur='45–55 MIN',
  fases=[
   ('Técnica y volumen', 'Aprende cada movimiento con calma. El peso sube solo cuando la técnica ya está.', [
     ('Día A', [
       ('Sentadilla goblet con mancuerna', 'Talones apoyados, baja controlado', '3', '10–12', '3', '2 min', None),
       ('Press de pecho en máquina', 'Hombros atrás y abajo', '3', '10–12', '3', '1:30', None),
       ('Jalón al pecho', 'Lleva la barra a la parte alta del pecho', '3', '10–12', '2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Espalda neutra, baja en 3 s', '2', '10–12', '3', '2 min', None),
       ('Elevación lateral con mancuernas', '', '2', '12–15', '2', '1 min', 'A'),
       ('Plancha frontal', 'Segundos en vez de reps', '2', '30 s', '—', '1 min', 'A')]),
     ('Día B', [
       ('Prensa 45°', 'Rango que controles sin despegar la cadera', '3', '12', '2', '2 min', None),
       ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '10–12', '2', '1:30', None),
       ('Remo sentado en máquina', 'Pecho alto, sin balancearte', '3', '10–12', '2', '1:30', None),
       ('Hip thrust en máquina', 'Pausa de 1 s arriba', '2', '12', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '2', '12', '2', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', 'Codos pegados', '2', '12', '2', '1 min', 'A')]),
     ('Día C', [
       ('Zancada hacia atrás con mancuernas', 'Reps por pierna', '2', '10', '2', '1:30', None),
       ('Press de hombro en máquina', '', '3', '10–12', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, apoyado en banco', '3', '10–12', '2', '1:30', None),
       ('Curl femoral sentado', '', '2', '12–15', '2', '1 min', None),
       ('Aperturas en máquina', '', '2', '12–15', '2', '1 min', None),
       ('Dead bug', 'Reps por lado, espalda baja pegada al piso', '2', '8', '—', '1 min', None)])]),
   ('Más carga', 'Bajan las repeticiones y sube el peso. Anota todo para saber cuándo subir.', [
     ('Día A', [
       ('Sentadilla en máquina Smith', 'Pies un poco al frente', '3', '8–10', '2', '2 min', None),
       ('Press de banca con mancuernas', '', '3', '8–10', '2', '2 min', None),
       ('Jalón al pecho', '', '3', '8–10', '2', '1:30', None),
       ('Peso muerto rumano con mancuernas', 'Baja en 3 s', '3', '8–10', '2', '2 min', None),
       ('Elevación lateral con mancuernas', '', '2', '12', '1–2', '1 min', None)]),
     ('Día B', [
       ('Prensa 45°', '', '3', '10', '2', '2 min', None),
       ('Press inclinado en máquina', '', '3', '8–10', '2', '1:30', None),
       ('Remo sentado en máquina', '', '3', '8–10', '2', '1:30', None),
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '3', '10', '2', '2 min', None),
       ('Curl con barra EZ', '', '2', '10', '1–2', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', '', '2', '10–12', '1–2', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla goblet con mancuerna', '', '3', '8–10', '2', '2 min', None),
       ('Press de hombro sentado con mancuernas', '', '3', '8–10', '2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8–10', '2', '1:30', None),
       ('Curl femoral sentado', '', '3', '10–12', '1–2', '1 min', None),
       ('Face pull en polea', 'Jala hacia la frente, codos altos', '2', '12–15', '2', '1 min', None)])]),
   ('Intensificación', 'Menos reps, más esfuerzo por serie. La semana 8 es de descarga.', [
     ('Día A', [
       ('Sentadilla en máquina Smith', '', '3', '6–8', '1–2', '2:30', None),
       ('Press de banca con mancuernas', '', '3', '6–8', '1–2', '2 min', None),
       ('Jalón al pecho', '', '3', '8', '1', '1:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '8', '1–2', '2 min', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '3', '12', '0–1', '1 min', None)]),
     ('Día B', [
       ('Prensa 45°', '', '3', '8–10', '1–2', '2 min', None),
       ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '6–8', '1–2', '2 min', None),
       ('Remo sentado en máquina', 'Pausa de 1 s con el pecho alto', '3', '8', '1', '1:30', None),
       ('Hip thrust con barra', 'Pausa de 2 s arriba', '3', '8', '1', '2 min', None),
       ('Curl con barra EZ', '', '2', '10', '0–1', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', '', '2', '10', '0–1', '1 min', 'A')]),
     ('Día C', [
       ('Zancada caminando con mancuernas', 'Reps por pierna', '3', '10', '1–2', '1:30', None),
       ('Press de hombro sentado con mancuernas', '', '3', '8', '1–2', '1:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8', '1', '1:30', None),
       ('Curl femoral sentado', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8–10', '0–1', '1 min', None),
       ('Face pull en polea', '', '2', '15', '1', '1 min', None)])]),
  ]),
 'intermedio': dict(
  titulo='INTERMEDIO', quien='Llevas de 6 meses a 2 años entrenando y ya dominas sentadilla, press de banca, remo y rumano.', dur='55–65 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen moderado en rangos altos para afinar técnica y construir base.', [
     ('Día A', [
       ('Sentadilla con barra', 'Profundidad que controles', '3', '10–12', '2', '2:30', None),
       ('Press de banca con barra', 'Pies firmes, escápulas juntas', '3', '10–12', '2', '2 min', None),
       ('Jalón al pecho', '', '3', '10–12', '2', '1:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '10–12', '2', '2 min', None),
       ('Elevación lateral con mancuernas', '', '3', '15', '1', '1 min', None)]),
     ('Día B', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '3', '10–12', '2', '2 min', None),
       ('Press militar sentado con mancuernas', '', '3', '10–12', '2', '1:30', None),
       ('Remo inclinado con barra', 'Torso firme, sin rebote', '3', '10–12', '2', '2 min', None),
       ('Prensa 45°', '', '3', '12', '2', '1:30', None),
       ('Curl con barra EZ', '', '2', '12', '1–2', '1 min', 'A'),
       ('Press francés con barra EZ', 'Codos fijos', '2', '12', '1–2', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '10', '2', '2 min', None),
       ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '10–12', '2', '1:30', None),
       ('Dominadas asistidas o jalón', '', '3', '8–10', '2', '2 min', None),
       ('Curl femoral acostado', '', '3', '12', '1–2', '1 min', None),
       ('Face pull en polea', '', '2', '15', '1', '1 min', 'A'),
       ('Plancha lateral', 'Segundos por lado', '2', '30 s', '—', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 6 a 10 con más peso. Descansos completos en los básicos.', [
     ('Día A', [
       ('Sentadilla con barra', '', '4', '6–8', '2', '3 min', None),
       ('Press de banca con barra', '', '4', '6–8', '1–2', '2:30', None),
       ('Jalón al pecho', '', '3', '8–10', '1–2', '1:30', None),
       ('Peso muerto rumano con barra', '', '3', '8', '2', '2:30', None),
       ('Elevación lateral con mancuernas', '', '3', '12', '1', '1 min', None)]),
     ('Día B', [
       ('Hip thrust con barra', '', '3', '8', '1–2', '2:30', None),
       ('Press militar de pie con barra', 'Glúteo y abdomen firmes', '3', '6–8', '2', '2:30', None),
       ('Remo inclinado con barra', '', '3', '8', '1–2', '2 min', None),
       ('Prensa 45°', '', '3', '10', '1–2', '1:30', None),
       ('Curl con barra EZ', '', '3', '10', '1', '1 min', 'A'),
       ('Press francés con barra EZ', '', '3', '10', '1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '8', '1–2', '2 min', None),
       ('Press inclinado con mancuernas', '', '3', '8', '1–2', '2 min', None),
       ('Dominadas', 'Asistidas si no sacas 6', '3', '6–8', '1–2', '2:30', None),
       ('Curl femoral acostado', '', '3', '10', '1', '1 min', None),
       ('Face pull en polea', '', '2', '15', '1', '1 min', None)])]),
   ('Intensificación', 'Serie tope + respaldo y técnicas de intensidad. Semana 8: descarga.', [
     ('Día A', [
       ('Sentadilla · serie tope', 'La serie más pesada del día', '1', '5', '1', '3 min', None),
       ('Sentadilla · respaldo', 'Baja 10% la carga de la serie tope', '3', '6', '1–2', '2:30', None),
       ('Press de banca con barra', '', '3', '6', '1–2', '2:30', None),
       ('Jalón al pecho', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1:30', None),
       ('Peso muerto rumano con barra', '', '3', '6–8', '1–2', '2:30', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '3', '12', '0', '1 min', None)]),
     ('Día B', [
       ('Hip thrust con barra', 'Pausa de 2 s arriba', '3', '6–8', '1', '2:30', None),
       ('Press militar de pie con barra', '', '3', '6', '1–2', '2:30', None),
       ('Remo inclinado con barra', '', '3', '6–8', '1–2', '2 min', None),
       ('Prensa 45°', '', '2', '10–12', '1', '1:30', None),
       ('Curl con barra EZ', 'Última serie: baja 30% y sigue', '3', '8', '0', '1 min', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '0–1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '8', '0–1', '2 min', None),
       ('Press inclinado con mancuernas', 'Pausa de 1 s abajo', '3', '6–8', '1', '2 min', None),
       ('Dominadas', 'Con lastre si sacas más de 8', '3', '5–6', '1', '2:30', None),
       ('Curl femoral acostado', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1 min', None),
       ('Face pull en polea', '', '2', '15', '1', '1 min', None)])]),
  ]),
 'avanzado': dict(
  titulo='AVANZADO', quien='Llevas más de 2 años entrenando con constancia, registras tus cargas y tu técnica es sólida con peso.', dur='60–75 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen alto en rangos de 8 a 12 para construir base de trabajo.', [
     ('Día A', [
       ('Sentadilla con barra', 'Profundidad que controles', '4', '8–10', '2', '2:30', None),
       ('Press de banca con barra', 'Pies firmes, escápulas juntas', '4', '8–10', '2', '2:30', None),
       ('Dominadas', '', '3', '8–10', '1–2', '2 min', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '10', '2', '2 min', None),
       ('Elevación lateral con mancuernas', '', '3', '15', '1', '1 min', None)]),
     ('Día B', [
       ('Peso muerto convencional', 'Barra pegada a las piernas', '3', '6–8', '2', '3 min', None),
       ('Press militar de pie con barra', '', '3', '8–10', '2', '2 min', None),
       ('Remo inclinado con barra', '', '4', '10', '1–2', '2 min', None),
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '3', '10–12', '1–2', '2 min', None),
       ('Curl con barra EZ', '', '3', '12', '1', '1 min', 'A'),
       ('Press francés con barra EZ', '', '3', '12', '1', '1 min', 'A')]),
     ('Día C', [
       ('Sentadilla hack', '', '3', '10', '2', '2 min', None),
       ('Press inclinado con mancuernas', 'Banco a ~30°', '4', '10', '1–2', '2 min', None),
       ('Jalón al pecho', '', '3', '12', '1', '1:30', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '10', '1–2', '1:30', None),
       ('Curl femoral acostado', '', '3', '12', '1', '1 min', 'A'),
       ('Face pull en polea', '', '3', '15', '1', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 5 a 8. Prioriza subir carga en los básicos con la misma técnica.', [
     ('Día A', [
       ('Sentadilla con barra', '', '4', '5–6', '1–2', '3 min', None),
       ('Press de banca con barra', '', '4', '6', '1–2', '3 min', None),
       ('Dominadas con lastre', '', '4', '6–8', '1–2', '2:30', None),
       ('Peso muerto rumano con barra', '', '3', '8', '1–2', '2:30', None),
       ('Elevación lateral con mancuernas', '', '3', '12', '1', '1 min', None)]),
     ('Día B', [
       ('Peso muerto convencional', '', '4', '5', '2', '3 min', None),
       ('Press militar de pie con barra', '', '4', '6', '1–2', '2:30', None),
       ('Remo inclinado con barra', '', '4', '8', '1–2', '2 min', None),
       ('Hip thrust con barra', '', '3', '8', '1', '2 min', None),
       ('Curl con barra EZ', '', '3', '8', '1', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '1', '1:15', 'A')]),
     ('Día C', [
       ('Sentadilla hack', '', '3', '8', '1–2', '2:30', None),
       ('Press inclinado con mancuernas', '', '4', '8', '1–2', '2 min', None),
       ('Jalón al pecho', '', '3', '10', '1', '1:30', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '8', '1–2', '1:30', None),
       ('Curl femoral acostado', '', '3', '10', '1', '1 min', 'A'),
       ('Face pull en polea', '', '3', '15', '1', '1 min', 'A')])]),
   ('Intensificación', 'Series tope y técnicas de intensidad. Semana 8: descarga.', [
     ('Día A', [
       ('Sentadilla · serie tope', 'La serie más pesada del día', '1', '3–4', '1', '3 min', None),
       ('Sentadilla · respaldo', 'Baja 10% la carga de la serie tope', '3', '5', '1–2', '3 min', None),
       ('Press de banca · serie tope', 'La serie más pesada del día', '1', '4–5', '1', '3 min', None),
       ('Press de banca · respaldo', 'Baja 10% la carga de la serie tope', '3', '6', '1–2', '2:30', None),
       ('Dominadas con lastre', '', '3', '5', '1', '2:30', None),
       ('Peso muerto rumano con barra', '', '3', '6', '1–2', '2:30', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '3', '12', '0', '1 min', None)]),
     ('Día B', [
       ('Peso muerto · serie tope', 'La serie más pesada del día', '1', '3', '1', '3 min', None),
       ('Peso muerto · respaldo', 'Baja 10% la carga de la serie tope', '3', '5', '2', '3 min', None),
       ('Press militar de pie con barra', '', '3', '5', '1', '2:30', None),
       ('Remo inclinado con barra', '', '3', '6', '1', '2 min', None),
       ('Hip thrust con barra', 'Pausa de 2 s arriba', '3', '6–8', '1', '2 min', None),
       ('Curl con barra EZ', 'Última serie: baja 30% y sigue', '3', '8', '0', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '0–1', '1:15', 'A')]),
     ('Día C', [
       ('Sentadilla hack', '', '3', '6–8', '1', '2:30', None),
       ('Press inclinado con mancuernas', 'Pausa de 1 s abajo', '3', '6', '1', '2 min', None),
       ('Jalón al pecho', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1:30', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '6–8', '0–1', '1:30', None),
       ('Curl femoral acostado', '', '3', '8', '0–1', '1 min', 'A'),
       ('Face pull en polea', '', '3', '15', '1', '1 min', 'A')])]),
  ]),
}

generar(PROG, NIVELES)
