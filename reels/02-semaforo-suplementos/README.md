# Reel 2: "Semáforo de suplementos" (versión animada)

- **Archivo final:** `reel-semaforo-suplementos.mp4` · 1080×1920 · 30 fps · 62.4 s · H.264 + AAC
- **Portada:** `portada.png` (cuadro del gancho)
- **Tipo:** alcance · mito vs. dato · cierre con palabra clave SEMÁFORO
- **Formato:** plantilla "Formato Reel AR" (100 BPM, compás de 2.4 s, Montserrat, paleta AR, cuadros A/B/C/D como en el carrusel, logo solo al final, música y efectos generados en código)

## Storyboard por compás

| Compás | Tiempo | Escena | En pantalla |
|---|---|---|---|
| 1 | 0.0–2.4 s | **Gancho** (fondo carbón) | SEGURAMENTE HAS ESCUCHADO ESTO: "Tómate esto, a mí sí me funcionó." + cuadros A B C D |
| 2 | 2.4–4.8 | Gancho | Pero antes de gastar en el próximo BOTE… (bote con "?", etiqueta $$$) · deberías saber esto. |
| 3 | 4.8–7.2 | Intro | El Instituto Australiano del Deporte clasifica los suplementos en 4 GRUPOS |
| 4 | 7.2–9.6 | Intro | Piénsalo como un SEMÁFORO: A, B, C, D con su nombre |
| 5 | 9.6–12.0 | Intro | No es mi opinión. Es lo que usan con ATLETAS DE ALTO RENDIMIENTO. |
| 6 | 12.0–14.4 | Grupo A | EVIDENCIA FUERTE, pero en situaciones específicas. |
| 7–8 | 14.4–19.2 | Grupo A | Los 6 de rendimiento (tabla con creatina, cafeína, beta-alanina, bicarbonato, nitratos, glicerol) |
| 9 | 19.2–21.6 | Grupo A | También entran: proteína, bebidas deportivas, geles, electrolitos |
| 10 | 21.6–24.0 | Grupo A | Los médicos (hierro, vitamina D, calcio, zinc, folato): solo si tienes una DEFICIENCIA. Primero, laboratorios. |
| 11 | 24.0–26.4 | Grupo A | EVIDENCIA FUERTE ≠ TODOS LO TIENEN QUE TOMAR. |
| 12 | 26.4–28.8 | **Bucle 1** (carbón) | Hasta aquí, todo bien… pero en el GRUPO C hay uno que probablemente tienes en tu ALACENA. |
| 13 | 28.8–31.2 | Grupo B | PROMETEN, pero los estudios todavía no coinciden (estudios ✓ ✗ ✓ ? ✗) |
| 14 | 31.2–33.6 | Grupo B | Tabla: omega 3, colágeno, multivitamínico, probióticos, vitamina C, cúrcuma |
| 15 | 33.6–36.0 | Grupo B | Con atletas, solo se usan EN INVESTIGACIÓN o con MONITOREO INDIVIDUAL (gráfica que se dibuja) |
| 16 | 36.0–38.4 | **Bucle 2** (carbón) | Y quédate al final: el GRUPO D no es solo tirar tu dinero. Te puede salir CARO. |
| 17 | 38.4–40.8 | Grupo C | Tabla: BCAA (¿EL DE TU ALACENA?), HMB, tirosina, vitamina E · No han mostrado beneficio en atletas. |
| 18 | 40.8–43.2 | Grupo C | Varios estaban en el B… ficha que baja del B al C · y con los estudios más nuevos, bajaron. |
| 19 | 43.2–45.6 | Grupo D | Estos, mejor no: estimulantes, prohormonas, SARMs, "boosters" de testo |
| 20 | 45.6–48.0 | Grupo D | *Tribulus y maca no están prohibidos por sí solos, pero suelen venir en MEZCLAS CONTAMINADAS. |
| 21–22 | 48.0–52.8 | Cierre | Antes de comprar, 3 FILTROS: 01 primero la base · 02 que esté en el grupo A · 03 un solo ingrediente |
| 23 | 52.8–55.2 | Pregunta (carbón) | ¿Quieres que te explique LOS 6 DEL GRUPO A, uno por uno? |
| 24–26 | 55.2–62.4 | CTA | Logo AR, @abrahamrdz.fit, COMENTA [SEMÁFORO] con botón de enviar, y armo la siguiente parte. Estructura primero. |

