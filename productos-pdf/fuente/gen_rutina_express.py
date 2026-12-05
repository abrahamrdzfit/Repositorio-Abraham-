# Genera el PDF «Rutina Express 7 días» (producto gratis) con el formato aprobado de rutinas AR.
# Uso: cd productos-pdf/fuente && python3 gen_rutina_express.py && node render.js rutina-express.html ../rutina-express-7-dias.pdf
import re

tpl = open('rutina.html', encoding='utf-8').read()
css = re.search(r'<style>(.*)</style>', tpl, re.S).group(1)
css = css.replace('.page{', '.page{page-break-after:always;overflow:hidden;')
css += '''
.kick{font-size:10px;font-weight:800;letter-spacing:2px;color:var(--ocre);text-transform:uppercase;margin-top:18px}
h1{margin-top:4px}
td.w{width:62px}
table.big{font-size:12px}
table.big td.c{white-space:nowrap}
table.big td{padding:15px 8px}
table.big th{padding:10px 8px;font-size:10px}
table.big td.ex b{font-size:13px}
table.big td.ex small{font-size:10px;margin-top:4px}
table.big td.num{font-size:16px}
.big-bottom .box li{font-size:11px}
.big-bottom .notes .ln{height:28px}
/* portada */
.portada{background:var(--olivo);color:var(--hueso);padding:.8in .75in .6in;justify-content:space-between}
.portada .mono{height:70px}
.portada .k{font-size:12px;font-weight:700;letter-spacing:4px;color:#E2BC72}
.portada .t{font-weight:900;font-size:88px;line-height:.95;letter-spacing:-3px;margin-top:14px}
.portada .s{font-weight:800;font-size:30px;letter-spacing:6px;color:#E2BC72;margin-top:18px}
.portada .d{font-size:15px;line-height:1.55;font-weight:500;max-width:5.2in;margin-top:28px;color:#EDE8DE}
.portada .chips{display:flex;gap:10px;margin-top:26px}
.portada .chips span{border:2px solid #EDE8DE;font-size:10px;font-weight:800;letter-spacing:1.5px;padding:7px 12px}
.portada .pie{display:flex;justify-content:space-between;align-items:flex-end;font-size:11px;font-weight:600;color:#EDE8DE}
.portada .pie b{display:block;font-size:15px;font-weight:800;color:var(--hueso)}
/* páginas de texto */
h2{font-size:11px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;color:var(--olivo);margin:18px 0 8px}
p.t{font-size:11px;line-height:1.6;margin-bottom:6px}
.semana{display:grid;grid-template-columns:repeat(7,1fr);gap:6px;margin-top:4px}
.semana div{background:var(--arena);text-align:center;padding:10px 4px 9px;font-size:9px;font-weight:700;letter-spacing:1px;color:#6d6857}
.semana div b{display:block;font-size:20px;font-weight:900;color:var(--carbon);letter-spacing:0;margin-bottom:3px}
.semana div.on{background:var(--olivo);color:var(--hueso)}
.semana div.on b{color:#E2BC72}
.rir{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:6px}
.rir div{border:1px solid #ddd6c6;padding:10px;font-size:9.5px;line-height:1.4}
.rir div b{display:block;font-size:22px;font-weight:900;color:var(--ocre)}
.aviso{margin-top:auto;font-size:8.5px;line-height:1.5;color:#6d6857;border-top:1px solid #ddd6c6;padding-top:10px;margin-bottom:10px}
.oferta{background:var(--carbon);color:var(--hueso);padding:22px 24px;margin-top:14px}
.oferta .k{font-size:9.5px;font-weight:700;letter-spacing:2px;color:#E2BC72}
.oferta .n{font-size:28px;font-weight:900;letter-spacing:-.5px;margin-top:6px}
.oferta .p{font-size:12px;margin-top:8px;line-height:1.5;color:#EDE8DE}
.oferta .p b{color:#E2BC72}
.oferta.claro{background:var(--arena);color:var(--carbon)}
.oferta.claro .k{color:var(--ocre)} .oferta.claro .p{color:var(--carbon)} .oferta.claro .p b{color:var(--olivo)}
'''

