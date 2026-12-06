# Campaña Meta: 3 reels a cámara editados (WhatsApp)

Los tres llevan tu voz original, limpia y normalizada a −15 LUFS. Encima van subtítulos palabra por palabra, gráficos de la marca AR, zooms en los momentos clave, música suave a 100 BPM, efectos de sonido y el cierre con el logo.

| # | Archivo | Duración | Tipo |
|---|---|---|---|
| 1 | `reel-1-moverte-no-es-progreso.mp4` | 35.2 s | Identificación → WhatsApp |
| 2 | `reel-2-el-lunes-empiezo.mp4` | 24.4 s | Identificación → WhatsApp |
| 3 | `reel-3-bascula-vs-composicion.mp4` | 18.6 s | Oferta directa → WhatsApp |

Formato: 1080×1920, 30 fps, H.264 + AAC. Portadas: `portada-1.png`, `portada-2.png` y `portada-3.png` (cuadro del gancho).

## Elementos por reel

**1 · Moverte ≠ progreso**
- Gancho con kicker "SEGURO TE HA PASADO ESTO:" y contador DÍA 1 → 90 que termina en "= IGUAL" (terracota).
- Pantalla carbón con cuadrícula y revelado a 60°: MOVERTE ≠ PROGRESO.
- Lista que se arma al ritmo de tu voz: 01 Sueño, 02 Alimentación, 03 Hidratación, 04 Tu contexto (trabajo · estudio), 05 Tus tiempos disponibles.
- "ESTRUCTURA" resaltada en ocre. Al final, la etiqueta MÁNDAME MENSAJE POR WHATSAPP, "Y LO REVISAMOS" y el cierre con el logo.

**2 · El lunes empiezo**
- Cita "El lunes empiezo." con "empiezo" en ocre.
- Barras ENE / FEB / MAR de "gente entrenando" que bajan, con "SIN UN PLAN" en terracota.
- Pantalla carbón: NO TE FALTA ~~MOTIVACIÓN~~ (tachado terracota). TE FALTA ESTRUCTURA (ocre).
- Al final, la etiqueta de WhatsApp, "Y TE DIGO CÓMO ARRANCAMOS" y el cierre con el logo.

**3 · Báscula vs. composición corporal**
- Gancho: "¿Quieres que te ayude a… VER TU PROGRESO?" y abajo "de manera eficiente".
- Báscula con número que sube a 72.4 y la frase "SOLO UN NÚMERO".
- Comparación: barra de peso total (×) contra barra de composición corporal (músculo / grasa / agua y otros, ✓).
- Al final, la etiqueta de WhatsApp, "Y TE AYUDO A VER TU PROGRESO" y el cierre con el logo.

## Calidad e imagen (versión 2)

- Los videos originales venían muy comprimidos (unos 1.9 Mbps, como cuando se mandan por WhatsApp), con bloques y grano. Se limpiaron con desbloqueo y reducción de ruido, se subió la luz, se dio un tono un poco más cálido y se enfocó un poco (`fuente/grade.sh`).
- La salida final va a unos 13–16 Mbps, sin compresión intermedia en los cuadros.
- Los acercamientos son un poco más suaves para no ampliar tanto la imagen.

## Silencios recortados

Se quitaron 1.6 s de pausas: 7.90–8.15, 19.50–19.85, 22.73–23.13 y 24.80–25.42 s del video original (`cuts` en `spec_v1.js`). En cada corte entra un pequeño acercamiento para que no se note el salto.

- Reel 2: 1.3 s (`cuts` en `spec_v2b.js`), incluido el silencio del arranque, para que el gancho empiece directo.
- Reel 3: 1.4 s (`cuts` en `spec_v3.js`). El más largo era la pausa de 0.84 s antes de "esto te va a ayudar". Los acercamientos en los cortes se ponen solos (`autoJump`).
- Para recortar silencios, `audio.py` recibe los mismos cortes como último argumento.

## Toma nueva en el reel 2

El tramo "Llega enero… ni se acuerdan" se reemplazó con la toma nueva (`IMG_3820.mov`, en calidad original). Antes de "Llega" quedaron 0.12 s de silencio para que no suene cortado. La toma nueva lleva una limpieza más ligera, con la misma luz y color que el resto. La versión final se arma con `spec_v2b.js` y `v2b.wav.words.txt`. Cuadros: del 1 al 152 del original, la toma nueva y desde el 434 del original. Audio: `audio.py v2b 25.72 '[14.67,22.92]' '[0,1.9,5.17,5.3,7.71,9.17,11.55,16.67,17.61,18.99,19.69]' 22.92`.

## Notas para el anuncio

- Los subtítulos y los textos quedan dentro de la zona segura (de 250 a 1500 px), así que el botón de "Enviar mensaje" de Meta no los tapa.
- El cierre con el logo dura unos 2.8 s. Si Meta te pide un video más corto, lo puedes recortar justo antes del logo.
- Correcciones a la transcripción: "actores" → "factores", "mandad" → "manda".

## Cómo volver a generarlos

Código en `fuente/`. Se necesitan Node, Playwright, ffmpeg, Python con numpy y scipy, y los videos originales copiados como `v1.mp4`, `v2.mp4` y `v3.mp4`:

```bash
bash grade.sh v1 v2 v3   # limpia, corrige la luz y extrae los cuadros
node render.js v1 peek      # hoja de contactos para revisar
node render.js v1 full      # video sin audio → video_v1.mp4
python3 audio.py v1 36.8 '[8.2,34.0]' '[1.76,7.06,16.38,16.54,17.16,18.34,19.88,22.76,30.78,31.68]' 34.0 '[[7.90,8.15],[19.50,19.85],[22.73,23.13],[24.80,25.42]]'
ffmpeg -i video_v1.mp4 -i audio_v1.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest reel.mp4
```

Los tiempos de cada palabra están en `v*.wav.words.txt`, y cada reel se define en `spec_v*.js` (textos, tiempos, zooms y elementos).
