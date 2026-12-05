# Genera los 3 PDFs de «Glúteo 12 semanas» (principiante, intermedio, avanzado) con el formato aprobado de rutinas AR.
# 2 días por semana · 3 fases de 4 semanas · semana 12 de descarga.
# Uso: cd productos-pdf/fuente && python3 gen_gluteo.py && (node render.js para cada HTML; ver README)
import re

# (ejercicio, nota, series, reps, RIR, descanso, superserie)
NIVELES = {
 'principiante': dict(
  titulo='PRINCIPIANTE', quien='Llevas menos de 6 meses entrenando o todavía estás aprendiendo hip thrust y peso muerto rumano.',
  dur='45–55 MIN',
  fases=[
   ('Técnica y volumen', 'Aprende cada movimiento con calma. El peso sube solo cuando la técnica ya está.', [
     ('Día 1', [
       ('Hip thrust en máquina o con barra', 'Pausa de 1 s arriba, mentón al pecho', '3', '12–15', '3', '2 min', None),
       ('Peso muerto rumano con mancuernas', 'Espalda neutra, baja en 3 s', '3', '10–12', '3', '2 min', None),
       ('Prensa 45°', 'Rango que controles sin despegar la cadera', '3', '12–15', '2', '2 min', None),
       ('Curl femoral sentado', '', '2', '12–15', '2', '1:30', None),
       ('Abducción de cadera en máquina', '', '2', '15–20', '2', '1 min', 'A'),
       ('Plancha frontal', 'Segundos en vez de reps', '2', '30 s', '—', '1 min', 'A')]),
     ('Día 2', [
       ('Sentadilla goblet con mancuerna', 'Talones apoyados, baja controlado', '3', '10–12', '3', '2 min', None),
       ('Step up a banco bajo', 'Reps por pierna, sube sin impulso', '3', '10', '2', '1:30', None),
       ('Puente de glúteo a una pierna', 'Reps por pierna, pausa de 1 s', '2', '12', '2', '1:30', None),
       ('Patada de glúteo en polea', 'Reps por pierna', '2', '12–15', '2', '1 min', None),
       ('Extensión de pierna en máquina', '', '2', '12–15', '2', '1 min', 'A'),
       ('Abducción de cadera con banda', 'Sentada, pausa de 1 s afuera', '2', '20', '2', '1 min', 'A')])]),
   ('Más carga', 'Bajan las repeticiones y sube el peso. Anota todo para saber cuándo subir.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '3', '8–10', '2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '8–10', '2', '2:30', None),
       ('Prensa 45°', '', '3', '10–12', '2', '2 min', None),
       ('Curl femoral sentado', '', '3', '10–12', '2', '1:30', None),
       ('Abducción de cadera en máquina', '', '3', '12–15', '1', '1 min', None)]),
     ('Día 2', [
       ('Sentadilla en máquina Smith', 'Pies un poco al frente', '3', '8–10', '2', '2:30', None),
       ('Zancada hacia atrás con mancuernas', 'Reps por pierna', '3', '10', '2', '2 min', None),
       ('Hip thrust a una pierna en banco', 'Reps por pierna', '2', '10–12', '2', '1:30', None),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '12', '1', '1 min', None),
       ('Extensión de pierna en máquina', '', '2', '12–15', '1', '1 min', None)])]),
   ('Intensificación', 'Menos reps, más esfuerzo por serie. La semana 12 es de descarga.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 2 s arriba', '4', '6–8', '1–2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '6–8', '2', '2:30', None),
       ('Prensa 45°', '', '3', '8–10', '1–2', '2 min', None),
       ('Curl femoral sentado', '', '3', '8–10', '1', '1:30', None),
       ('Abducción de cadera en máquina', 'Última serie: 10 reps + pausa de 10 s + 5 reps', '3', '12–15', '0–1', '1 min', None)]),
     ('Día 2', [
       ('Sentadilla en máquina Smith', '', '3', '6–8', '2', '2:30', None),
       ('Zancada caminando con mancuernas', 'Reps por pierna', '3', '10', '1–2', '2 min', None),
       ('Step up a banco medio', 'Reps por pierna', '3', '8–10', '1–2', '1:30', None),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '10–12', '0–1', '1 min', None),
       ('Extensión de pierna en máquina', '', '2', '12–15', '1', '1 min', None)])]),
  ]),
 'intermedio': dict(
  titulo='INTERMEDIO', quien='Llevas de 6 meses a 2 años entrenando y ya dominas hip thrust, rumano y sentadilla.',
  dur='55–65 MIN',
  fases=[
   ('Técnica y volumen', 'Volumen moderado en rangos altos para afinar técnica y construir base.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '4', '10–12', '2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '10–12', '2', '2:30', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '10–12', '2', '2 min', None),
       ('Curl femoral acostado', '', '3', '12–15', '1–2', '1:30', None),
       ('Abducción de cadera en máquina', '', '3', '15–20', '1', '1 min', 'A'),
       ('Puente de glúteo con banda', 'Pausa de 1 s arriba', '3', '15', '1', '1 min', 'A')]),
     ('Día 2', [
       ('Sentadilla con barra o hack', 'Profundidad que controles', '3', '10–12', '2', '2:30', None),
       ('Hip thrust a una pierna', 'Reps por pierna', '3', '12', '2', '1:30', None),
       ('Zancada hacia atrás en Smith', 'Reps por pierna', '3', '10–12', '2', '2 min', None),
       ('Extensión de cadera a 45°', 'Espalda neutra, aprieta arriba', '3', '12–15', '1–2', '1:30', None),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '12–15', '1', '1 min', 'A'),
       ('Abducción de cadera con banda', 'De pie, pasos laterales', '3', '15 c/lado', '1', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 6 a 10 con más peso. Descansos completos en los básicos.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '4', '6–8', '1–2', '3 min', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '4', '6–8', '2', '3 min', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '8–10', '1–2', '2 min', None),
       ('Curl femoral acostado', '', '3', '8–10', '1', '1:30', None),
       ('Abducción de cadera en máquina', '', '3', '12–15', '1', '1 min', None)]),
     ('Día 2', [
       ('Sentadilla con barra o hack', '', '4', '6–8', '2', '3 min', None),
       ('Prensa 45°', '', '3', '8–10', '1–2', '2 min', None),
       ('Step up con mancuernas', 'Reps por pierna', '3', '8', '1–2', '2 min', None),
       ('Extensión de cadera a 45° con carga', '', '3', '10–12', '1', '1:30', None),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '10–12', '1', '1 min', None)])]),
   ('Intensificación', 'Serie tope + series de respaldo y técnicas de intensidad. Semana 12: descarga.', [
     ('Día 1', [
       ('Hip thrust con barra · serie tope', 'La serie más pesada del día', '1', '6', '1', '3 min', None),
       ('Hip thrust con barra · respaldo', 'Baja 10% la carga de la serie tope', '3', '8', '1–2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '3', '6–8', '1–2', '3 min', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna; última serie RIR 0', '3', '8', '0–1', '2 min', None),
       ('Curl femoral acostado', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8–10', '0–1', '1:30', None),
       ('Abducción de cadera en máquina', 'Última serie: baja 30% y sigue', '3', '12–15', '0', '1 min', None)]),
     ('Día 2', [
       ('Sentadilla · serie tope', 'La serie más pesada del día', '1', '5', '1', '3 min', None),
       ('Sentadilla · respaldo', 'Baja 10% la carga de la serie tope', '3', '6–8', '2', '2:30', None),
       ('Hip thrust a una pierna', 'Reps por pierna, pausa de 2 s', '3', '10', '1', '1:30', None),
       ('Zancada caminando con mancuernas', 'Reps por pierna', '3', '10', '1', '2 min', None),
       ('Extensión de cadera a 45°', 'Pausa de 2 s arriba', '3', '12', '0–1', '1:30', None),
       ('Patada de glúteo en polea', 'Última serie: baja 30% y sigue', '3', '10–12', '0', '1 min', None)])]),
  ]),
 'avanzado': dict(
  titulo='AVANZADO', quien='Llevas más de 2 años entrenando con constancia, registras tus cargas y tu técnica es sólida con peso.',
  dur='60–75 MIN',
  fases=[
   ('Técnica y volumen', 'Alto volumen en rangos de 10 a 15 para construir base de trabajo.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '4', '10–12', '2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '4', '10–12', '2', '2:30', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '3', '12', '1–2', '2 min', None),
       ('Curl femoral acostado', '', '4', '12–15', '1', '1:30', None),
       ('Abducción de cadera en máquina', '', '3', '20', '1', '1 min', 'A'),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '15', '1', '1 min', 'A')]),
     ('Día 2', [
       ('Sentadilla con barra', 'Profundidad que controles', '4', '10–12', '2', '2:30', None),
       ('Hip thrust B-stance', 'Pie de apoyo atrás, reps por pierna', '3', '12', '1–2', '1:30', None),
       ('Sentadilla hack o prensa 45°', '', '3', '12–15', '1–2', '2 min', None),
       ('Extensión de cadera a 45°', 'Espalda neutra, aprieta arriba', '3', '15', '1', '1:30', None),
       ('Curl femoral sentado', '', '3', '12–15', '1', '1 min', 'A'),
       ('Abducción de cadera con banda', 'Sentada, pausa de 1 s afuera', '3', '20', '1', '1 min', 'A')])]),
   ('Más carga', 'Rangos de 6 a 10. Prioriza subir carga en los básicos con la misma técnica.', [
     ('Día 1', [
       ('Hip thrust con barra', 'Pausa de 1 s arriba', '5', '6–8', '1–2', '3 min', None),
       ('Peso muerto rumano con barra', 'Baja en 3 s', '4', '6–8', '1–2', '3 min', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna', '4', '8', '1–2', '2 min', None),
       ('Curl femoral acostado', '', '3', '8–10', '1', '1:30', None),
       ('Abducción de cadera en máquina', '', '3', '12–15', '1', '1 min', 'A'),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '10–12', '1', '1 min', 'A')]),
     ('Día 2', [
       ('Sentadilla con barra', '', '4', '6–8', '1–2', '3 min', None),
       ('Hip thrust B-stance', 'Reps por pierna', '3', '8–10', '1–2', '2 min', None),
       ('Prensa 45°', '', '3', '8–10', '1', '2 min', None),
       ('Step up con mancuernas', 'Reps por pierna, banco alto', '3', '8', '1–2', '2 min', None),
       ('Extensión de cadera a 45° con carga', '', '3', '10–12', '1', '1:30', None)])]),
   ('Intensificación', 'Series tope, pausas y técnicas de intensidad. Semana 12: descarga.', [
     ('Día 1', [
       ('Hip thrust con barra · serie tope', 'La serie más pesada del día', '1', '5', '1', '3 min', None),
       ('Hip thrust con barra · respaldo', 'Baja 10% la carga de la serie tope', '4', '6–8', '1–2', '2:30', None),
       ('Peso muerto rumano con barra', 'Baja en 4 s', '4', '6', '1–2', '3 min', None),
       ('Sentadilla búlgara con mancuernas', 'Reps por pierna; última serie RIR 0', '3', '6–8', '0–1', '2 min', None),
       ('Curl femoral acostado', 'Última serie: descansa 15 s y saca 3–4 más', '3', '8', '0–1', '1:30', None),
       ('Abducción de cadera en máquina', 'Última serie: baja 30% y sigue', '3', '12–15', '0', '1 min', 'A'),
       ('Patada de glúteo en polea', 'Reps por pierna', '3', '10–12', '0–1', '1 min', 'A')]),
     ('Día 2', [
       ('Sentadilla · serie tope', 'La serie más pesada del día', '1', '4–5', '1', '3 min', None),
       ('Sentadilla · respaldo', 'Baja 10% la carga de la serie tope', '3', '6', '1–2', '2:30', None),
       ('Hip thrust B-stance', 'Reps por pierna, pausa de 2 s', '3', '8', '1', '2 min', None),
       ('Step up con mancuernas', 'Reps por pierna, banco alto', '3', '8', '1', '2 min', None),
       ('Extensión de cadera a 45° con carga', 'Pausa de 2 s arriba', '3', '10', '0–1', '1:30', None)])]),
  ]),
}