HEADER = '''<header>
 <div class="brand"><img src="logo-ar.png" alt="AR"><div>
  <div class="r">Coach</div><div class="n">ABRAHAM RODRÍGUEZ</div><div class="h">@abrahamrdz.fit</div></div></div>
 <div class="fields"><div>Nombre:<span class="l"></span></div><div>Fecha de inicio:<span class="l"></span></div></div>
</header>'''
FOOTER = '<footer><span><b>Abraham Rodríguez</b> · Coach</span><span>Sígueme en Instagram <b>@abrahamrdz.fit</b></span></footer>'

# (nombre, nota, series, reps, rir, descanso, superserie)
dias = [
 ('A', 'Lunes', 'Calienta 5–8 min (caminadora o bici) y haz 1–2 series ligeras de aproximación en los dos primeros ejercicios.', [
   ('Sentadilla goblet con mancuerna', 'Baja controlado, talones apoyados', '3', '8–10', '2', '2 min', None),
   ('Press de banca con mancuernas', 'Hombros atrás y abajo', '3', '8–10', '2', '2 min', None),
   ('Jalón al pecho', 'Lleva la barra a la parte alta del pecho', '3', '10–12', '2', '1:30', None),
   ('Peso muerto rumano con mancuernas', 'Espalda neutra, baja en 3 s', '3', '10', '2', '2 min', None),
   ('Elevación lateral con mancuernas', '', '2', '12–15', '1', '1 min', 'A'),
   ('Plancha frontal', 'Segundos en vez de reps', '2', '30–40 s', '—', '1 min', 'A')]),
 ('B', 'Miércoles', 'Calienta 5–8 min y haz 1–2 series ligeras de aproximación en hip thrust y press inclinado.', [
   ('Hip thrust con barra o máquina', 'Pausa de 1 s arriba', '3', '10–12', '2', '2 min', None),
   ('Press inclinado con mancuernas', 'Banco a ~30°', '3', '8–10', '2', '2 min', None),
   ('Remo sentado en polea baja', 'Pecho alto, sin balancearte', '3', '10–12', '2', '1:30', None),
   ('Zancadas caminando con mancuernas', 'Reps por pierna', '2', '10', '2', '1:30', None),
   ('Press de hombro sentado con mancuernas', '', '2', '10–12', '1', '1 min', 'A'),
   ('Curl femoral acostado o sentado', 'Baja en 3 s', '2', '12–15', '1', '1 min', 'A')]),
 ('C', 'Viernes', 'Calienta 5–8 min y haz 1–2 series ligeras de aproximación en prensa y remo.', [
   ('Prensa de pierna', 'Rango que controles sin despegar la cadera', '3', '10–12', '2', '2 min', None),
   ('Remo con mancuerna a una mano', 'Reps por lado, apoyado en banco', '3', '10', '2', '1:30', None),
   ('Press de pecho en máquina', '', '3', '10–12', '2', '1:30', None),
   ('Puente de glúteo a una pierna', 'Reps por pierna, pausa de 1 s arriba', '2', '10–12', '1', '1:30', None),
   ('Curl de bíceps con mancuernas', '', '2', '10–12', '1', '1 min', 'A'),
   ('Extensión de tríceps en polea', 'Codos pegados', '2', '12–15', '1', '1 min', 'A')]),
]

