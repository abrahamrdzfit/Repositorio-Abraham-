# Genera el PDF «Recetario: 16 recetas + plan del domingo + modo posada» (gratis, palabra RECETAS).
# Las calorías y macros se calculan con la tabla ALIM (valores aproximados por 100 g, cocido o crudo como se indica).
# Uso: cd productos-pdf/fuente && python3 gen_recetario.py && node render.js recetario.html ../recetario-16-recetas.pdf
import re

# kcal, proteína, carbohidratos, grasa por 100 g
ALIM = {
 'huevo': (143, 12.6, 0.7, 9.5), 'clara': (52, 10.9, 0.7, 0.2), 'avena': (379, 13.2, 67.7, 6.5),
 'platano': (89, 1.1, 22.8, 0.3), 'leche': (35, 3.4, 5.0, 0.1), 'yogur': (59, 10.3, 3.6, 0.4),
 'fresa': (32, 0.7, 7.7, 0.3), 'cacahuate': (588, 25, 20, 50), 'tortilla': (218, 5.7, 44.6, 2.9),
 'frijol': (132, 8.9, 23.7, 0.5), 'panela': (255, 18, 3, 18), 'aguacate': (160, 2, 8.5, 14.7),
 'pollo': (165, 31, 0, 3.6), 'arroz': (130, 2.7, 28, 0.3), 'molida': (176, 20, 0, 10),
 'atun': (116, 25.5, 0, 0.8), 'papa': (87, 1.9, 20, 0.1), 'calabacita': (17, 1.2, 3.1, 0.3),
 'jitomate': (18, 0.9, 3.9, 0.2), 'cebolla': (40, 1.1, 9.3, 0.1), 'lechuga': (15, 1.4, 2.9, 0.2),
 'pasta': (158, 5.8, 31, 0.9), 'salmon': (208, 20, 0, 13), 'tilapia': (96, 20, 0, 1.7),
 'pan': (247, 13, 41, 3.4), 'pavo': (104, 17, 2, 3), 'aceite': (884, 0, 0, 100),
 'proteina': (400, 80, 8, 6.7), 'camote': (90, 2, 20.7, 0.2), 'nopal': (16, 1.3, 3.3, 0.1),
 'brocoli': (34, 2.8, 6.6, 0.4), 'pepino': (15, 0.7, 3.6, 0.1), 'miel': (304, 0.3, 82, 0),
 'cacao': (228, 19.6, 57.9, 13.7), 'champinon': (22, 3.1, 3.3, 0.3), 'espinaca': (23, 2.9, 3.6, 0.4),
 'granola': (471, 10, 64, 20), 'chia': (486, 16.5, 42, 30.7), 'elote': (86, 3.3, 19, 1.4),
 'arrachera': (190, 20, 0, 12), 'pimiento': (26, 1, 6, 0.3),
}

