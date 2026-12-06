# «Guía de técnica · 10 ejercicios clave» (palabra TECNICA, Hotmart).
# Una página por ejercicio: preparación, ejecución, errores comunes, señales clave y variantes.
# Uso: cd productos-pdf/fuente && python3 gen_tecnica.py && node render.js tecnica.html ../guia-tecnica-10-ejercicios.pdf
from programa import _css, HEADER, _footer

PROG = dict(nombre='Guía de técnica · 10 ejercicios')

# Sin afirmaciones de qué músculo trabaja más: solo técnica, control y estabilidad.
EJ = [
 dict(n='Sentadilla con barra', patron='Sentadilla', equipo='Barra y rack',
  idea='Bajar con el torso firme y los pies bien plantados, y subir empujando el piso con todo el pie.',
  prep=[('Barra', 'En el rack a la altura del pecho. Métete debajo y apóyala en la parte alta de la espalda, no en el cuello.'),
        ('Agarre', 'Manos un poco más abiertas que los hombros, codos apuntando hacia abajo y la espalda alta apretada.'),
        ('Pies', 'Saca la barra con dos pasos cortos. Pies al ancho de hombros o un poco más, puntas ligeramente hacia afuera.')],
  ejec=[('Respira y aprieta', 'Toma aire hacia el abdomen y apriétalo como si te fueran a empujar. Mantenlo durante la bajada.'),
        ('Baja', 'Cadera y rodillas se doblan al mismo tiempo. Rodillas en la dirección de las puntas de los pies.'),
        ('Profundidad', 'Baja hasta donde mantengas la espalda neutra y los talones en el piso.'),
        ('Sube', 'Empuja el piso con todo el pie; la cadera y el pecho suben juntos. Suelta el aire al terminar.')],
  errores=[('Rodillas hacia adentro', 'Piensa en abrir el piso con los pies. Si pasa con el peso, baja la carga.'),
           ('Se levantan los talones', 'Abre un poco la postura o trabaja la movilidad de tobillo; reparte el peso en todo el pie.'),
           ('La cadera sube primero', 'Sube pecho y cadera al mismo tiempo. Suele pasar con demasiado peso.'),
           ('Rebotar abajo', 'Controla la bajada en 2 o 3 segundos y cambia de dirección sin rebote.')],
  cues=['Pecho alto, abdomen apretado.', 'Rodillas siguen a los pies.', 'Empuja el piso.'],
  facil='Sentadilla goblet con mancuerna o sentadilla a un banco.', dificil='Pausa de 2 s abajo o bajada en 3–4 s.'),
 dict(n='Peso muerto rumano', patron='Bisagra de cadera', equipo='Barra o mancuernas',
  idea='Llevar la cadera hacia atrás con la espalda neutra y la barra pegada a las piernas, y volver apretando la cadera hacia adelante.',
  prep=[('Inicio', 'De pie con la barra en las manos, al ancho de hombros, brazos estirados.'),
        ('Pies', 'Al ancho de cadera, rodillas ligeramente dobladas y fijas en ese ángulo.'),
        ('Espalda', 'Hombros hacia atrás y abajo, mirada al frente y un poco abajo.')],
  ejec=[('Cadera atrás', 'Empuja la cadera hacia atrás como si cerraras una puerta con ella. El torso se inclina solo.'),
        ('Barra pegada', 'La barra baja rozando los muslos. Si se separa, se carga la espalda baja.'),
        ('Hasta dónde', 'Baja hasta sentir tensión atrás de las piernas sin que la espalda se redondee; casi siempre a media espinilla.'),
        ('Regresa', 'Lleva la cadera hacia adelante hasta quedar derecho, sin echarte hacia atrás.')],
  errores=[('Espalda redondeada', 'Baja menos y reduce el peso. El rango lo marca tu espalda neutra.'),
           ('Doblar mucho las rodillas', 'Se vuelve sentadilla. Rodillas suaves y fijas; el movimiento es de cadera.'),
           ('Barra lejos del cuerpo', 'Activa la espalda alta como si apretaras algo en las axilas.'),
           ('Hiperextender arriba', 'Termina derecho, con glúteo apretado y costillas abajo.')],
  cues=['Cadera atrás, no abajo.', 'Barra pegada a las piernas.', 'Espalda neutra todo el tiempo.'],
  facil='Bisagra con un palo de escoba en la espalda, luego con mancuernas ligeras.', dificil='Bajada en 4 s o rumano a una pierna.'),
 dict(n='Hip thrust', patron='Extensión de cadera', equipo='Barra y banca',
  idea='Subir la cadera hasta quedar en línea con el torso, con la barbilla abajo y las costillas controladas.',
  prep=[('Banca', 'Recarga la parte baja de los omóplatos en el borde de una banca firme o pegada a la pared.'),
        ('Barra', 'Sobre el hueso de la cadera, con un cojín o toalla. Sujétala con las dos manos.'),
        ('Pies', 'Al ancho de cadera. Arriba, la espinilla queda casi vertical; ajusta la distancia hasta lograrlo.')],
  ejec=[('Posición', 'Mirada al frente y barbilla hacia el pecho todo el movimiento.'),
        ('Sube', 'Empuja con los talones y sube la cadera hasta que hombros, cadera y rodillas queden en línea.'),
        ('Pausa', 'Aprieta 1 segundo arriba sin arquear la espalda baja.'),
        ('Baja', 'Controla hasta casi tocar el piso y repite sin perder la posición de los pies.')],
  errores=[('Arquear la espalda arriba', 'Costillas abajo y barbilla al pecho. Termina con la cadera, no con la espalda.'),
           ('Pies mal colocados', 'Si la espinilla no queda vertical arriba, acerca o aleja los pies.'),
           ('Mirar al techo', 'Mantén la mirada al frente; el torso y la cabeza se mueven juntos.'),
           ('Rango corto', 'Baja completo y sube completo. Si no puedes, baja el peso.')],
  cues=['Barbilla abajo.', 'Empuja con los talones.', 'Pausa arriba.'],
  facil='Puente de glúteo en el piso, luego hip thrust sin peso.', dificil='Pausa de 2 s arriba o hip thrust a una pierna.'),
 dict(n='Sentadilla búlgara', patron='Sentadilla a una pierna', equipo='Banca y mancuernas',
  idea='Bajar en línea recta con el pie de adelante bien plantado y el control del lado que trabaja.',
  prep=[('Banca', 'Empeine del pie de atrás apoyado en la banca, a la altura de la rodilla o más baja.'),
        ('Distancia', 'Da un paso largo adelante. Abajo, la rodilla de adelante no debe quedar muy detrás ni muy adelante del pie.'),
        ('Mancuernas', 'Una en cada mano a los lados. Si te cuesta el equilibrio, empieza sin peso y con una mano en la pared.')],
  ejec=[('Baja', 'Baja derecho, como un elevador, hasta que la rodilla de atrás quede cerca del piso.'),
        ('Pie de adelante', 'Todo el pie apoyado; el talón no se despega.'),
        ('Sube', 'Empuja con el pie de adelante. El de atrás solo te da equilibrio.'),
        ('Termina', 'Todas las reps de un lado y luego cambia. Empieza por el lado que te cuesta más.')],
  errores=[('Perder el equilibrio', 'Apoya una mano en la pared o en un rack hasta dominarla.'),
           ('Talón despegado', 'Aleja un poco el pie de adelante.'),
           ('Rodilla hacia adentro', 'Rodilla en la dirección de la punta del pie, en toda la repetición.'),
           ('Empujar con la pierna de atrás', 'Relájala; si duele el empeine, baja la altura de la banca.')],
  cues=['Baja como elevador.', 'Todo el pie de adelante en el piso.', 'Controla la bajada.'],
  facil='Zancada estática con los dos pies en el piso.', dificil='Bajada en 3 s, reps de 1½ o pie de adelante sobre un disco.'),
 dict(n='Prensa 45°', patron='Empuje de piernas', equipo='Máquina',
  idea='Mover la plataforma con control, sin despegar la cadera del respaldo y sin bloquear las rodillas.',
  prep=[('Asiento', 'Espalda y cadera pegadas al respaldo todo el tiempo.'),
        ('Pies', 'A la mitad de la plataforma, al ancho de cadera o de hombros, puntas ligeramente afuera.'),
        ('Seguros', 'Quita los seguros con las piernas casi estiradas y sujeta las agarraderas.')],
  ejec=[('Baja', 'Dobla las rodillas en 2 o 3 segundos, en la dirección de las puntas de los pies.'),
        ('Hasta dónde', 'Hasta antes de que la cadera se despegue del respaldo.'),
        ('Empuja', 'Con todo el pie, sin despegar los talones.'),
        ('Arriba', 'Piernas casi estiradas, sin bloquear las rodillas. Pon los seguros al terminar.')],
  errores=[('Se despega la cadera', 'Baja menos. Ese es tu rango por ahora.'),
           ('Bloquear las rodillas', 'Deja una flexión ligera arriba.'),
           ('Rango muy corto con mucho peso', 'Baja el peso y usa todo tu rango.'),
           ('Talones despegados', 'Sube un poco los pies en la plataforma.')],
  cues=['Cadera pegada al respaldo.', 'Baja en 2–3 s.', 'Sin bloquear arriba.'],
  facil='Menos peso y rango cómodo, con pausa abajo.', dificil='Pausa de 2 s abajo o prensa a una pierna.'),
 dict(n='Press de banca', patron='Empuje horizontal', equipo='Barra y banca',
  idea='Bajar la barra controlada al pecho con los omóplatos juntos y empujar sin despegar la cadera.',
  prep=[('Posición', 'Ojos debajo de la barra. Junta y baja los omóplatos como si los guardaras en la bolsa de atrás.'),
        ('Pies', 'Firmes en el piso. Cadera y cabeza apoyadas en la banca.'),
        ('Agarre', 'Un poco más abierto que los hombros, muñecas derechas y la barra en la base de la palma.')],
  ejec=[('Saca la barra', 'Con los brazos estirados llévala sobre los hombros. Pide ayuda si vas pesado.'),
        ('Baja', 'En 2 o 3 segundos, hacia la parte baja del pecho, con los codos a unos 45° del cuerpo.'),
        ('Toca', 'La barra toca el pecho sin rebotar.'),
        ('Empuja', 'Hacia arriba y un poco hacia atrás, a la posición de inicio, sin perder los omóplatos.')],
  errores=[('Codos muy abiertos', 'Llévalos a unos 45°; la barra baja más cerca de la parte baja del pecho.'),
           ('Rebotar en el pecho', 'Pausa ligera al tocar.'),
           ('Despegar la cadera', 'Glúteo en la banca todo el tiempo; empuja con las piernas sin subirla.'),
           ('Muñecas dobladas', 'Barra en la base de la palma, muñeca sobre el codo.')],
  cues=['Omóplatos juntos y abajo.', 'Codos a 45°.', 'Pies firmes.'],
  facil='Press de pecho en máquina o press con mancuernas.', dificil='Pausa de 2 s en el pecho o bajada en 3–4 s.'),
 dict(n='Press inclinado con mancuernas', patron='Empuje inclinado', equipo='Banca inclinable y mancuernas',
  idea='Banca a unos 30° para mejor estimulación y mayor rendimiento de la parte alta del pecho, con el mismo control que en la banca plana.',
  prep=[('Banca', 'Inclinada a unos 30°. Con más inclinación el ejercicio se parece más a un press de hombro.'),
        ('Subir las mancuernas', 'Siéntate con ellas sobre los muslos y súbelas con ayuda de las rodillas al recostarte.'),
        ('Posición', 'Omóplatos juntos y abajo, pies firmes, mancuernas a la altura del pecho.')],
  ejec=[('Empuja', 'Sube las mancuernas hasta tener los brazos casi estirados, sin chocarlas.'),
        ('Baja', 'En 2 o 3 segundos, con los codos a unos 45° del cuerpo.'),
        ('Hasta dónde', 'Hasta que las mancuernas queden a los lados del pecho, sin perder los omóplatos.'),
        ('Al terminar', 'Llévalas al pecho, sube las rodillas y siéntate con ellas. No las sueltes de lado.')],
  errores=[('Banca muy inclinada', 'Bájala a unos 30°.'),
           ('Codos muy abiertos', 'Llévalos a 45° del cuerpo.'),
           ('Perder los omóplatos arriba', 'Termina sin despegar los hombros de la banca.'),
           ('Bajar sin control', 'Baja en 2 o 3 segundos; si no puedes, baja el peso.')],
  cues=['Banca a 30°.', 'Omóplatos juntos.', 'Baja en 2–3 s.'],
  facil='Press inclinado en máquina.', dificil='Pausa de 1 s abajo o reps de 1½.'),
 dict(n='Jalón al pecho', patron='Jalón vertical', equipo='Polea alta',
  idea='Llevar la barra a la parte alta del pecho bajando los hombros, sin balancear el torso.',
  prep=[('Asiento', 'Ajusta el rodillo para que los muslos queden fijos debajo.'),
        ('Agarre', 'Un poco más abierto que los hombros, palmas al frente.'),
        ('Torso', 'Siéntate derecho con una inclinación ligera hacia atrás y el pecho alto.')],
  ejec=[('Inicia con los hombros', 'Baja los hombros lejos de las orejas antes de doblar los codos.'),
        ('Jala', 'Lleva los codos hacia abajo y hacia los costados hasta que la barra llegue a la parte alta del pecho.'),
        ('Pausa', 'Medio segundo abajo con el pecho alto.'),
        ('Regresa', 'Sube controlado hasta estirar los brazos y sentir los hombros subir.')],
  errores=[('Balancear el torso', 'Mantén la misma inclinación; si tienes que impulsarte, baja el peso.'),
           ('Jalar detrás de la nuca', 'Siempre al frente, a la parte alta del pecho.'),
           ('Hombros pegados a las orejas', 'Primero bájalos, luego jala.'),
           ('Rango corto', 'Estira completo arriba en cada rep.')],
  cues=['Hombros abajo primero.', 'Codos a los costados.', 'Pecho alto.'],
  facil='Jalón con agarre neutro o menos peso.', dificil='Pausa de 2 s abajo o dominadas asistidas.'),
 dict(n='Remo con mancuerna a una mano', patron='Jalón horizontal', equipo='Mancuerna y banca',
  idea='Jalar la mancuerna hacia la cadera con el torso quieto y sin girar.',
  prep=[('Apoyo', 'Mano y rodilla del mismo lado sobre la banca, o solo la mano con los dos pies en el piso.'),
        ('Espalda', 'Neutra y casi paralela al piso. Hombros a la misma altura.'),
        ('Mancuerna', 'Colgando debajo del hombro, brazo estirado.')],
  ejec=[('Jala', 'Lleva el codo hacia atrás, hacia la cadera, cerca del cuerpo.'),
        ('Arriba', 'La mancuerna llega a la altura de la cintura. Pausa de 1 segundo.'),
        ('Baja', 'Controla hasta estirar el brazo completo y sentir el hombro bajar.'),
        ('Lados', 'Todas las reps de un lado y luego cambia.')],
  errores=[('Girar el torso', 'Hombros y cadera de frente al piso. Si giras para subirla, baja el peso.'),
           ('Jalar con el bíceps', 'Piensa en llevar el codo atrás, no en subir la mano.'),
           ('Encoger el hombro', 'Hombro lejos de la oreja durante todo el movimiento.'),
           ('Espalda redondeada', 'Pecho al frente y espalda neutra antes de empezar.')],
  cues=['Codo hacia la cadera.', 'Torso quieto.', 'Estira completo abajo.'],
  facil='Remo sentado en máquina con apoyo en el pecho.', dificil='Pausa de 2 s arriba o bajada en 3 s.'),
 dict(n='Press militar', patron='Empuje vertical', equipo='Barra o mancuernas',
  idea='Subir el peso por encima de la cabeza con el abdomen y el glúteo firmes, sin arquear la espalda baja.',
  prep=[('Barra', 'A la altura de los hombros en el rack. Agarre un poco más abierto que los hombros.'),
        ('Pies', 'Al ancho de cadera. Aprieta el glúteo y el abdomen como en una plancha.'),
        ('Inicio', 'Barra apoyada arriba del pecho, codos ligeramente adelante de la barra.')],
  ejec=[('Despeja la cabeza', 'Lleva la cabeza un poco hacia atrás para dejar pasar la barra en línea recta.'),
        ('Empuja', 'Sube la barra recta. Cuando pase la frente, mete la cabeza debajo de ella.'),
        ('Arriba', 'Barra sobre la mitad del pie, brazos estirados, sin arquear la espalda.'),
        ('Baja', 'Controlada hasta la parte alta del pecho.')],
  errores=[('Arquear la espalda baja', 'Glúteo y abdomen apretados. Si no puedes, baja el peso o hazlo sentado con respaldo.'),
           ('Barra lejos de la cara', 'Sube en línea recta; mueve la cabeza, no la barra.'),
           ('Usar las piernas', 'Rodillas fijas: si te impulsas, es otro ejercicio.'),
           ('Codos muy atrás', 'Codos ligeramente adelante de la barra al iniciar.')],
  cues=['Glúteo y abdomen firmes.', 'Barra en línea recta.', 'Cabeza debajo de la barra arriba.'],
  facil='Press de hombro sentado con mancuernas o en máquina.', dificil='Pausa de 1 s abajo o bajada en 3 s.'),
]