tpl = open('rutina.html', encoding='utf-8').read()
css = re.search(r'<style>(.*)</style>', tpl, re.S).group(1)
css = css.replace('.page{', '.page{page-break-after:always;overflow:hidden;')
css += open('extra_productos.css', encoding='utf-8').read()
css += '''
table.big{font-size:13px}
table.big td{padding:19px 7px}
table.big td.ex b{font-size:14px}
table.big td.ex small{font-size:10.5px}
table.big th{font-size:9.5px;padding:11px 7px}
table.big td.num{font-size:17px}
.warm{font-size:11px}
.big-bottom .box li{font-size:11.5px;margin-bottom:3px}
.big-bottom .notes .ln{height:30px}
table.big.d6 td{padding:14px 7px}
table.big.d7 td{padding:9px 7px}
'''

HEADER = '''<header>
 <div class="brand"><img src="logo-ar.png" alt="AR"><div>
  <div class="r">Coach</div><div class="n">ABRAHAM RODRÍGUEZ</div><div class="h">@abrahamrdz.fit</div></div></div>
 <div class="fields"><div>Nombre:<span class="l"></span></div><div>Fecha de inicio:<span class="l"></span></div></div>
</header>'''
FOOTER = '<footer><span><b>Abraham Rodríguez</b> · Coach · Glúteo 12 semanas</span><span>Sígueme en Instagram <b>@abrahamrdz.fit</b></span></footer>'