# Cada ingrediente: (texto, clave en ALIM o None, gramos)
R = [
 # ---------- DESAYUNOS ----------
 dict(cat='Desayuno', n='Huevos a la mexicana con frijoles', t='15 min', ing=[
   ('2 huevos', 'huevo', 100), ('2 claras', 'clara', 66), ('½ jitomate picado', 'jitomate', 60),
   ('¼ de cebolla picada', 'cebolla', 20), ('Chile serrano al gusto', None, 0), ('1 cdita de aceite', 'aceite', 5),
   ('⅓ taza de frijoles de la olla', 'frijol', 80), ('2 tortillas de maíz', 'tortilla', 60)],
   pasos=['Sofríe jitomate, cebolla y chile en el aceite 2–3 min.', 'Agrega huevos y claras batidos con sal y revuelve a fuego medio.', 'Sirve con los frijoles calientes y las tortillas.'],
   tip='Las claras suman proteína sin hacer el plato más pesado.'),
 dict(cat='Desayuno', n='Avena de fresa para llevar', t='5 min + noche', ing=[
   ('½ taza de avena', 'avena', 40), ('⅔ taza de leche descremada', 'leche', 150), ('½ taza de yogur griego natural', 'yogur', 100),
   ('6 fresas en cubos', 'fresa', 80), ('1 cdita de chía', 'chia', 8), ('1 cdita de miel', 'miel', 5)],
   pasos=['Mezcla avena, leche, yogur, chía y miel en un frasco.', 'Tapa y deja en el refri toda la noche.', 'En la mañana agrega las fresas y listo.'],
   tip='Prepara 3 frascos el domingo y tienes desayuno hasta el miércoles.'),
 dict(cat='Desayuno', n='Molletes de pavo con pico de gallo', t='10 min', ing=[
   ('2 rebanadas de pan integral', 'pan', 60), ('¼ taza de frijoles refritos sin manteca', 'frijol', 60),
   ('40 g de queso panela rallado', 'panela', 40), ('2 rebanadas de jamón de pavo', 'pavo', 40),
   ('Pico de gallo: jitomate y cebolla', 'jitomate', 40), ('', 'cebolla', 15)],
   pasos=['Unta los frijoles en el pan y agrega jamón y panela.', 'Hornea o pon en el comal tapado 5 min.', 'Sirve con el pico de gallo encima.'],
   tip='El panela gratina menos que el manchego, pero aporta más proteína.'),
 dict(cat='Desayuno', n='Hot cakes de avena y plátano', t='15 min', ing=[
   ('½ taza de avena', 'avena', 40), ('½ plátano', 'platano', 60), ('1 huevo', 'huevo', 50), ('2 claras', 'clara', 66),
   ('½ scoop de proteína de vainilla', 'proteina', 15), ('Canela y polvo para hornear', None, 0), ('2 cditas de crema de cacahuate', 'cacahuate', 10)],
   pasos=['Licúa todo menos la crema de cacahuate.', 'Cocina en sartén antiadherente a fuego bajo, 2 min por lado.', 'Sirve con la crema de cacahuate encima.'],
   tip='Si no tienes proteína, agrega otra clara.'),
 # ---------- COMIDAS ----------
 dict(cat='Comida', n='Bowl de pollo estilo burrito', t='15 min (con todo cocido)', ing=[
   ('130 g de pechuga de pollo cocida', 'pollo', 130), ('¾ taza de arroz cocido', 'arroz', 150), ('¼ taza de frijoles', 'frijol', 60),
   ('¼ taza de elote', 'elote', 40), ('Jitomate y lechuga', 'jitomate', 40), ('', 'lechuga', 30), ('¼ de aguacate', 'aguacate', 40)],
   pasos=['Sazona el pollo con comino, ajo, sal y limón y desmenúzalo.', 'Arma el bowl: arroz, frijoles, pollo, elote y verduras.', 'Termina con aguacate y salsa al gusto.'],
   tip='Con el plan del domingo, este bowl se arma en 5 minutos.'),
 dict(cat='Comida', n='Tacos de arrachera con nopales', t='20 min', ing=[
   ('120 g de arrachera', 'arrachera', 120), ('2 nopales', 'nopal', 100), ('¼ de cebolla en rodajas', 'cebolla', 30),
   ('3 tortillas de maíz', 'tortilla', 90), ('¼ de aguacate', 'aguacate', 30), ('Salsa y limón', None, 0)],
   pasos=['Asa la arrachera 3–4 min por lado y córtala en tiras.', 'Asa nopales y cebolla en el mismo comal.', 'Arma los tacos con aguacate y salsa.'],
   tip='Carne asada sin dejarla: solo ajusta cuántas tortillas.'),
 dict(cat='Comida', n='Picadillo con papa y calabacita', t='25 min', ing=[
   ('130 g de carne molida de res (90/10)', 'molida', 130), ('1 papa chica en cubos', 'papa', 120), ('1 calabacita en cubos', 'calabacita', 100),
   ('½ jitomate', 'jitomate', 60), ('¼ de cebolla', 'cebolla', 20), ('1 cdita de aceite', 'aceite', 5), ('2 tortillas de maíz', 'tortilla', 60)],
   pasos=['Dora la carne con la cebolla en el aceite.', 'Agrega la papa y el jitomate licuado; tapa 10 min.', 'Agrega la calabacita, cocina 5 min más y sirve con tortillas.'],
   tip='Rinde bien en tupper: haz doble y guarda la mitad.'),
 dict(cat='Comida', n='Pasta con atún y espinaca', t='15 min', ing=[
   ('1 taza de pasta cocida', 'pasta', 160), ('1 lata de atún en agua drenada', 'atun', 100), ('½ jitomate en cubos', 'jitomate', 60),
   ('1 puño de espinaca', 'espinaca', 40), ('2 cditas de aceite de oliva', 'aceite', 8), ('Ajo, sal y pimienta', None, 0)],
   pasos=['Saltea el ajo en el aceite y agrega el jitomate.', 'Agrega espinaca y atún, mezcla 2 min.', 'Incorpora la pasta caliente y sazona.'],
   tip='Funciona frío también: comida para llevar al trabajo.'),
 dict(cat='Comida', n='Salmón con camote y brócoli', t='25 min', ing=[
   ('130 g de salmón', 'salmon', 130), ('1 camote chico', 'camote', 150), ('1 taza de brócoli', 'brocoli', 120),
   ('1 cdita de aceite de oliva', 'aceite', 5), ('Limón, ajo y paprika', None, 0)],
   pasos=['Hornea el camote en cubos con paprika 20 min a 200 °C.', 'Agrega el salmón y el brócoli a la charola los últimos 12 min.', 'Termina con limón.'],
   tip='Todo en una charola: menos trastes.'),
 # ---------- CENAS ----------
 dict(cat='Cena', n='Tostadas de atún', t='10 min', ing=[
   ('1 lata de atún en agua drenada', 'atun', 100), ('3 tostadas horneadas', 'tortilla', 60), ('Pepino, jitomate y cebolla picados', 'pepino', 40),
   ('', 'jitomate', 40), ('', 'cebolla', 15), ('2 cdas de yogur griego (en vez de mayonesa)', 'yogur', 20), ('¼ de aguacate', 'aguacate', 30)],
   pasos=['Mezcla atún, verduras, yogur, limón y sal.', 'Sirve sobre las tostadas.', 'Termina con aguacate y salsa.'],
   tip='El yogur da la cremosidad de la mayonesa con más proteína.'),
 dict(cat='Cena', n='Quesadillas de champiñón con panela', t='15 min', ing=[
   ('3 tortillas de maíz', 'tortilla', 90), ('60 g de queso panela', 'panela', 60), ('1 taza de champiñones', 'champinon', 100),
   ('1 puño de espinaca', 'espinaca', 30), ('Salsa de jitomate', 'jitomate', 40)],
   pasos=['Saltea champiñones y espinaca con sal y ajo.', 'Rellena las tortillas con panela y las verduras.', 'Dóralas en el comal y sirve con salsa.'],
   tip='Agrega pollo deshebrado si quieres más proteína.'),
 dict(cat='Cena', n='Tilapia al limón con ensalada', t='15 min', ing=[
   ('150 g de filete de tilapia', 'tilapia', 150), ('½ taza de arroz cocido', 'arroz', 100), ('Lechuga, jitomate y pepino', 'lechuga', 50),
   ('', 'jitomate', 50), ('', 'pepino', 50), ('1½ cditas de aceite de oliva', 'aceite', 7)],
   pasos=['Sazona la tilapia con limón, ajo y pimienta.', 'Cocínala en sartén con la mitad del aceite, 3 min por lado.', 'Sirve con arroz y la ensalada con el resto del aceite.'],
   tip='Cena ligera que sí llena.'),
 dict(cat='Cena', n='Omelette de espinaca y champiñón', t='10 min', ing=[
   ('2 huevos', 'huevo', 100), ('2 claras', 'clara', 66), ('1 puño de espinaca', 'espinaca', 40), ('½ taza de champiñones', 'champinon', 60),
   ('30 g de queso panela', 'panela', 30), ('1 rebanada de pan integral', 'pan', 30)],
   pasos=['Saltea las verduras 2 min.', 'Agrega huevos y claras batidos; tapa a fuego bajo.', 'Pon el panela, dobla y sirve con el pan tostado.'],
   tip='Si cenas tarde, este es el más rápido.'),
 # ---------- SNACKS ----------
 dict(cat='Snack', n='Yogur con fresas y granola', t='3 min', ing=[
   ('¾ taza de yogur griego natural', 'yogur', 170), ('6 fresas', 'fresa', 80), ('2 cdas de granola', 'granola', 20), ('1 cdita de miel', 'miel', 5)],
   pasos=['Sirve el yogur.', 'Agrega fresas, granola y miel.'],
   tip='La granola al final para que quede crujiente.'),
 dict(cat='Snack', n='Licuado de chocolate y plátano', t='3 min', ing=[
   ('1 taza de leche descremada', 'leche', 250), ('1 scoop de proteína', 'proteina', 30), ('1 plátano', 'platano', 100),
   ('1 cdita de cacao en polvo', 'cacao', 5), ('2 cditas de crema de cacahuate', 'cacahuate', 10), ('Hielo', None, 0)],
   pasos=['Licúa todo con hielo.'],
   tip='Buen post-entreno si no te da tiempo de comer completo.'),
 dict(cat='Snack', n='Pudín de chía y cacao', t='5 min + 2 h', ing=[
   ('2 cdas de chía', 'chia', 20), ('⅔ taza de leche descremada', 'leche', 150), ('1 cdita de cacao en polvo', 'cacao', 5),
   ('2 cditas de miel', 'miel', 8), ('½ plátano en rodajas', 'platano', 50)],
   pasos=['Mezcla chía, leche, cacao y miel.', 'Refrigera mínimo 2 horas, moviendo a los 15 min.', 'Sirve con el plátano.'],
   tip='Para el antojo dulce de la noche.'),
]