## Ajustes respecto al carrusel y al guion

- **Estimulantes:** en pantalla dice "Efedrina, DMAA y similares". No aparece la sinefrina, porque la WADA solo la vigila y no la prohíbe.
- **Grupo C:** dice "No han mostrado beneficio en atletas", no "no sirven".
- **Bucle de la alacena:** se resuelve en el compás 17, cuando sale la etiqueta "¿EL DE TU ALACENA?" junto a BCAA. Si te referías a otro (por ejemplo, la vitamina E), dime y la cambio.
- **"Primero la base / grupo A / un solo ingrediente":** los textos chicos son "Comida, sueño y entrenamiento.", "Si no, rinde más en comida." y "Sabes qué y cuánto tomas."
- **Sin voz:** esta versión se entiende solo con el texto y la música. Cuando mandes tu audio, se reacomodan los tiempos (`NEW` en `fuente/src.html`) igual que en el reel 1.

## Caption sugerido

> "Tómate esto, a mí sí me funcionó." Antes de gastar en el próximo bote, checa en qué color del semáforo cae.
> El Instituto Australiano del Deporte clasifica los suplementos en 4 grupos: A (evidencia fuerte), B (emergente), C (sin evidencia) y D (prohibidos o riesgosos).
> ¿Quieres que te explique los 6 del grupo A, uno por uno? Comenta SEMÁFORO y armo la siguiente parte.
> Fuente: AIS Sports Supplement Framework.

## Cómo volver a generarlo

Código en `fuente/`. Se necesitan Node, Playwright y ffmpeg:

```bash
node build.js && node render.js audio && node render.js cover
SINVOZ=1 node build.js && node render.js audio && OUT=../reel-semaforo-suplementos.mp4 node render.js full 4   # versión sin voz
```

## Versión con tu voz (`reel-semaforo-suplementos-voz.mp4`)

- **Duración:** 120.0 s · 1080×1920 · 30 fps · voz a −15 LUFS
- **Voz:** sacada de tu grabación con teleprompter (`voz-limpia.m4a`). Lleva filtro de graves, reducción de ruido, compresión suave y normalización. No se aceleró. Se cortó justo después de "Estructura primero".
- **Sincronía:** cada escena entra en el medio tiempo más cercano a cuando dices esa frase. Los cambios de página del teleprompter coinciden con tus pausas y sirvieron de ancla. Dentro de cada página, el tiempo se repartió según el largo del texto y se ajustó a las pausas. La música va pareja a 100 BPM y baja sola cuando hablas.
- **Tiempos por escena** (`VOZ` en `fuente/src.html`): gancho 0.0 · bote 4.2 · AIS 7.5 · semáforo 12.3 · no es mi opinión 15.9 · grupo A 20.4 · los 6 25.8 · bicarbonato 29.1 · también entran 33.6 · médicos 38.4 · ≠ 46.8 · bucle 1 50.4 · grupo B 55.8 · lista B 59.1 · con atletas 64.8 · bucle 2 69.3 · grupo C 73.8 · bajaron 80.1 · grupo D 86.7 · tribulus 94.2 · filtros 99.9 · filtro 02 106.5 · pregunta 110.4 · logo 113.1 · enviar 114.6 · cierre 117.0

Para regenerarla: `node build.js && node render.js audio && OUT=out/video-musica.mp4 node render.js full 4`, luego se mezcla con `voz-limpia.m4a` (música −9 dB con sidechain a la voz).