def portada(nv):
    return f'''<div class="page portada">
<div><img class="mono" src="ar-monograma-hueso.svg" alt="AR"></div>
<div>
 <div class="k">PROGRAMA · NIVEL {nv["titulo"]}</div>
 <div class="t">GLÚTEO</div>
 <div class="s">12 SEMANAS</div>
 <div class="d">Tren inferior con enfoque en glúteo, en 3 fases de 4 semanas y 2 días por semana. Cada día trae series, repeticiones, RIR, descansos y columnas para anotar tus cargas.</div>
 <div class="chips"><span>2 DÍAS / SEMANA</span><span>3 FASES</span><span>{nv["dur"]}</span><span>NIVEL {nv["titulo"]}</span></div>
</div>
<div class="pie"><div><b>Abraham Rodríguez</b>Coach · @abrahamrdz.fit</div><div>Estructura primero.</div></div>
</div>'''

def como_funciona(nv):
    fases = ''.join(f'<div class="paso"><b>{a}</b><div><strong>Fase {i+1} · {n}</strong>{d}</div></div>'
                    for i, (a, (n, d, _)) in enumerate(zip(['1–4', '5–8', '9–12'], nv['fases'])))
    sem = [('L', 'DÍA 1', True), ('M', '', False), ('M', '', False), ('J', 'DÍA 2', True), ('V', '', False), ('S', '', False), ('D', '', False)]
    sem_html = ''.join(f'<div class="{"on" if on else ""}"><b>{d}</b>{t or "—"}</div>' for d, t, on in sem)
    return f'''<div class="page">{HEADER}
<div class="kick">Antes de empezar</div>
<h1>CÓMO FUNCIONA</h1>
<div class="warm" style="margin-top:12px"><b>Este es tu nivel si:</b> {nv["quien"]}</div>
<h2>Las 3 fases</h2>
<div class="pasos">{fases}<div class="paso"><b>12</b><div><strong>Semana de descarga</strong>Haz las sesiones de la fase 3 con la mitad de las series y RIR 3. No es una semana perdida: es la que te deja llegar fuerte al siguiente bloque.</div></div></div>
<h2>Tu semana</h2>
<div class="semana">{sem_html}</div>
<p class="t" style="margin-top:8px">Deja <b>2 o 3 días entre el Día 1 y el Día 2</b> (lunes y jueves, martes y viernes). Los demás días puedes entrenar tren superior o descansar.</p>
<h2>Qué es el RIR</h2>
<div class="rir"><div><b>0</b>No sale ni una más.</div><div><b>1</b>Sale una más, justa.</div><div><b>2</b>Salen dos más con buena técnica.</div><div><b>3</b>Salen tres. Ligero para aprender.</div></div>
<div class="aviso"><b>Aviso:</b> consulta a tu médico antes de empezar cualquier programa de ejercicio, sobre todo si tienes alguna lesión o condición de salud. Este programa es general y no sustituye una valoración personalizada. Es para tu uso personal: no se permite revender ni compartir.</div>
{FOOTER}</div>'''