def macros(ing):
    k = p = c = g = 0
    for _, key, gr in ing:
        if key:
            a = ALIM[key]; f = gr / 100
            k += a[0] * f; p += a[1] * f; c += a[2] * f; g += a[3] * f
    return round(k / 10) * 10, round(p), round(c), round(g)

tpl = open('rutina.html', encoding='utf-8').read()
css = re.search(r'<style>(.*)</style>', tpl, re.S).group(1)
css = css.replace('.page{', '.page{page-break-after:always;overflow:hidden;')
css += '''
.kick{font-size:10px;font-weight:800;letter-spacing:2px;color:var(--ocre);text-transform:uppercase;margin-top:18px}
h1{margin-top:4px}
h2{font-size:11px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;color:var(--olivo);margin:16px 0 8px}
p.t{font-size:11px;line-height:1.6;margin-bottom:6px}
.portada{background:var(--olivo);color:var(--hueso);padding:.8in .75in .6in;justify-content:space-between}
.portada .mono{height:70px}
.portada .k{font-size:12px;font-weight:700;letter-spacing:4px;color:#E2BC72}
.portada .t{font-weight:900;font-size:84px;line-height:.95;letter-spacing:-3px;margin-top:14px}
.portada .s{font-weight:800;font-size:26px;letter-spacing:5px;color:#E2BC72;margin-top:18px}
.portada .d{font-size:15px;line-height:1.55;font-weight:500;max-width:5.2in;margin-top:28px;color:#EDE8DE}
.portada .chips{display:flex;gap:10px;margin-top:26px;flex-wrap:wrap}
.portada .chips span{border:2px solid #EDE8DE;font-size:10px;font-weight:800;letter-spacing:1.5px;padding:7px 12px}
.portada .pie{display:flex;justify-content:space-between;align-items:flex-end;font-size:11px;font-weight:600;color:#EDE8DE}
.portada .pie b{display:block;font-size:15px;font-weight:800;color:var(--hueso)}
.indice{display:grid;grid-template-columns:1fr 1fr;gap:0 24px;margin-top:4px}
.indice div{display:flex;gap:10px;font-size:10.5px;padding:6px 0;border-bottom:1px solid #ddd6c6}
.indice div b{color:var(--ocre);font-weight:900;width:22px}
.indice div i{font-style:normal;margin-left:auto;color:#6d6857;font-size:9px;font-weight:700;letter-spacing:1px;text-transform:uppercase}
.receta{border-top:3px solid var(--olivo);padding-top:12px;margin-top:16px;flex:1;display:flex;flex-direction:column}
.receta + .receta{margin-top:18px}
.rh{display:flex;align-items:baseline;gap:12px}
.rh .num{font-weight:900;font-size:30px;color:var(--ocre);letter-spacing:-1px}
.rh .nom{font-weight:900;font-size:25px;color:var(--olivo);letter-spacing:-.5px;line-height:1.05;text-transform:uppercase}
.rmeta{display:flex;gap:8px;margin:8px 0 10px;flex-wrap:wrap}
.mac{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:10px}
.mac div{background:var(--arena);padding:7px 10px;font-size:8.5px;font-weight:700;letter-spacing:1px;color:#6d6857;text-transform:uppercase}
.mac div b{display:block;font-size:20px;font-weight:900;color:var(--carbon);letter-spacing:0;text-transform:none}
.rcuerpo{display:grid;grid-template-columns:1fr 1.15fr;gap:18px}
.rcuerpo h3{font-size:10.5px;font-weight:800;letter-spacing:1.5px;text-transform:uppercase;color:var(--olivo);margin-bottom:5px}
.rcuerpo ul{list-style:none}
.rcuerpo ul li{font-size:12px;line-height:1.45;padding:4px 0;border-bottom:1px dotted #ddd6c6}
.rcuerpo ol{padding-left:16px}
.rcuerpo ol li{font-size:12px;line-height:1.5;margin-bottom:7px}
.tip{margin-top:auto;font-size:11px;background:var(--arena);border-left:4px solid var(--ocre);padding:6px 10px}
.pasos{counter-reset:p;margin-top:6px}
.paso{display:grid;grid-template-columns:70px 1fr;gap:12px;padding:10px 0;border-bottom:1px solid #ddd6c6}
.paso b{font-weight:900;font-size:20px;color:var(--ocre)}
.paso div{font-size:10.5px;line-height:1.5}
.paso div strong{display:block;font-size:11.5px;font-weight:800;color:var(--olivo);text-transform:uppercase;letter-spacing:.3px}
table.menu{font-size:9.5px;margin-top:6px}
table.menu td{padding:9px 6px;vertical-align:top}
table.menu td:first-child{font-weight:800;color:var(--olivo);width:70px}
.mp{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:8px}
.mp div{border:1px solid #ddd6c6;padding:12px 14px}
.mp div b{display:block;font-size:11px;font-weight:800;text-transform:uppercase;color:var(--olivo);margin-bottom:4px}
.mp div p{font-size:10px;line-height:1.5}
.mp div span{font-weight:900;color:var(--ocre);font-size:14px;margin-right:6px}
.big{font-weight:900;font-size:56px;color:var(--olivo);letter-spacing:-2px;line-height:1;margin-top:6px}
.big span{color:var(--ocre)}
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
 <div class="fields"><div style="font-size:11px;font-weight:800;color:var(--olivo);letter-spacing:1px;justify-content:flex-end">RECETARIO AR</div></div>
</header>'''
FOOTER = '<footer><span><b>Abraham Rodríguez</b> · Coach</span><span>Sígueme en Instagram <b>@abrahamrdz.fit</b></span></footer>'