def lista(items):
    return ''.join(f'<div class="paso"><b>{i+1:02d}</b><div><strong>{h}</strong>{d}</div></div>' for i, (h, d) in enumerate(items))

def pagina(i, e):
    err = ''.join(f'<div><b>{h}</b><p>{d}</p></div>' for h, d in e['errores'])
    cues = ''.join(f'<li>{c}</li>' for c in e['cues'])
    return f'''<div class="page">{HEADER}
<div class="kick">Ejercicio {i:02d} de 10 · {e["patron"]}</div>
<h1>{e["n"].upper()}</h1>
<div class="sub"><span class="tag o">{e["patron"].upper()}</span><span class="tag">{e["equipo"].upper()}</span></div>
<div class="warm"><b>La idea:</b> {e["idea"]}</div>
<h2>Preparación</h2>
<div class="pasos tec">{lista(e["prep"])}</div>
<h2>Ejecución</h2>
<div class="pasos tec">{lista(e["ejec"])}</div>
<h2>Errores comunes y cómo corregirlos</h2>
<div class="mp tec">{err}</div>
<div class="bottom tec-bottom">
 <div class="box"><h3>Señales clave</h3><ul>{cues}</ul></div>
 <div class="box"><h3>Ajusta la dificultad</h3><ul><li><b>Más fácil:</b> {e["facil"]}</li><li><b>Más difícil:</b> {e["dificil"]}</li></ul></div>
</div>
{_footer(PROG)}</div>'''