def portada():
    return '''<div class="page portada">
<div><img class="mono" src="ar-monograma-hueso.svg" alt="AR"></div>
<div>
 <div class="k">SEMANA DE PRUEBA · GRATIS</div>
 <div class="t">RUTINA<br>EXPRESS</div>
 <div class="s">7 DÍAS</div>
 <div class="d">Una semana completa armada igual que se la armo a mis clientes: tres sesiones de cuerpo completo, con series, repeticiones, RIR y descansos claros, y una tabla para anotar lo que levantas.</div>
 <div class="chips"><span>3 SESIONES</span><span>FULL BODY</span><span>45–60 MIN</span><span>NIVEL INTERMEDIO</span></div>
</div>
<div class="pie"><div><b>Abraham Rodríguez</b>Coach · @abrahamrdz.fit</div><div>Con cabeza, con gusto.</div></div>
</div>'''

def como_usar():
    sem = [('L', 'DÍA A', True), ('M', 'DESCANSO', False), ('M', 'DÍA B', True), ('J', 'DESCANSO', False),
           ('V', 'DÍA C', True), ('S', 'ACTIVO', False), ('D', 'DESCANSO', False)]
    sem_html = ''.join(f'<div class="{"on" if on else ""}"><b>{d}</b>{t}</div>' for d, t, on in sem)
    return f'''<div class="page">{HEADER}
<div class="kick">Antes de empezar</div>
<h1>CÓMO USAR ESTA RUTINA</h1>
<h2>Tu semana</h2>
<div class="semana">{sem_html}</div>
<p class="t" style="margin-top:8px">Si no puedes lunes, miércoles y viernes, haz las tres sesiones en cualquier orden con <b>al menos un día de descanso entre cada una</b>. «Activo» = caminar, bici o algo que disfrutes, sin presión.</p>
<h2>Qué es el RIR</h2>
<p class="t"><b>RIR</b> son las repeticiones que te quedan en reserva al terminar la serie. Si la tabla dice RIR 2, termina la serie cuando sientas que todavía podías hacer 2 repeticiones más con buena técnica.</p>
<div class="rir"><div><b>0</b>No sale ni una más.</div><div><b>1</b>Sale una más, justa.</div><div><b>2</b>Salen dos más con buena técnica.</div><div><b>3+</b>Muy ligero: sube la carga.</div></div>
<h2>Cómo anotar</h2>
<p class="t">En cada ejercicio anota los <b>kilos</b> que usaste en cada serie (S1, S2, S3). Si hiciste menos reps de las que dice el rango, escríbelo al lado, por ejemplo «20 kg · 7». La semana que sigue vas a saber exactamente de dónde partir.</p>
<h2>Cómo elegir el peso</h2>
<p class="t">Empieza con un peso con el que llegues al tope del rango con el RIR indicado. Si te sobran más de 3 reps, sube un poco. Si no llegas al mínimo, baja. La técnica va antes que el peso.</p>
<h2>Superseries</h2>
<p class="t">Los ejercicios marcados con filo ocre (5a y 5b) van juntos: haces una serie de cada uno sin descanso y descansas al terminar el par.</p>
<div class="aviso"><b>Aviso:</b> consulta a tu médico antes de empezar cualquier programa de ejercicio, sobre todo si tienes alguna lesión o condición de salud. Esta rutina es general y no sustituye una valoración personalizada. Es para tu uso personal: no se permite revender ni compartir.</div>
{FOOTER}</div>'''