def portada():
    return '''<div class="page portada">
<div><img class="mono" src="ar-monograma-hueso.svg" alt="AR"></div>
<div>
 <div class="k">RECETARIO GRATIS</div>
 <div class="t">COMER<br>BIEN, SIN<br>DRAMA</div>
 <div class="s">16 RECETAS</div>
 <div class="d">Recetas fáciles, con sus porciones, de alguien que entrena y estudia nutrición. Más el plan del domingo para cocinar una vez y comer toda la semana, y el modo posada para diciembre.</div>
 <div class="chips"><span>16 RECETAS</span><span>PLAN DEL DOMINGO</span><span>MENÚ SEMANAL</span><span>MODO POSADA</span></div>
</div>
<div class="pie"><div><b>Abraham Rodríguez</b>Coach · @abrahamrdz.fit</div><div>Con cabeza, con gusto.</div></div>
</div>'''

def intro():
    idx = ''.join(f'<div><b>{i+1:02d}</b>{r["n"]}<i>{r["cat"]}</i></div>' for i, r in enumerate(R))
    return f'''<div class="page">{HEADER}
<div class="kick">Antes de cocinar</div>
<h1>CÓMO USAR ESTE RECETARIO</h1>
<p class="t" style="margin-top:12px">Cada receta es para <b>una porción</b> y trae sus calorías y su proteína, carbohidratos y grasa <b>aproximados</b>. No son para contar al gramo: son para que sepas qué estás comiendo y puedas ajustar.</p>
<h2>Cómo ajustar a lo que necesitas</h2>
<p class="t"><b>¿Te quedas con hambre?</b> Sube verdura y proteína antes que lo demás. <b>¿Entrenas fuerte ese día?</b> Agrega una tortilla, más arroz o una fruta. <b>¿Quieres algo más ligero?</b> Baja la grasa: menos aceite, aguacate o queso.</p>
<h2>Las 16 recetas</h2>
<div class="indice">{idx}</div>
<div class="aviso"><b>Aviso:</b> los valores son aproximados y cambian según marcas y porciones. Este recetario es general y no sustituye una consulta con un nutriólogo, sobre todo si tienes alguna condición de salud, alergia o indicación médica. Es para tu uso personal: no se permite revender ni compartir.</div>
{FOOTER}</div>'''

