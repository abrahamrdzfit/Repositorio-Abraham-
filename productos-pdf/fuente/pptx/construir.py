# Arma un PPTX editable (cuadros de texto y formas nativas) a partir del JSON de extraer.js.
# Uso: python3 construir.py datos.json salida.pptx
import json, sys, os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

PX = 9525  # EMU por px CSS (96 dpi)
AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTE = os.path.join(AQUI, '..')

NOMBRES = {
 'rutina-express.html': 'Rutina Express 7 días (gratis · RUTINA)',
 'recetario.html': 'Recetario 16 recetas (gratis · RECETAS)',
 'tecnica.html': 'Guía de técnica · 10 ejercicios (TECNICA)',
 'gym-desde-cero-principiante.html': 'Gym desde cero · 8 semanas (CERO)',
 'rutina-casa-principiante.html': 'Rutina en casa · 4 semanas (CASA)',
}
for pre, nom, kw in [('gluteo', 'Glúteo 12 semanas', 'GLUTEO'), ('torso-brazos', 'Torso y Brazos 10 semanas', 'TORSO'),
                     ('full-body', 'Full Body 8 semanas', 'FULLBODY'), ('casa-mancuernas', 'Casa con mancuernas 8 semanas', 'MANCUERNAS')]:
    for n in ('principiante', 'intermedio', 'avanzado'):
        NOMBRES[f'{pre}-{n}.html'] = f'{nom} · {n.capitalize()} ({kw})'

def familia(fw):
    # Montserrat estática: cada peso es una familia en PowerPoint.
    if fw >= 850: return 'Montserrat Black', False
    if fw >= 750: return 'Montserrat ExtraBold', False
    if fw >= 650: return 'Montserrat', True
    if fw >= 550: return 'Montserrat SemiBold', False
    if fw >= 450: return 'Montserrat Medium', False
    return 'Montserrat', False

def rgb(h): return RGBColor.from_string(h.upper())

def sin_estilo(s):
    st = s._element.find(qn('p:style'))
    if st is not None: s._element.remove(st)

def poligono(slide, it):
    x, y, w, h = it['x'], it['y'], it['w'], it['h']
    pts = [(int((x + fx * w) * PX), int((y + fy * h) * PX)) for fx, fy in it['clip']]
    fb = slide.shapes.build_freeform(pts[0][0], pts[0][1], scale=1.0)
    fb.add_line_segments(pts[1:], close=True)
    s = fb.convert_to_shape()
    s.fill.solid(); s.fill.fore_color.rgb = rgb(it['bg']); s.line.fill.background(); sin_estilo(s)

def fondo_imagen(slide, png):
    # Imagen de fondo de la diapositiva (no se puede seleccionar ni mover por error).
    _, rid = slide.part.get_or_add_image_part(png)
    from lxml import etree
    csld = slide._element.find(qn('p:cSld'))
    viejo = csld.find(qn('p:bg'))
    if viejo is not None: csld.remove(viejo)
    bg = etree.SubElement(csld, qn('p:bg')); csld.remove(bg); csld.insert(0, bg)
    bgpr = etree.SubElement(bg, qn('p:bgPr'))
    bf = etree.SubElement(bgpr, qn('a:blipFill'), {'dpi': '0', 'rotWithShape': '1'})
    etree.SubElement(bf, qn('a:blip'), {qn('r:embed'): rid})
    etree.SubElement(bf, qn('a:srcRect'))
    st = etree.SubElement(bf, qn('a:stretch')); etree.SubElement(st, qn('a:fillRect'))
    etree.SubElement(bgpr, qn('a:effectLst'))

