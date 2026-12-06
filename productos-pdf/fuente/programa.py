# Plantilla general para PDFs de programas por niveles (formato aprobado de rutinas AR).
# Cada programa define PROG (textos) y NIVELES (fases → días → ejercicios) y llama generar(PROG, NIVELES).
import re

def _css():
    tpl = open('rutina.html', encoding='utf-8').read()
    css = re.search(r'<style>(.*)</style>', tpl, re.S).group(1)
    css = css.replace('.page{', '.page{page-break-after:always;overflow:hidden;')
    css += open('extra_productos.css', encoding='utf-8').read()
    css += '''
.portada .t{font-size:96px}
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
table.big.d7 td{padding:13px 7px}
'''
    return css

HEADER = '''<header>
 <div class="brand"><img src="logo-ar.png" alt="AR"><div>
  <div class="r">Coach</div><div class="n">ABRAHAM RODRÍGUEZ</div><div class="h">@abrahamrdz.fit</div></div></div>
 <div class="fields"><div>Nombre:<span class="l"></span></div><div>Fecha de inicio:<span class="l"></span></div></div>
</header>'''

def _footer(prog):
    return f'<footer><span><b>Abraham Rodríguez</b> · Coach · {prog["nombre"]}</span><span>Sígueme en Instagram <b>@abrahamrdz.fit</b></span></footer>'

def _semanas(prog):
    out, s = [], 1
    for n in prog['semanas_por_fase']:
        out.append(list(range(s, s + n))); s += n
    return out

def portada(prog, nv):
    chips = ''.join(f'<span>{c}</span>' for c in prog['chips'] + [nv['dur'], f'NIVEL {nv["titulo"]}'])
    return f'''<div class="page portada">
<div><img class="mono" src="ar-monograma-hueso.svg" alt="AR"></div>
<div>
 <div class="k">PROGRAMA · NIVEL {nv["titulo"]}</div>
 <div class="t">{prog["portada_titulo"]}</div>
 <div class="s">{prog["portada_sub"]}</div>
 <div class="d">{prog["portada_desc"]}</div>
 <div class="chips">{chips}</div>
</div>
<div class="pie"><div><b>Abraham Rodríguez</b>Coach · @abrahamrdz.fit</div><div>Estructura primero.</div></div>
</div>'''

def como_funciona(prog, nv):
    sems = _semanas(prog)
    rango = lambda l: f'{l[0]}–{l[-1]}' if len(l) > 1 else str(l[0])
    fases = ''.join(f'<div class="paso"><b>{rango(sems[i])}</b><div><strong>Fase {i+1} · {n}</strong>{d}</div></div>'
                    for i, (n, d, _) in enumerate(nv['fases']))
    ult = sems[-1][-1]
    desc_html = '' if prog.get('sin_descarga') else f'<div class="paso"><b>{ult}</b><div><strong>Semana de descarga</strong>Haz las sesiones de la fase 3 con la mitad de las series y RIR 3. No es una semana perdida: es la que te deja llegar fuerte al siguiente bloque.</div></div>'
    sem_html = ''.join(f'<div class="{"on" if t else ""}"><b>{d}</b>{t or "—"}</div>' for d, t in prog['semana'])
    return f'''<div class="page">{HEADER}
<div class="kick">Antes de empezar</div>
<h1>CÓMO FUNCIONA</h1>
<div class="warm" style="margin-top:12px"><b>Este es tu nivel si:</b> {nv["quien"]}</div>
<h2>Las {len(nv["fases"])} fases</h2>
<div class="pasos">{fases}{desc_html}</div>
<h2>Tu semana</h2>
<div class="semana">{sem_html}</div>
<p class="t" style="margin-top:8px">{prog["semana_texto"]}</p>
<h2>Qué es el RIR</h2>
<div class="rir"><div><b>0</b>No sale ni una más.</div><div><b>1</b>Sale una más, justa.</div><div><b>2</b>Salen dos más con buena técnica.</div><div><b>3</b>Salen tres. Ligero para aprender.</div></div>
<div class="aviso"><b>Aviso:</b> consulta a tu médico antes de empezar cualquier programa de ejercicio, sobre todo si tienes alguna lesión o condición de salud. Este programa es general y no sustituye una valoración personalizada. Es para tu uso personal: no se permite revender ni compartir.</div>
{_footer(prog)}</div>'''

def calentamiento(prog):
    p = ''.join(f'<div class="paso"><b>{t}</b><div><strong>{h}</strong>{d}</div></div>' for t, h, d in prog['calentamiento'])
    prog_reglas = [
      ('Regla base', 'Cuando completes <b>todas las series en el tope del rango</b> con el RIR indicado, la siguiente semana sube la carga 2.5–5% (en mancuernas, al siguiente par).' + prog.get('regla_base_extra', '')),
      ('Si no llegas', 'Si no llegas al mínimo del rango, deja el mismo peso la siguiente semana. Si te pasa dos semanas seguidas, baja 5–10%.'),
      ('Al cambiar de fase', 'Los rangos bajan, así que sube la carga respecto a la fase anterior. Usa las primeras series de la semana 1 de cada fase para encontrarla.'),
      ('Serie tope', 'En la fase 3 (intermedio y avanzado), la serie tope es la más pesada del día. Las de respaldo van con 10% menos.'),
    ]
    if prog.get('reglas'):
        prog_reglas = prog['reglas']
    elif prog.get('sin_serie_tope'):
        prog_reglas = [r for r in prog_reglas if r[0] != 'Serie tope'] + [prog.get('regla_extra', ('Constancia', 'Al principio, llegar los 3 días vale más que el peso que levantes. El peso sube solo.'))]
    pr = ''.join(f'<div><b>{h}</b><p>{d}</p></div>' for h, d in prog_reglas)
    return f'''<div class="page">{HEADER}
<div class="kick">Siempre, antes de cada sesión</div>
<h1>CALENTAMIENTO</h1>
<div class="sub"><span class="tag o">10 MINUTOS</span><span class="tag">{prog.get("calent_tag", "+ SERIES DE APROXIMACIÓN")}</span></div>
<div class="pasos">{p}</div>
<h2>Cómo progresar</h2>
<div class="mp">{pr}</div>
<div class="warm" style="margin-top:14px"><b>La técnica va antes que el peso.</b> Controla la bajada en todos los ejercicios y no sacrifiques el rango para subir carga.</div>
{_footer(prog)}</div>'''

