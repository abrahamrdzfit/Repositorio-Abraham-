# Genera ../carrusel-quien-soy.pptx (texto editable) a partir de layout.json (node render.js primero).
# Lienzo 1080×1350 px = 11.25 × 14.0625 in. Fuente: Montserrat (instalar desde Google Fonts).
import json, re, os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from PIL import Image
PX = 9525
D = os.path.dirname(os.path.abspath(__file__))
L = json.load(open(os.path.join(D, 'layout.json')))
def rgb(s):
    r, g, b = [int(float(v)) for v in re.findall(r'[\d.]+', s)[:3]]; return RGBColor(r, g, b)
FUENTE = {500: 'Montserrat Medium', 600: 'Montserrat SemiBold', 700: 'Montserrat', 800: 'Montserrat ExtraBold', 900: 'Montserrat Black'}
pres = Presentation(); pres.slide_width = Emu(1080 * PX); pres.slide_height = Emu(1350 * PX)
blank = pres.slide_layouts[6]
for n, sd in enumerate(L, 1):
    s = pres.slides.add_slide(blank)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(sd['bg'])
    items = [i for i in sd['items'] if i['t'] == 'img'] + [i for i in sd['items'] if i['t'] == 'rect' and not i.get('top')] + [i for i in sd['items'] if i['t'] == 'text'] + [i for i in sd['items'] if i['t'] == 'rect' and i.get('top')]
    for it in items:
        x, y, w, h = [Emu(round(it[k] * PX)) for k in ('x', 'y', 'w', 'h')]
        if it['t'] == 'img':
            src = it['src'].replace('.svg', '.png'); p = os.path.join(D, src)
            pic = s.shapes.add_picture(p, x, y, w, h); pic.name = os.path.basename(src)
        elif it['t'] == 'rect':
            r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
            r.fill.solid(); r.fill.fore_color.rgb = rgb(it['color']); r.line.fill.background(); r.shadow.inherit = False
        else:
            b = it['base']
            tb = s.shapes.add_textbox(x - Emu(4 * PX), y, w + Emu(60 * PX), h)
            tf = tb.text_frame; tf.word_wrap = False; tf.auto_size = None
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            tf.margin_left = Emu(4 * PX); tf.vertical_anchor = MSO_ANCHOR.TOP
            lines = [l for l in it['lines']]
            for k, line in enumerate(lines):
                para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                lh = max([r['lh'] for r in line] or [b['lh']])
                para.line_spacing = Pt(lh * 0.75)
                for j, r in enumerate(line):
                    t = r['text']
                    if j == 0: t = t.lstrip()
                    if j == len(line) - 1: t = t.rstrip()
                    if not t: continue
                    if r['upper']: t = t.upper()
                    run = para.add_run(); run.text = t
                    f = run.font; f.size = Pt(r['size'] * 0.75); f.color.rgb = rgb(r['color'])
                    f.name = 'Montserrat' if r['weight'] >= 700 else FUENTE.get(r['weight'], 'Montserrat'); f.bold = r['weight'] >= 700
                    if r['spacing']: run._r.get_or_add_rPr().set('spc', str(round(r['spacing'] * 0.75 * 100)))
pres.core_properties.title = 'Carrusel · Oferta: deja de empezar cada lunes · @abrahamrdz.fit'
pres.core_properties.author = 'Abraham Rodríguez'
out = os.path.join(D, '..', 'carrusel-' + os.path.basename(os.path.dirname(D)).split('-',1)[1] + '.pptx'); pres.save(out); print(out)
