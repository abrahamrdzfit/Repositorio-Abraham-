# «Torso y Brazos 10 semanas» en 3 niveles · 2 días por semana · fases de 4, 3 y 3 semanas (la 10 es descarga).
# Uso: cd productos-pdf/fuente && python3 gen_torso.py && for n in principiante intermedio avanzado; do node render.js torso-brazos-$n.html ../torso-brazos-10-semanas-$n.pdf; done
from programa import generar

PROG = dict(
  nombre='Torso y Brazos 10 semanas', slug='torso-brazos',
  semanas_por_fase=[4, 3, 3],
  portada_titulo='TORSO<br>Y BRAZOS', portada_sub='10 SEMANAS',
  portada_desc='Pecho, espalda, hombro y brazo en 3 fases y 2 días por semana, con progresión de cargas. Cada día trae series, repeticiones, RIR, descansos y columnas para anotar tus cargas.',
  chips=['2 DÍAS / SEMANA', '3 FASES'],
  semana=[('L', ''), ('M', 'DÍA 1'), ('M', ''), ('J', ''), ('V', 'DÍA 2'), ('S', ''), ('D', '')],
  semana_texto='Deja <b>2 o 3 días entre el Día 1 y el Día 2</b> (martes y viernes, lunes y jueves). Se combina con Glúteo 12 semanas: 2 días de pierna y 2 de torso.',
  calentamiento=[
    ('5 min', 'General', 'Remadora, elíptica o bici a ritmo cómodo. La idea es subir la temperatura, no cansarte.'),
    ('3 min', 'Movilidad de hombro', 'Círculos de brazos (10 por lado) · dislocaciones con banda o palo (10) · rotación torácica en cuatro puntos (6 por lado).'),
    ('2 min', 'Activación', 'Face pull con banda (15) · remo con banda (12) · lagartijas inclinadas (8).'),
    ('Series', 'Aproximación', 'En el primer ejercicio del día: 8 reps con ~50% de tu peso de trabajo, 5 reps con ~70% y 2 reps con ~85%. Después, tus series de trabajo.'),
  ],
  ofertas=[
    ('PARA QUIEN TERMINÓ EL PROGRAMA', 'ASESORÍA 1 A 1', 'Tu siguiente bloque armado para ti, con tu alimentación y seguimiento cada semana en la app Feast. Por haber terminado Torso y Brazos tienes un <b>descuento en tu primer mes</b>: mándame <b>TORSO10</b> por DM.'),
    ('PARA COMPLETAR LA SEMANA', 'GLÚTEO 12 SEMANAS', 'Se combina con este programa: 2 días de pierna y 2 de torso. Comenta <b>GLUTEO</b>.'),
    ('PARA SEGUIR EN EQUIPO', 'TEAM AR', 'Rutinas nuevas cada mes en la app y un grupo que no te deja aflojar. Comenta <b>TEAM</b>.'),
  ],
)

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Llevas menos de 6 meses entrenando o todavía estás aprendiendo los press y los remos.', dur='45–55 MIN',
  fases=[
   ('Técnica y volumen', 'Aprende cada movimiento con calma. El peso sube solo cuando la técnica ya está.', [
     ('Día 1', [
       ('Press de pecho en máquina', 'Hombros atrás y abajo', '3', '10–12', '3', '2 min', None),
       ('Jalón al pecho', 'Lleva la barra a la parte alta del pecho', '3', '10–12', '3', '2 min', None),
       ('Press de hombro en máquina', '', '2', '10–12', '2', '1:30', None),
       ('Remo sentado en máquina', 'Pecho alto, sin balancearte', '3', '10–12', '2', '1:30', None),
       ('Curl de bíceps con mancuernas', '', '2', '12–15', '2', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', 'Codos pegados', '2', '12–15', '2', '1 min', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '10–12', '3', '2 min', None),
       ('Remo con mancuerna a una mano', 'Reps por lado, apoyado en banco', '3', '10–12', '2', '1:30', None),
       ('Elevación lateral con mancuernas', 'Sube hasta la altura del hombro', '3', '12–15', '2', '1 min', None),
       ('Aperturas en máquina', '', '2', '12–15', '2', '1 min', None),
       ('Curl martillo con mancuernas', '', '2', '12', '2', '1 min', 'A'),
       ('Extensión sobre la cabeza con mancuerna', 'Sentado, con las dos manos', '2', '12', '2', '1 min', 'A')])]),
   ('Más carga', 'Bajan las repeticiones y sube el peso. Anota todo para saber cuándo subir.', [
     ('Día 1', [
       ('Press de banca con mancuernas', '', '3', '8–10', '2', '2 min', None),
       ('Jalón al pecho', '', '3', '8–10', '2', '2 min', None),
       ('Press de hombro sentado con mancuernas', '', '3', '8–10', '2', '1:30', None),
       ('Remo sentado en máquina', '', '3', '8–10', '2', '1:30', None),
       ('Curl con barra EZ', '', '2', '10', '1–2', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', '', '2', '10–12', '1–2', '1 min', 'A')]),
     ('Día 2', [
       ('Press inclinado en máquina', '', '3', '8–10', '2', '2 min', None),
       ('Remo con mancuernas con pecho apoyado', 'Banco inclinado', '3', '8–10', '2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '12', '1–2', '1 min', None),
       ('Face pull en polea', 'Jala hacia la frente, codos altos', '2', '12–15', '2', '1 min', None),
       ('Curl inclinado con mancuernas', '', '2', '10', '1–2', '1 min', 'A'),
       ('Extensión sobre la cabeza con cuerda', '', '2', '10–12', '1–2', '1 min', 'A')])]),
   ('Intensificación', 'Menos reps, más esfuerzo por serie. La semana 10 es de descarga.', [
     ('Día 1', [
       ('Press de banca con mancuernas', '', '3', '6–8', '1–2', '2:30', None),
       ('Jalón al pecho', '', '3', '6–8', '1–2', '2 min', None),
       ('Press de hombro en máquina', '', '3', '8', '1–2', '1:30', None),
       ('Remo sentado en máquina', 'Pausa de 1 s con el pecho alto', '3', '8', '1', '1:30', None),
       ('Curl con barra EZ', 'Última serie: baja 30% y sigue', '3', '8–10', '0–1', '1 min', 'A'),
       ('Extensión de tríceps en polea con cuerda', 'Última serie: baja 30% y sigue', '3', '10', '0–1', '1 min', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '6–8', '1–2', '2:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8', '1–2', '1:30', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '3', '12–15', '0–1', '1 min', None),
       ('Face pull en polea', '', '2', '15', '1', '1 min', None),
       ('Curl martillo con mancuernas', '', '3', '10', '1', '1 min', 'A'),
       ('Extensión sobre la cabeza con mancuerna', '', '3', '10', '1', '1 min', 'A')])]),
  ]),
 'intermedio': dict(
  titulo='INTERMEDIO', quien='Llevas de 6 meses a 2 años entrenando y ya dominas press de banca, remo y press militar.', dur='55–65 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen moderado en rangos altos para afinar técnica y construir base.', [
     ('Día 1', [
       ('Press de banca con barra', 'Pies firmes, escápulas juntas', '4', '10–12', '2', '2:30', None),
       ('Remo inclinado con barra', 'Torso firme, sin rebote', '3', '10–12', '2', '2 min', None),
       ('Press militar sentado con mancuernas', '', '3', '10–12', '2', '1:30', None),
       ('Jalón al pecho agarre neutro', '', '3', '12', '2', '1:30', None),
       ('Curl con barra EZ', '', '3', '12', '1–2', '1 min', 'A'),
       ('Press francés con barra EZ', 'Codos fijos', '3', '12', '1–2', '1 min', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Banco a ~30°', '4', '10–12', '2', '2 min', None),
       ('Dominadas asistidas o jalón al pecho', '', '3', '10–12', '2', '2 min', None),
       ('Remo con mancuernas con pecho apoyado', '', '3', '12', '1–2', '1:30', None),
       ('Elevación lateral en polea', 'Reps por lado', '3', '15', '1', '1 min', None),
       ('Curl inclinado con mancuernas', '', '3', '12', '1–2', '1 min', 'A'),
       ('Extensión sobre la cabeza con cuerda', '', '3', '12', '1–2', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 6 a 10 con más peso. Descansos completos en los básicos.', [
     ('Día 1', [
       ('Press de banca con barra', '', '4', '6–8', '1–2', '3 min', None),
       ('Remo inclinado con barra', '', '4', '6–8', '2', '2:30', None),
       ('Press militar de pie con barra', 'Glúteo y abdomen firmes', '3', '6–8', '2', '2:30', None),
       ('Jalón al pecho', '', '3', '8–10', '1–2', '1:30', None),
       ('Curl con barra EZ', '', '3', '8–10', '1', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8–10', '1', '1:15', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', '', '4', '6–8', '1–2', '2:30', None),
       ('Dominadas', 'Asistidas si no sacas 6', '3', '6–8', '1–2', '2:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8–10', '1–2', '1:30', None),
       ('Elevación lateral con mancuernas', '', '3', '10–12', '1', '1 min', None),
       ('Curl martillo con mancuernas', '', '3', '8–10', '1', '1:15', 'A'),
       ('Fondos en paralelas o en máquina', '', '3', '8–10', '1', '1:15', 'A')])]),
   ('Intensificación', 'Serie tope + respaldo y técnicas de intensidad. Semana 10: descarga.', [
     ('Día 1', [
       ('Press de banca · serie tope', 'La serie más pesada del día', '1', '5', '1', '3 min', None),
       ('Press de banca · respaldo', 'Baja 10% la carga de la serie tope', '3', '6–8', '1–2', '2:30', None),
       ('Remo inclinado con barra', '', '3', '6–8', '1–2', '2:30', None),
       ('Press militar de pie con barra', '', '3', '6', '1–2', '2:30', None),
       ('Jalón al pecho', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1:30', None),
       ('Curl con barra EZ', 'Última serie: baja 30% y sigue', '3', '8', '0', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '0–1', '1:15', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Pausa de 1 s abajo', '3', '6–8', '1', '2:30', None),
       ('Dominadas', 'Con lastre si sacas más de 8', '3', '5–6', '1', '2:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8', '1', '1:30', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '3', '12', '0', '1 min', None),
       ('Curl inclinado con mancuernas', '', '3', '10', '0–1', '1 min', 'A'),
       ('Extensión sobre la cabeza con cuerda', 'Última serie: baja 30% y sigue', '3', '10', '0', '1 min', 'A')])]),
  ]),
 'avanzado': dict(
  titulo='AVANZADO', quien='Llevas más de 2 años entrenando con constancia, registras tus cargas y tu técnica es sólida con peso.', dur='60–75 MIN',
  fases=[
   ('Técnica y volumen', 'Alto volumen en rangos de 10 a 15 para construir base de trabajo.', [
     ('Día 1', [
       ('Press de banca con barra', 'Pies firmes, escápulas juntas', '4', '10–12', '2', '2:30', None),
       ('Remo inclinado con barra', '', '4', '10–12', '2', '2 min', None),
       ('Press militar sentado con mancuernas', '', '3', '10–12', '1–2', '1:30', None),
       ('Jalón al pecho', '', '3', '12', '1–2', '1:30', None),
       ('Aperturas en polea', '', '3', '15', '1', '1 min', None),
       ('Curl con barra EZ', '', '3', '12', '1', '1 min', 'A'),
       ('Press francés con barra EZ', '', '3', '12', '1', '1 min', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Banco a ~30°', '4', '10–12', '2', '2 min', None),
       ('Dominadas', '', '4', '8–10', '1–2', '2 min', None),
       ('Remo con mancuernas con pecho apoyado', '', '3', '12', '1', '1:30', None),
       ('Elevación lateral en polea', 'Reps por lado', '4', '15', '1', '1 min', None),
       ('Face pull en polea', '', '3', '15', '1', '1 min', None),
       ('Curl inclinado con mancuernas', '', '3', '12', '1', '1 min', 'A'),
       ('Extensión sobre la cabeza con cuerda', '', '3', '12', '1', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 6 a 10. Prioriza subir carga en los básicos con la misma técnica.', [
     ('Día 1', [
       ('Press de banca con barra', '', '5', '6–8', '1–2', '3 min', None),
       ('Remo inclinado con barra', '', '4', '6–8', '1–2', '2:30', None),
       ('Press militar de pie con barra', '', '4', '6–8', '1–2', '2:30', None),
       ('Jalón al pecho', '', '3', '8–10', '1', '1:30', None),
       ('Curl con barra EZ', '', '3', '8', '1', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '1', '1:15', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', '', '4', '6–8', '1–2', '2:30', None),
       ('Dominadas con lastre', '', '4', '6–8', '1–2', '2:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8', '1', '1:30', None),
       ('Elevación lateral con mancuernas', '', '4', '10–12', '1', '1 min', None),
       ('Curl martillo con mancuernas', '', '3', '8–10', '1', '1:15', 'A'),
       ('Fondos en paralelas con lastre', '', '3', '8–10', '1', '1:15', 'A')])]),
   ('Intensificación', 'Series tope, pausas y técnicas de intensidad. Semana 10: descarga.', [
     ('Día 1', [
       ('Press de banca · serie tope', 'La serie más pesada del día', '1', '4–5', '1', '3 min', None),
       ('Press de banca · respaldo', 'Baja 10% la carga de la serie tope', '4', '6', '1–2', '2:30', None),
       ('Remo inclinado con barra', '', '4', '6', '1–2', '2:30', None),
       ('Press militar de pie con barra', '', '3', '6', '1', '2:30', None),
       ('Jalón al pecho', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1:30', None),
       ('Curl con barra EZ', 'Última serie: baja 30% y sigue', '3', '8', '0', '1:15', 'A'),
       ('Press francés con barra EZ', '', '3', '8', '0–1', '1:15', 'A')]),
     ('Día 2', [
       ('Press inclinado con mancuernas', 'Pausa de 1 s abajo', '4', '6', '1', '2:30', None),
       ('Dominadas con lastre · serie tope', 'La serie más pesada del día', '1', '4–5', '1', '3 min', None),
       ('Dominadas con lastre · respaldo', 'Baja 10% el lastre', '3', '6', '1–2', '2:30', None),
       ('Remo con mancuerna a una mano', 'Reps por lado', '3', '8', '1', '1:30', None),
       ('Elevación lateral con mancuernas', 'Última serie: baja 30% y sigue', '4', '12', '0', '1 min', None),
       ('Curl inclinado con mancuernas', '', '3', '10', '0–1', '1 min', 'A'),
       ('Extensión sobre la cabeza con cuerda', 'Última serie: baja 30% y sigue', '3', '10', '0', '1 min', 'A')])]),
  ]),
}

generar(PROG, NIVELES)