def dia_page(prog, nv, fi, fase, dnombre, exs):
    nfase, desc, _ = fase
    sems = _semanas(prog)
    semanas = sems[fi]
    ult = 0 if prog.get('sin_descarga') else sems[-1][-1]
    th_sem = ''.join(f'<th class="c">Sem {s}{" · Desc." if s == ult else ""}</th>' for s in semanas)
    ncols = 6 + len(semanas)
    rows, num, prev, sub = [], 0, None, 0
    for (n, nota, s, r, rir, dsc, ss) in exs:
        if ss and ss != prev:
            num += 1; sub = 0
            rows.append(f'<tr class="sslabel"><td colspan="{ncols}">Superserie · sin descanso entre ejercicios</td></tr>')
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
        rows.append(f'<tr{cls}><td class="num">{label}</td><td class="ex"><b>{n}</b>{small}</td><td class="c">{s}</td><td class="c">{r}</td><td class="c">{rir}</td>{dcell}{"<td class=\"w\"></td>" * len(semanas)}</tr>')
        prev = ss
    series = sum(int(e[2]) for e in exs)
    dens = 'd7' if len(exs) >= 7 else ('d6' if len(exs) == 6 else '')
    nota_desc = '' if prog.get('sin_descarga') else f'<li><b>Semana {ult} (descarga):</b> mitad de las series, mismo peso de la semana {ult-1}, RIR 3.</li>' if fi == len(sems) - 1 else ''
    return f'''<div class="page">{HEADER}
<div class="kick">{prog["nombre"]} · {nv["titulo"].capitalize()} · Fase {fi+1} · Semanas {semanas[0]}–{semanas[-1]}</div>
<h1>{dnombre.upper()} · {nfase.upper()}</h1>
<div class="sub"><span class="tag o">FASE {fi+1}</span><span class="tag">{len(exs)} EJERCICIOS · {series} SERIES</span><span class="tag">{nv["dur"]}</span><span class="tag">NIVEL {nv["titulo"]}</span></div>
<div class="warm"><b>Esta fase:</b> {desc} Haz el calentamiento de la página {3 + len(prog.get("extras", []))} antes de empezar.</div>
<table class="big {dens}">
<thead><tr><th></th><th>Ejercicio</th><th class="c">Series</th><th class="c">Reps</th><th class="c">RIR</th><th class="c">Descanso</th>{th_sem}</tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table>
<div class="bottom big-bottom" style="margin-top:20px">
 <div class="box"><h3>Recuerda</h3><ul>
  {prog.get("recuerda", "<li>Anota en cada semana la carga que usaste (kg).</li><li>Todas las series en el tope del rango con el RIR indicado = sube 2.5–5%.</li>")}
  {nota_desc}</ul></div>
 <div class="box notes"><h3>Notas</h3><div class="ln"></div><div class="ln"></div><div class="ln"></div></div>
</div>
{_footer(prog)}</div>'''

def cierre(prog):
    ofs = ''
    for i, (k, n, p) in enumerate(prog['ofertas']):
        ofs += f'<div class="oferta{"" if i == 0 else " claro"}"><div class="k">{k}</div><div class="n">{n}</div><div class="p">{p}</div></div>'
    ult = sum(prog['semanas_por_fase'])
    comp = ult if prog.get('sin_descarga') else ult - 1
    return f'''<div class="page">{HEADER}
<div class="kick">Terminaste las {ult} semanas</div>
<h1 style="font-size:36px">¿QUÉ SIGUE?</h1>
<p class="t" style="margin-top:14px">{prog.get("cierre_txt", f"Compara tus cargas de la semana 1 con las de la semana {comp}.")} Eso que ves en la tabla es tu progreso, y es el mejor punto de partida para lo que sigue.</p>
{ofs}
<div class="aviso">Con cabeza, con gusto. · Estructura primero.</div>
{_footer(prog)}</div>'''

def generar(prog, niveles):
    css = _css()
    for clave, nv in niveles.items():
        pages = [portada(prog, nv), como_funciona(prog, nv)] + [f(prog) for f in prog.get('extras', [])] + [calentamiento(prog)]
        for fi, fase in enumerate(nv['fases']):
            for dnombre, exs in fase[2]:
                pages.append(dia_page(prog, nv, fi, fase, dnombre, exs))
        pages.append(cierre(prog))
        html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{prog["nombre"]} · {nv["titulo"].capitalize()} · Abraham Rodríguez</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
        open(f'{prog["slug"]}-{clave}.html', 'w', encoding='utf-8').write(html)
        print('ok', prog['slug'], clave, len(pages), 'páginas')