def caja(slide, it):
    x, y, w, h = it['x'], it['y'], it['w'], it['h']
    bw, bc = it['bw'], it['bc']
    if it.get('clip') and it['bg']:
        return poligono(slide, it)
    todos = all(abs(bw[i] - bw[0]) < .1 and bc[i] == bc[0] for i in range(4)) and bw[0] > 0
    if it['bg'] or todos:
        forma = MSO_SHAPE.ROUNDED_RECTANGLE if it['rad'] > 0 else MSO_SHAPE.RECTANGLE
        s = slide.shapes.add_shape(forma, Emu(int(x * PX)), Emu(int(y * PX)), Emu(int(w * PX)), Emu(int(h * PX)))
        if forma == MSO_SHAPE.ROUNDED_RECTANGLE:
            s.adjustments[0] = min(.5, it['rad'] / max(1, min(w, h)))
        if it['bg']:
            s.fill.solid(); s.fill.fore_color.rgb = rgb(it['bg'])
        else:
            s.fill.background()
        if todos:
            s.line.color.rgb = rgb(bc[0]); s.line.width = Emu(int(bw[0] * PX))
        else:
            s.line.fill.background()
        sin_estilo(s)
    if not todos:  # bordes por lado como rectángulos delgados
        lados = [(x, y, w, bw[0]), (x + w - bw[1], y, bw[1], h), (x, y + h - bw[2], w, bw[2]), (x, y, bw[3], h)]
        for i, (lx, ly, lw, lh) in enumerate(lados):
            if bw[i] > 0 and bc[i]:
                s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Emu(int(lx * PX)), Emu(int(ly * PX)), Emu(max(1, int(lw * PX))), Emu(max(1, int(lh * PX))))
                s.fill.solid(); s.fill.fore_color.rgb = rgb(bc[i]); s.line.fill.background(); sin_estilo(s)

def texto(slide, it):
    pad = 4
    w = it['w'] + pad * 2 + (6 if it['una'] else 4)
    tb = slide.shapes.add_textbox(Emu(int((it['x'] - pad) * PX)), Emu(int(it['y'] * PX)), Emu(int(w * PX)), Emu(int(max(it['h'], 8) * PX)))
    tf = tb.text_frame
    tf.margin_left = tf.margin_right = Emu(pad * PX); tf.margin_top = tf.margin_bottom = 0
    tf.word_wrap = not it['una']
    tf.auto_size = None
    tf.vertical_anchor = MSO_ANCHOR.TOP
    al = {'center': PP_ALIGN.CENTER, 'right': PP_ALIGN.RIGHT, 'end': PP_ALIGN.RIGHT}.get(it['align'], PP_ALIGN.LEFT)
    for i, runs in enumerate(it['paras']):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = al
        if it['lh']:
            p.line_spacing = Pt(it['lh'] * .75)
        for r in runs:
            run = p.add_run(); run.text = r['tx']
            f = run.font; fam, bold = familia(r['fw'])
            f.name = fam; f.bold = bold; f.italic = r['it']; f.size = Pt(round(r['fs'] * .75 * 2) / 2)
            f.color.rgb = rgb(r['c'])
            rpr = run._r.get_or_add_rPr()
            if r['ls']:
                rpr.set('spc', str(int(round(r['ls'] * .75 * 100))))

def main(datos, salida, ancho=816, alto=1056):
    data = json.load(open(datos, encoding='utf-8')) if isinstance(datos, str) else datos
    prs = Presentation()
    prs.slide_width, prs.slide_height = Emu(ancho * PX), Emu(alto * PX)
    blank = prs.slide_layouts[6]
    total = 0
    for doc in data:
        nombre = NOMBRES.get(doc['archivo'], doc['archivo'])
        for j, pg in enumerate(doc['paginas']):
            s = prs.slides.add_slide(blank)
            if pg.get('fondoPng'): fondo_imagen(s, pg['fondoPng'])
            else: bgf = s.background.fill; bgf.solid(); bgf.fore_color.rgb = rgb(pg['fondo'])
            for it in pg['items']:
                if it['t'] == 'box': caja(s, it)
                elif it['t'] == 'text': texto(s, it)
                elif it['t'] == 'img':
                    src = it.get('png') or it['src']
                    if it.get('png'): pass
                    elif src.endswith('.svg'): src = os.path.join(os.path.dirname(datos), src[:-4] + '.png')
                    else: src = os.path.join(FUENTE, src)
                    s.shapes.add_picture(src, Emu(int(it['x'] * PX)), Emu(int(it['y'] * PX)), Emu(int(it['w'] * PX)), Emu(int(it['h'] * PX)))
            s.notes_slide.notes_text_frame.text = pg.get('nota') or f'{nombre} · página {j + 1}'
            total += 1
    prs.save(salida)
    print('ok', total, 'diapositivas')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