def tarjeta(i, r):
    k, p, c, g = macros(r['ing'])
    # ingredientes con línea vacía se juntan al anterior (mismo renglón de texto)
    items = [t for t, _, _ in r['ing'] if t]
    ing = ''.join(f'<li>{t}</li>' for t in items)
    pasos = ''.join(f'<li>{s}</li>' for s in r['pasos'])
    return f'''<div class="receta">
 <div class="rh"><div class="num">{i+1:02d}</div><div class="nom">{r["n"]}</div></div>
 <div class="rmeta"><span class="tag o">{r["cat"].upper()}</span><span class="tag">{r["t"].upper()}</span><span class="tag">1 PORCIÓN</span></div>
 <div class="mac"><div><b>{k}</b>kcal aprox.</div><div><b>{p} g</b>proteína</div><div><b>{c} g</b>carbohidratos</div><div><b>{g} g</b>grasa</div></div>
 <div class="rcuerpo"><div><h3>Ingredientes</h3><ul>{ing}</ul></div><div><h3>Preparación</h3><ol>{pasos}</ol></div></div>
 <div class="tip"><b>Tip:</b> {r["tip"]}</div>
</div>'''

def pagina_recetas(a, b):
    cat = R[a]['cat'] if R[a]['cat'] == R[b]['cat'] else f"{R[a]['cat']} · {R[b]['cat']}"
    return f'''<div class="page">{HEADER}
<div class="kick">Recetas {a+1:02d}–{b+1:02d} · {cat}</div>
{tarjeta(a, R[a])}{tarjeta(b, R[b])}
{FOOTER}</div>'''