def calentamiento():
    pasos = [
      ('5 min', 'General', 'Caminadora inclinada, bici o escaladora a ritmo cómodo. La idea es subir la temperatura, no cansarte.'),
      ('3 min', 'Movilidad de cadera', '90/90 de cadera (5 por lado) · sentadilla profunda con pausa de 3 s (5 reps) · bisagra de cadera con palo (8 reps).'),
      ('2 min', 'Activación', 'Puente de glúteo con banda (12 reps) · pasos laterales con banda (10 por lado).'),
      ('Series', 'Aproximación', 'En el primer ejercicio del día: 8 reps con ~50% de tu peso de trabajo, 5 reps con ~70% y 2 reps con ~85%. Después, tus series de trabajo.'),
    ]
    p = ''.join(f'<div class="paso"><b>{t}</b><div><strong>{h}</strong>{d}</div></div>' for t, h, d in pasos)
    prog = [
      ('Regla base', 'Cuando completes <b>todas las series en el tope del rango</b> con el RIR indicado, la siguiente semana sube la carga 2.5–5%.'),
      ('Si no llegas', 'Si no llegas al mínimo del rango, deja el mismo peso la siguiente semana. Si te pasa dos semanas seguidas, baja 5–10%.'),
      ('Al cambiar de fase', 'Los rangos bajan, así que sube la carga respecto a la fase anterior. Usa las primeras series de la semana 1 de cada fase para encontrarla.'),
      ('Serie tope', 'En la fase 3 (intermedio y avanzado), la serie tope es la más pesada del día. Las de respaldo van con 10% menos.'),
    ]
    pr = ''.join(f'<div><b>{h}</b><p>{d}</p></div>' for h, d in prog)
    return f'''<div class="page">{HEADER}
<div class="kick">Siempre, antes de cada sesión</div>
<h1>CALENTAMIENTO</h1>
<div class="sub"><span class="tag o">10 MINUTOS</span><span class="tag">+ SERIES DE APROXIMACIÓN</span></div>
<div class="pasos">{p}</div>
<h2>Cómo progresar</h2>
<div class="mp">{pr}</div>
<div class="warm" style="margin-top:14px"><b>La técnica va antes que el peso.</b> Controla la bajada en todos los ejercicios y no sacrifiques el rango para subir carga.</div>
{FOOTER}</div>'''

