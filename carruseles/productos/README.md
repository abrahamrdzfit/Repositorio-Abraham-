# Carruseles de productos · Marca AR

**Todo junto:** `carruseles-productos-AR.pptx` (78 láminas, 13 carruseles en orden; el caption va en las notas de la primera lámina de cada uno). Es **editable**: cada texto es un cuadro de texto (con sus negritas, colores y tamaños) y las barras, etiquetas y cajas son formas; la cuadrícula va como fondo de la lámina. Para verlo igual, instala la fuente Montserrat. Se regenera con `cd fuente && T=$(mktemp -d) && NODE_PATH=$(npm root -g) node extraer_editable.js $T && python3 hacer_pptx.py $T`.

13 carruseles de 6 slides (1080 × 1350), con la estructura de carrusel del manual AR: gancho → identificación → producto → bucle en carbón → precio → CTA con firma.

| Carpeta | Producto | Palabra clave | Precio |
|---|---|---|---|
| `01-rutina-express/` | Rutina Express 7 días | RUTINA | Gratis |
| `02-recetario/` | Recetario 16 recetas | RECETAS | Gratis |
| `03-gluteo-12/` | Glúteo 12 semanas | GLUTEO | $449 fundador (72 h) → $699 |
| `04-asesoria/` | Asesoría 1 a 1 | ASESORIA | $1,500/mes · $3,900 trimestre |
| `05-guia-tecnica/` | Guía de técnica | TECNICA | $129 → $199 |
| `06-rutina-casa/` | Rutina en casa 4 semanas | CASA | $159 → $249 |
| `07-torso-brazos/` | Torso y Brazos 10 semanas | TORSO | $449 → $699 |
| `08-full-body/` | Full Body 3 días | FULLBODY | $359 → $549 |
| `09-gym-desde-cero/` | Gym desde cero | CERO | $329 → $499 |
| `10-casa-mancuernas/` | Casa con mancuernas | MANCUERNAS | $329 → $499 |
| `11-pack-gluteo-pro/` | Pack Glúteo Pro | GLUTEOPRO | $849 → $1,199 |
| `12-pack-hipertrofia-pro/` | Pack Hipertrofia Pro | TORSOPRO | $849 → $1,199 |
| `13-team-ar/` | Membresía Team AR | TEAM | $249/mes → $349/mes |

## Cómo subirlo
Instagram → **+** → Publicación → toca el ícono de **selección múltiple** → elige slide-01 a slide-06 **en orden** → formato **4:5** → pega el caption → publica. Antes, configura la palabra clave en ManyChat.

## Captions (venta)
Los de todos los carruseles están en las notas del PPTX y en `fuente/hacer_pptx.py`. Los del mes 1:
- **Rutina Express:** ¿Quieres ver cómo programo antes de pagar algo? Te regalo una semana completa: 3 rutinas, tabla de registro y cómo usar el RIR. Comenta RUTINA y te la mando por DM.
- **Recetario:** Comer bien no es vivir a pechuga y arroz. 16 recetas, el plan del domingo y el modo posada. Es diciembre. Se vale. Comenta RECETAS y te lo mando.
- **Glúteo 12 semanas:** Ya vas al gym, te falta el plan. 12 semanas en 3 fases, versión principiante, intermedio y avanzado. Precio fundador $449 por 72 horas, luego $699. Comenta GLUTEO y te aparto lugar.
- **Asesoría 1 a 1:** ¿Quieres que te ayude a entrenar y comer con un plan hecho para ti? Plan en la app en 48 horas y seguimiento cada semana. $1,500 al mes o $3,900 el trimestre. Cupos limitados. Comenta ASESORIA. Estructura primero.

## Regenerar
`cd carruseles/productos/fuente && node render.js` (textos en `contenido.js`).