def plan_domingo():
    pasos = [
      ('0:00', 'Arranca lo que tarda más', 'Pon a cocer 3 tazas de arroz y, si no tienes frijoles hechos, ponlos en la olla express. Precalienta el horno a 200 °C.'),
      ('0:10', 'Proteínas al horno y al sartén', 'Hornea 600 g de pechuga sazonada (25 min). En sartén, el picadillo doble (receta 07).'),
      ('0:35', 'Pica todo de una vez', 'Pico de gallo, lechuga, pepino, calabacita y champiñones. Guarda cada uno en su recipiente con una servilleta para que no se humedezca.'),
      ('0:55', 'Desayunos listos', 'Arma 3 frascos de avena de fresa (receta 02) y el pudín de chía (receta 16).'),
      ('1:10', 'Arma y guarda', 'Deshebra el pollo. Arma 3 bowls (receta 05) y 2 tuppers de picadillo. Todo al refri; lo del jueves y viernes, al congelador.'),
    ]
    p = ''.join(f'<div class="paso"><b>{t}</b><div><strong>{h}</strong>{d}</div></div>' for t, h, d in pasos)
    return f'''<div class="page">{HEADER}
<div class="kick">Cocinas una vez, comes toda la semana</div>
<h1>PLAN DEL DOMINGO</h1>
<div class="sub"><span class="tag o">90 MINUTOS</span><span class="tag">5 COMIDAS LISTAS</span><span class="tag">3 DESAYUNOS</span></div>
<div class="warm"><b>La idea:</b> no se trata de cocinar 20 tuppers iguales. Dejas listas las bases (proteína, arroz, frijoles y verdura picada) y entre semana solo armas.</div>
<div class="pasos">{p}</div>
<h2>Lista del súper para la semana</h2>
<div class="mp">
 <div><b>Proteína</b><p>600 g pechuga de pollo · 260 g carne molida 90/10 · 1 docena de huevos · 3 latas de atún en agua · yogur griego natural 1 kg · queso panela 250 g</p></div>
 <div><b>Base</b><p>Arroz · avena · tortillas de maíz · pan integral · frijoles · pasta corta</p></div>
 <div><b>Verdura y fruta</b><p>Jitomate · cebolla · lechuga · pepino · calabacita · champiñones · espinaca · fresas · plátanos · aguacates · limones</p></div>
 <div><b>Extras</b><p>Chía · miel · aceite de oliva · crema de cacahuate · salsa · especias (comino, ajo en polvo, paprika)</p></div>
</div>
{FOOTER}</div>'''

