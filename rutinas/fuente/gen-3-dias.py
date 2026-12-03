import re,sys
tpl=open('rutina.html',encoding='utf-8').read()
css=re.search(r'<style>(.*)</style>',tpl,re.S).group(1)
css=css.replace('.page{','.page{page-break-after:always;overflow:hidden;')
css+='''
.kick{font-size:10px;font-weight:800;letter-spacing:2px;color:var(--ocre);text-transform:uppercase;margin-top:16px}
h1{margin-top:4px;font-size:34px}
td.img{width:118px;padding:4px 6px}
td.img img{width:110px;height:52px;object-fit:contain;display:block;background:#fff;border-radius:4px}
td{padding:4px 6px}
td.w{width:46px}
.bottom{grid-template-columns:1.4fr 1fr;margin-top:10px}
.notes .ln{height:18px}
'''
# (id, nombre, nota, series, reps, rir, descanso, superserie)
dias=[
 ("Día 1","Pecho y Espalda","Calienta 5–8 min y haz 2–3 series de aproximación en los dos primeros ejercicios.",[
  ("0314","Press inclinado con mancuernas","Banco a ~30°","4","6–8","1–2","2:30",None),
  ("1326","Dominadas","Con lastre si pasas de 10 reps","4","6–8","1–2","2:30",None),
  ("0025","Press de banca con barra","","3","6–8","1–2","2:30",None),
  ("0027","Remo inclinado con barra","","3","8–10","1–2","2 min",None),
  ("0198","Jalón con cable","","3","10–12","1","1:30",None),
  ("1269","Cruces de pie con cable","","3","12–15","0–1","1:30","A"),
  ("2285","Pullover en máquina","","3","12–15","0–1","1:30","A")]),
 ("Día 2","Brazo completo","En las superseries descansa solo al terminar el par.",[
  ("0447","Curl con barra EZ","","4","8–10","1–2","1:30",None),
  ("0061","Extensión de tríceps acostado con barra","","4","8–10","1–2","1:30",None),
  ("0315","Curl inclinado con mancuernas","","3","10–12","1","1:30","A"),
  ("1724","Extensión de tríceps sobre la cabeza con cuerda","Polea alta","3","10–12","1","1:30","A"),
  ("0592","Curl predicador en máquina","Bajada en 3 s","3","10–12","0–1","1:15","B"),
  ("0200","Jalón de tríceps con cuerda","","3","12–15","0–1","1:15","B"),
  ("0313","Curl martillo con mancuernas","","3","10–12","1","1 min",None),
  ("0126","Curl de muñeca con barra","","3","15–20","1","45 s","C"),
  ("0082","Curl de muñeca inverso con barra","","3","15–20","1","45 s","C")]),
 ("Día 3","Pierna · enfoque glúteo","Calienta cadera y rodillas 5–8 min y haz 2–3 series de aproximación en hip thrust y rumano.",[
  ("0058","Hip thrust con barra","Pausa de 1 s arriba","4","6–10","1–2","2:30",None),
  ("0085","Peso muerto rumano con barra","Bajada en 3 s","4","8–10","1–2","2:30",None),
  ("0410","Sentadilla búlgara con mancuerna","Reps por pierna","3","8–10","1–2","2 min",None),
  ("0740","Prensa 45° con pies abiertos","","3","10–12","1","2 min",None),
  ("0599","Curl femoral sentado","","3","10–12","0–1","1:30",None),
  ("0228","Patada de glúteo en polea","Reps por pierna","3","12–15","0–1","1 min","A"),
  ("0597","Abducción de cadera en máquina","","3","15–20","0–1","1 min","A")]),
]
W='<td class="w"></td>'*4
pages=[]
for d,(dia,nombre,warm,exs) in enumerate(dias):
    rows=[];num=0;prev=None;sub=0
    for i,(id,n,nota,s,r,rir,desc,ss) in enumerate(exs):
        if ss and ss!=prev:
            num+=1;sub=0
            rows.append(f'<tr class="sslabel"><td colspan="11">Superserie {ss} · sin descanso entre ejercicios</td></tr>')
        elif not ss: num+=1
        label=str(num)
        if ss: label=f'{num}{"ab"[sub]}'; sub+=1
        small=f'<small>{nota}</small>' if nota else ''
        first_in_ss = ss and sub==1
        if ss and not first_in_ss: dcell=''
        elif ss: dcell=f'<td class="c" rowspan="2">{desc}</td>'
        else: dcell=f'<td class="c">{desc}</td>'
        cls=' class="ss"' if ss else ''
        rows.append(f'<tr{cls}><td class="num">{label}</td><td class="img"><img src="img/{id}.jpg" alt=""></td><td class="ex"><b>{n}</b>{small}</td><td class="c">{s}</td><td class="c">{r}</td><td class="c">{rir}</td>{dcell}{W}</tr>')
        prev=ss
    series=sum(int(e[3]) for e in exs)
    pages.append(f'''<div class="page">
<header>
 <div class="brand"><img src="logo-ar.png" alt="AR"><div>
  <div class="r">Coach</div><div class="n">ABRAHAM RODRÍGUEZ</div><div class="h">@abrahamrdz.fit</div></div></div>
 <div class="fields"><div>Cliente:<span class="l"></span></div><div>Fecha de inicio:<span class="l"></span></div></div>
</header>
<div class="kick">Pecho-Espalda / Brazo / Pierna · {dia} de 3</div>
<h1>{nombre.upper()}</h1>
<div class="sub"><span class="tag o">{dia.upper()}</span><span class="tag">{len(exs)} EJERCICIOS · {series} SERIES</span><span class="tag">60–75 MIN</span><span class="tag">NIVEL AVANZADO</span></div>
<div class="warm"><b>Antes de empezar:</b> {warm} <b>RIR</b> = repeticiones que te quedan en reserva al terminar la serie.</div>
<table>
<thead><tr><th></th><th>Movimiento</th><th>Ejercicio</th><th class="c">Series</th><th class="c">Reps</th><th class="c">RIR</th><th class="c">Descanso</th><th class="c">Sem 1</th><th class="c">Sem 2</th><th class="c">Sem 3</th><th class="c">Sem 4</th></tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table>
<div class="bottom">
 <div class="box"><h3>Cómo progresar</h3><ul>
  <li>Anota cada semana la carga que usaste (kg).</li>
  <li>Cuando completes <b>todas las series en el tope del rango</b> con el RIR indicado, sube la carga <b>2.5–5%</b>.</li>
  <li>Controla la bajada en todos los ejercicios; la técnica va antes que el peso.</li></ul></div>
 <div class="box notes"><h3>Notas</h3><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>
</div>
<footer><span><b>Abraham Rodríguez</b> · Coach</span><span>Sígueme en Instagram <b>@abrahamrdz.fit</b></span></footer>
</div>''')
html=f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Pecho-Espalda / Brazo / Pierna</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
open('rutina-3-dias.html','w',encoding='utf-8').write(html)