def dia(letra, cuando, warm, exs):
    rows, num, prev, sub = [], 0, None, 0
    for (n, nota, s, r, rir, desc, ss) in exs:
        if ss and ss != prev:
            num += 1; sub = 0
            rows.append(f'<tr class="sslabel"><td colspan="9">Superserie · sin descanso entre ejercicios</td></tr>')
        elif not ss:
            num += 1
        label = str(num)
        if ss:
            label = f'{num}{"ab"[sub]}'; sub += 1
        small = f'<small>{nota}</small>' if nota else ''
        if ss and sub != 1: dcell = ''
        elif ss: dcell = f'<td class="c" rowspan="2">{desc}</td>'
        else: dcell = f'<td class="c">{desc}</td>'
        cls = ' class="ss"' if ss else ''
        w = '<td class="w"></td>' * 3
        rows.append(f'<tr{cls}><td class="num">{label}</td><td class="ex"><b>{n}</b>{small}</td><td class="c">{s}</td><td class="c">{r}</td><td class="c">{rir}</td>{dcell}{w}</tr>')
        prev = ss
    series = sum(int(e[2]) for e in exs)
    return f'''<div class="page">{HEADER}
<div class="kick">Rutina Express · Día {letra} de 3 · {cuando}</div>
<h1>FULL BODY {letra}</h1>
<div class="sub"><span class="tag o">DÍA {letra}</span><span class="tag">{len(exs)} EJERCICIOS · {series} SERIES</span><span class="tag">45–60 MIN</span><span class="tag">NIVEL INTERMEDIO</span></div>
<div class="warm"><b>Antes de empezar:</b> {warm} <b>RIR</b> = repeticiones que te quedan en reserva al terminar la serie.</div>
<table class="big">
<thead><tr><th></th><th>Ejercicio</th><th class="c">Series</th><th class="c">Reps</th><th class="c">RIR</th><th class="c">Descanso</th><th class="c">S1 kg</th><th class="c">S2 kg</th><th class="c">S3 kg</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table>
<div class="bottom big-bottom" style="margin-top:22px">
 <div class="box"><h3>Cómo progresar</h3><ul>
  <li>Anota los kilos de cada serie.</li>
  <li>Si completas <b>todas las series en el tope del rango</b> con el RIR indicado, la próxima vez sube la carga <b>2.5–5%</b>.</li>
  <li>Controla la bajada en todos los ejercicios.</li></ul></div>
 <div class="box notes"><h3>¿Cómo te sentiste?</h3><div class="ln"></div><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>
</div>
{FOOTER}</div>'''

def cierre():
    return f'''<div class="page">{HEADER}
<div class="kick">Terminaste la semana</div>
<h1>¿Y AHORA QUÉ?</h1>
<p class="t" style="margin-top:14px">Si llegaste hasta aquí, ya sabes cómo trabajo: estructura, registro y progresión. Una semana sirve para probar; los cambios llegan cuando sigues un plan varias semanas. Estas son tus opciones para seguir:</p>
<div class="oferta">
 <div class="k">PROGRAMA ESTRELLA · PRECIO FUNDADOR</div>
 <div class="n">GLÚTEO 12 SEMANAS</div>
 <div class="p">Tres fases de 4 semanas, versión principiante, intermedio y avanzado, en PDF y en la app. Por haber hecho la Rutina Express tienes el <b>precio fundador de $449</b> (después $699).<br>Mándame <b>EXPRESS</b> por DM antes de la fecha límite y te lo aparto.</div>
</div>
<div class="oferta claro">
 <div class="k">SI PREFIERES TREN SUPERIOR</div>
 <div class="n">TORSO Y BRAZOS 10 SEMANAS</div>
 <div class="p">Progresión de cargas semana a semana para pecho, espalda, hombro y brazo. <b>Precio fundador $449</b> (después $699). Mándame <b>EXPRESS</b> por DM.</div>
</div>
<div class="oferta claro">
 <div class="k">SI QUIERES QUE LO HAGAMOS JUNTOS</div>
 <div class="n">ASESORÍA 1 A 1</div>
 <div class="p">Entrenamiento y nutrición hechos para ti en la app Feast, con seguimiento cada semana. <b>$1,500 al mes</b> o $3,900 el trimestre. Cupos limitados: comenta <b>ASESORIA</b> o escríbeme.</div>
</div>
<div class="fields" style="margin-top:22px;max-width:3.6in"><div>Fecha límite del precio fundador:<span class="l"></span></div></div>
<div class="aviso">Con cabeza, con gusto. · Estructura primero.</div>
{FOOTER}</div>'''

pages = [portada(), como_usar()] + [dia(*d) for d in dias] + [cierre()]
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Rutina Express 7 días · Abraham Rodríguez</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
open('rutina-express.html', 'w', encoding='utf-8').write(html)
print('ok')