def menu():
    filas = [
      ('Lunes', '02 Avena de fresa', '05 Bowl de pollo', '13 Omelette'),
      ('Martes', '01 Huevos a la mexicana', '07 Picadillo', '10 Tostadas de atún'),
      ('Miércoles', '02 Avena de fresa', '05 Bowl de pollo', '11 Quesadillas de champiñón'),
      ('Jueves', '03 Molletes de pavo', '07 Picadillo (congelado)', '12 Tilapia al limón'),
      ('Viernes', '04 Hot cakes', '05 Bowl de pollo (congelado)', '13 Omelette'),
      ('Fin de semana', 'Libre', '06 Tacos de arrachera · 09 Salmón', 'Libre o 08 Pasta con atún'),
    ]
    rows = ''.join(f'<tr><td>{d}</td><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for d, a, b, c in filas)
    return f'''<div class="page">{HEADER}
<div class="kick">Ejemplo de una semana</div>
<h1>MENÚ SEMANAL</h1>
<p class="t" style="margin-top:12px">Así se ve una semana usando el plan del domingo. Es un ejemplo: cambia lo que no te guste por otra receta del mismo tiempo de comida.</p>
<table class="menu">
<thead><tr><th>Día</th><th>Desayuno</th><th>Comida</th><th>Cena</th></tr></thead>
<tbody>{rows}</tbody></table>
<h2>Snacks (uno o dos al día, según tu hambre)</h2>
<div class="mp">
 <div><span>14</span><b style="display:inline">Yogur con fresas</b><p>A media mañana o en la tarde.</p></div>
 <div><span>15</span><b style="display:inline">Licuado de chocolate</b><p>Después de entrenar, si no alcanzas a comer.</p></div>
 <div><span>16</span><b style="display:inline">Pudín de chía</b><p>Para el antojo dulce en la noche.</p></div>
 <div><span>+</span><b style="display:inline">Fruta</b><p>Siempre es buena opción.</p></div>
</div>
<div class="warm" style="margin-top:16px"><b>¿Comiste fuera un día?</b> No pasa nada. Lo que tenías planeado se recorre al día siguiente o se congela. Lo que cuenta es la semana, no un día.</div>
{FOOTER}</div>'''

def posada():
    tips = [
      ('01', 'No llegues en ayunas', 'Si «te guardas» para la cena, llegas con un hambre que no te deja disfrutar. Ese día haz tus comidas normales con proteína.'),
      ('02', 'Arma tu plato con orden', 'Primero sirve proteína y algo de verdura. Luego lo que más se te antoje. No es prohibirte nada, es empezar por lo que te llena.'),
      ('03', 'Escoge, no pruebes todo', 'Sirve lo que de verdad te gusta. Si el bacalao es lo que esperas todo el año, que sea eso, no tres platos a la mitad.'),
      ('04', 'Una bebida, un vaso de agua', 'Si tomas, alterna cada bebida con agua. Te sientes mejor esa noche y al día siguiente.'),
      ('05', 'El postre, sin culpa', 'Un postre que disfrutes no echa a perder nada. Cómetelo con calma.'),
      ('06', 'Al día siguiente, normal', 'No compenses con ayunos ni con horas de cardio. Regresa a tus comidas y a tu rutina como cualquier otro día.'),
    ]
    p = ''.join(f'<div class="paso"><b>{n}</b><div><strong>{h}</strong>{d}</div></div>' for n, h, d in tips)
    return f'''<div class="page">{HEADER}
<div class="kick">Modo posada</div>
<div class="big">ES DICIEMBRE.<br><span>SE VALE.</span></div>
<p class="t" style="margin-top:14px">Las fiestas no son el problema. El problema es pensar que ya echaste a perder todo y soltarlo hasta enero. Seis reglas para disfrutar sin tirar lo que llevas del año:</p>
<div class="pasos">{p}</div>
{FOOTER}</div>'''

def cierre():
    return f'''<div class="page">{HEADER}
<div class="kick">Ya tienes las recetas</div>
<h1 style="font-size:32px">¿QUIERES UN PLAN HECHO PARA TI?</h1>
<p class="t" style="margin-top:14px">Este recetario es general. Si quieres que tu comida y tu entrenamiento estén armados para tu objetivo, tus horarios y lo que te gusta comer, trabajemos juntos.</p>
<div class="oferta">
 <div class="k">EL ENTRENADOR QUE SÍ SABE DE NUTRICIÓN</div>
 <div class="n">ASESORÍA 1 A 1</div>
 <div class="p">Plan de entrenamiento y alimentación en la app Feast en 48 horas, seguimiento cada semana y mensajes directos conmigo. <b>$1,500 al mes</b> o $3,900 el trimestre (ahorras $600). Cupos limitados: comenta <b>ASESORIA</b> o escríbeme por DM.</div>
</div>
<div class="oferta claro">
 <div class="k">SI YA TIENES LA COMIDA Y TE FALTA EL ENTRENAMIENTO</div>
 <div class="n">GLÚTEO 12 SEMANAS</div>
 <div class="p">Tres fases de 4 semanas, versión principiante, intermedio y avanzado. <b>Precio fundador $449</b> (después $699). Comenta <b>GLUTEO</b>.</div>
</div>
<div class="oferta claro">
 <div class="k">PARA PROBAR CÓMO ENTRENO</div>
 <div class="n">RUTINA EXPRESS 7 DÍAS</div>
 <div class="p">Una semana completa, gratis. Comenta <b>RUTINA</b> y te la mando.</div>
</div>
<div class="aviso">Con cabeza, con gusto. · Estructura primero.</div>
{FOOTER}</div>'''

pages = [portada(), intro()] + [pagina_recetas(i, i + 1) for i in range(0, 16, 2)] + [plan_domingo(), menu(), posada(), cierre()]
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Recetario AR · Abraham Rodríguez</title>
<style>{css}</style></head><body>
{chr(10).join(pages)}
</body></html>'''
open('recetario.html', 'w', encoding='utf-8').write(html)
for i, r in enumerate(R):
    print(f'{i+1:02d}', r['n'], macros(r['ing']))