def portada():
    return '''<div class="page portada">
<div><img class="mono" src="ar-monograma-hueso.svg" alt="AR"></div>
<div>
 <div class="k">GUÍA DE TÉCNICA</div>
 <div class="t">10<br>EJERCICIOS<br>CLAVE</div>
 <div class="s">TÉCNICA PRIMERO</div>
 <div class="d">Cómo prepararte, cómo moverte y qué corregir en los 10 ejercicios que más vas a ver en cualquier programa.</div>
 <div class="chips"><span>PIERNA Y CADERA</span><span>EMPUJE</span><span>JALÓN</span><span>ERRORES COMUNES</span></div>
</div>
<div class="pie"><div><b>Abraham Rodríguez</b>Coach · @abrahamrdz.fit</div><div>Estructura primero.</div></div>
</div>'''

def como_usar():
    idx = ''.join(f'<div class="paso"><b>{i+3:02d}</b><div><strong>{e["n"]}</strong>{e["patron"]} · {e["equipo"]}</div></div>' for i, e in enumerate(EJ))
    base = [
      ('Abdomen firme', 'Toma aire hacia el abdomen y apriétalo antes de cada rep pesada. Suéltalo al terminar el esfuerzo.'),
      ('Bajada controlada', 'Baja en 2 o 3 segundos. Si el peso baja solo, es demasiado.'),
      ('Rango que controlas', 'Usa todo el rango que puedas sin perder la postura. Ese es tu rango hoy.'),
      ('Peso que respeta la técnica', 'Sube carga solo si la técnica se ve igual en la última rep que en la primera.'),
    ]
    b = ''.join(f'<div><b>{h}</b><p>{d}</p></div>' for h, d in base)
    return f'''<div class="page">{HEADER}
<div class="kick">Antes de empezar</div>
<h1>CÓMO USAR ESTA GUÍA</h1>
<p class="t" style="margin-top:12px">Cada ejercicio tiene una página con la preparación, la ejecución paso a paso, los errores más comunes y cómo corregirlos. Léela antes de entrenar y regresa a ella cuando algo no se sienta bien.</p>
<h2>Las 4 reglas que aplican a todos</h2>
<div class="mp">{b}</div>
<h2>Índice</h2>
<div class="pasos idx">{idx}</div>
<div class="aviso"><b>Aviso:</b> consulta a tu médico antes de empezar cualquier programa de ejercicio, sobre todo si tienes alguna lesión o condición de salud. Si sientes dolor (no el esfuerzo normal del ejercicio), detente. Esta guía es general y no sustituye una valoración personalizada. Es para tu uso personal: no se permite revender ni compartir.</div>
{_footer(PROG)}</div>'''

