# Junta los carruseles en un solo PPTX editable: carruseles-abrahamrdz.pptx
# Requiere haber corrido `node render.js` en cada carpeta (layout.json).
import json, re, os, glob
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
PX = 9525
R = os.path.dirname(os.path.abspath(__file__))
def rgb(s):
    r, g, b = [int(float(v)) for v in re.findall(r'[\d.]+', s)[:3]]; return RGBColor(r, g, b)
MEDIO = {500: 'Montserrat Medium', 600: 'Montserrat SemiBold'}
pres = Presentation(); pres.slide_width = Emu(1080 * PX); pres.slide_height = Emu(1350 * PX)
blank = pres.slide_layouts[6]
for carpeta in sorted(glob.glob(os.path.join(R, '0*-*'))):
    D = os.path.join(carpeta, 'fuente'); L = json.load(open(os.path.join(D, 'layout.json')))
    nombre = os.path.basename(carpeta)
    for n, sd in enumerate(L, 1):
        s = pres.slides.add_slide(blank)
        s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(sd['bg'])
        it_ = sd['items']
        items = [i for i in it_ if i['t'] == 'img'] + [i for i in it_ if i['t'] == 'rect' and not i.get('top')] + \
                [i for i in it_ if i['t'] == 'text'] + [i for i in it_ if i['t'] == 'rect' and i.get('top')]
        for it in items:
            x, y, w, h = [Emu(round(it[k] * PX)) for k in ('x', 'y', 'w', 'h')]
            if it['t'] == 'img':
                src = it['src'].replace('.svg', '.png')
                pic = s.shapes.add_picture(os.path.join(D, src), x, y, w, h); pic.name = os.path.basename(src)
            elif it['t'] == 'rect':
                r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
                r.fill.solid(); r.fill.fore_color.rgb = rgb(it['color']); r.line.fill.background(); r.shadow.inherit = False
            else:
                tb = s.shapes.add_textbox(x - Emu(4 * PX), y, w + Emu(60 * PX), h)
                tf = tb.text_frame; tf.word_wrap = False; tf.auto_size = None
                tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.margin_left = Emu(4 * PX)
                tf.vertical_anchor = MSO_ANCHOR.TOP
                for k, line in enumerate(it['lines']):
                    para = tf.paragraphs[0] if k == 0 else tf.add_paragraph()
                    para.line_spacing = Pt(max([r['lh'] for r in line] or [it['base']['lh']]) * 0.75)
                    for j, r in enumerate(line):
                        t = r['text']
                        if j == 0: t = t.lstrip()
                        if j == len(line) - 1: t = t.rstrip()
                        if not t: continue
                        if r['upper']: t = t.upper()
                        run = para.add_run(); run.text = t; f = run.font
                        f.size = Pt(r['size'] * 0.75); f.color.rgb = rgb(r['color'])
                        f.name = 'Montserrat' if r['weight'] >= 700 else MEDIO.get(r['weight'], 'Montserrat'); f.bold = r['weight'] >= 700
                        if r['spacing']: run._r.get_or_add_rPr().set('spc', str(round(r['spacing'] * 0.75 * 100)))
        s.notes_slide.notes_text_frame.text = f'{nombre} · slide {n}/{len(L)}'
pres.core_properties.title = 'Carruseles · @abrahamrdz.fit'; pres.core_properties.author = 'Abraham Rodríguez'
out = os.path.join(R, 'carruseles-abrahamrdz.pptx'); pres.save(out); print(out, len(pres.slides), 'slides')