def dia_page(nv, fi, fase, dnombre, exs):
    nfase, desc, _ = fase
    semanas = [fi * 4 + i + 1 for i in range(4)]
    th_sem = ''.join(f'<th class="c">Sem {s}{" · Desc." if s == 12 else ""}</th>' for s in semanas)
    rows, num, prev, sub = [], 0, None, 0
    for (n, nota, s, r, rir, dsc, ss) in exs:
        if ss and ss != prev:
            num += 1; sub = 0
            rows.append('<tr class="sslabel"><td colspan="10">Superserie · sin descanso entre ejercicios</td></tr>')
        elif not ss:
            num += 1
        label = str(num)
        if ss:
            label = f'{num}{"ab"[sub]}'; sub += 1
        small = f'<small>{nota}</small>' if nota else ''
        if ss and sub != 1: dcell = ''
        elif ss: dcell = f'<td class="c" rowspan="2">{dsc}</td>'
        else: dcell = f'<td class="c">{dsc}</td>'
        cls = ' class="ss"' if ss else ''
        rows.append(f'<tr{cls}><td class="num">{label}</td><td class="ex"><b>{n}</b>{small}</td><td class="c">{s}</td><td class="c">{r}</td><td class="c">{rir}</td>{dcell}{"<td class=\"w\"></td>" * 4}</tr>')
        prev = ss
    series = sum(int(e[2]) for e in exs)
    dens = 'd7' if len(exs) >= 7 else ('d6' if len(exs) == 6 else '')
    nota_desc = '<li><b>Semana 12 (descarga):</b> mitad de las series, mismo peso de la semana 11, RIR 3.</li>' if fi == 2 else ''
    return f'''<div class="page">{HEADER}
<div class="kick">Glúteo 12 semanas · {nv["titulo"].capitalize()} · Fase {fi+1} · Semanas {semanas[0]}–{semanas[-1]}</div>
<h1>{dnombre.upper()} · {nfase.upper()}</h1>
<div class="sub"><span class="tag o">FASE {fi+1}</span><span class="tag">{len(exs)} EJERCICIOS · {series} SERIES</span><span class="tag">{nv["dur"]}</span><span class="tag">NIVEL {nv["titulo"]}</span></div>
<div class="warm"><b>Esta fase:</b> {desc} Haz el calentamiento de la página 3 antes de empezar.</div>
<table class="big {dens}">
<thead><tr><th></th><th>Ejercicio</th><th class="c">Series</th><th class="c">Reps</th><th class="c">RIR</th><th class="c">Descanso</th>{th_sem}</tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table>
<div class="bottom big-bottom" style="margin-top:20px">
 <div class="box"><h3>Recuerda</h3><ul>
  <li>Anota en cada semana la carga que usaste (kg).</li>
  <li>Todas las series en el tope del rango con el RIR indicado = sube 2.5–5%.</li>
  {nota_desc}</ul></div>
 <div class="box notes"><h3>Notas</h3><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>
</div>
{FOOTER}</div>'''