def revisate():
    pasos = [
      ('Graba de lado', 'Con el celular a la altura de la cadera, a 2 o 3 metros. Para sentadilla, búlgara y press militar graba también de frente.'),
      ('Graba la última serie', 'Es donde aparecen los errores. Si la técnica se ve bien ahí, se ve bien en todas.'),
      ('Compara con la guía', 'Revisa los errores comunes de ese ejercicio uno por uno.'),
      ('Corrige uno a la vez', 'Elige el error más importante y trabaja solo en ese la siguiente sesión.'),
    ]
    return f'''<div class="page">{HEADER}
<div class="kick">Tu mejor herramienta</div>
<h1>REVÍSATE EN VIDEO</h1>
<p class="t" style="margin-top:12px">En el momento no te ves. Un video de 20 segundos te dice más que cualquier espejo.</p>
<div class="pasos">{lista(pasos)}</div>
<h2>Tu registro</h2>
<table class="big rev"><thead><tr><th>Fecha</th><th>Ejercicio</th><th>Qué vi</th><th>Qué voy a corregir</th></tr></thead>
<tbody>{"<tr><td></td><td></td><td></td><td></td></tr>" * 8}</tbody></table>
{_footer(PROG)}</div>'''

def cierre():
    ofertas = [
      ('SI QUIERES QUE REVISE TU TÉCNICA', 'ASESORÍA 1 A 1', 'Me mandas tus videos y te corrijo cada semana en la app Feast, con plan de entrenamiento y alimentación hecho para ti. Por haber comprado la guía tienes un <b>descuento en tu primer mes</b>: mándame <b>TECNICA10</b> por DM.'),
      ('PARA PONERLA EN PRÁCTICA', 'GLÚTEO 12 · TORSO Y BRAZOS 10', 'Programas de 12 y 10 semanas en 3 niveles, con estos ejercicios. Comenta <b>GLUTEO</b> o <b>TORSO</b>.'),
      ('SI APENAS EMPIEZAS EN EL GYM', 'GYM DESDE CERO · 8 SEMANAS', 'Qué hacer cada día, máquina por máquina. Comenta <b>CERO</b>.'),
    ]
    ofs = ''.join(f'<div class="oferta{"" if i == 0 else " claro"}"><div class="k">{k}</div><div class="n">{n}</div><div class="p">{p}</div></div>' for i, (k, n, p) in enumerate(ofertas))
    return f'''<div class="page">{HEADER}
<div class="kick">Ya tienes la base</div>
<h1 style="font-size:36px">¿QUÉ SIGUE?</h1>
<p class="t" style="margin-top:14px">La técnica se aprende repitiendo con atención. Usa esta guía en cada sesión hasta que los movimientos te salgan sin pensarlos.</p>
{ofs}
<div class="aviso">Con cabeza, con gusto. · Estructura primero.</div>
{_footer(PROG)}</div>'''

css = _css() + '''
.portada .t{font-size:92px}
.pasos.tec .paso{padding:5px 0;grid-template-columns:44px 1fr}
.pasos.tec .paso div{font-size:11px}
.pasos.tec .paso div strong{font-size:12px}
.page .warm{font-size:11.5px}
.pasos.tec .paso b{font-size:15px}
.mp.tec{gap:8px}
.mp.tec div{padding:10px 12px}
.mp.tec div p{font-size:11px}
.tec-bottom{margin-top:auto;margin-bottom:12px}
.tec-bottom .box li{font-size:11px;margin-bottom:4px}
.pasos.idx .paso{padding:6px 0;grid-template-columns:44px 1fr}
.pasos.idx .paso b{font-size:14px}
table.rev{width:100%;margin-top:6px}
table.rev td{height:44px;border-bottom:1px solid #ddd6c6}
'''
pages = [portada(), como_usar()] + [pagina(i + 1, e) for i, e in enumerate(EJ)] + [revisate(), cierre()]
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Guía de técnica · 10 ejercicios · Abraham Rodríguez</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
open('tecnica.html', 'w', encoding='utf-8').write(html)
print('ok tecnica', len(pages), 'páginas')