def cierre():
    return f'''<div class="page">{HEADER}
<div class="kick">Terminaste las 12 semanas</div>
<h1 style="font-size:36px">¿QUÉ SIGUE?</h1>
<p class="t" style="margin-top:14px">Compara tus cargas de la semana 1 con las de la semana 11. Eso que ves en la tabla es tu progreso, y es el mejor punto de partida para lo que sigue.</p>
<div class="oferta">
 <div class="k">PARA QUIEN TERMINÓ EL PROGRAMA</div>
 <div class="n">ASESORÍA 1 A 1</div>
 <div class="p">Tu siguiente bloque armado para ti, con tu alimentación y seguimiento cada semana en la app Feast. Por haber terminado Glúteo 12 semanas tienes un <b>descuento en tu primer mes</b>: mándame <b>GLUTEO12</b> por DM.</div>
</div>
<div class="oferta claro">
 <div class="k">PARA EQUILIBRAR EL TREN SUPERIOR</div>
 <div class="n">TORSO Y BRAZOS 10 SEMANAS</div>
 <div class="p">Se combina con este programa: 2 días de pierna y 2 de torso. Comenta <b>TORSO</b>.</div>
</div>
<div class="oferta claro">
 <div class="k">PARA SEGUIR EN EQUIPO</div>
 <div class="n">TEAM AR</div>
 <div class="p">Rutinas nuevas cada mes en la app y un grupo que no te deja aflojar. Comenta <b>TEAM</b>.</div>
</div>
<div class="aviso">Con cabeza, con gusto. · Estructura primero.</div>
{FOOTER}</div>'''

for clave, nv in NIVELES.items():
    pages = [portada(nv), como_funciona(nv), calentamiento()]
    for fi, fase in enumerate(nv['fases']):
        for dnombre, exs in fase[2]:
            pages.append(dia_page(nv, fi, fase, dnombre, exs))
    pages.append(cierre())
    html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Glúteo 12 semanas · {nv["titulo"].capitalize()} · Abraham Rodríguez</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
    open(f'gluteo-{clave}.html', 'w', encoding='utf-8').write(html)
    print('ok', clave, len(pages), 'páginas')
