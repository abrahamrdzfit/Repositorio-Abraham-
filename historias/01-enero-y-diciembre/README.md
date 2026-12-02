# Historia: agenda abierta ENERO 2027 + horarios DICIEMBRE 2026

- **Archivo:** `historia-enero-y-diciembre.mp4` · 1080×1920 · 30 fps · 15.0 s · H.264 + AAC
- **Portada:** `portada.png`
- **Formato:** mismo estilo de los reels (100 BPM, Montserrat, paleta AR, música y efectos en código)

| Tiempo | Escena | En pantalla |
|---|---|---|
| 0.0–2.4 s | Enero | ENTRENAMIENTO PRESENCIAL · LISTA DE ESPERA ABIERTA (en la versión con voz: AGENDA ABIERTA · Para usuarios comprometidos que quieran entrenar mejor en enero) · ENERO 2027 · Aparta tu lugar desde hoy y arranca el año entrenando con plan. |
| 2.4–4.8 | Nuevos horarios (carbón) | Más espacios en la MAÑANA y NOCHE · Escríbeme y armamos el que te acomode · Arrancas el lunes 4 de enero |
| 4.8–7.2 | Incluye (versión de 15 s) | Valoración inicial · Programa personalizado · Corrección de técnica · Ajuste cada 4 semanas. En la versión con voz: TU PLANEACIÓN se vería así: ejercicios que sí te gustan · monitoreo continuo · progresión con propósito · ¿No sabes entrenar? Aprendes sin miedo y sin sentirte desorientado. |
| 7.2–12.0 | Diciembre | ¿Quieres empezar ya? DICIEMBRE · horarios disponibles por día y hora · Sin sesiones: 14, 24, 25, 29, 30 y 31 |
| 12.0–15.0 | CTA | Escríbeme por DM: "ENERO" (apartas enero) · "PRESENCIAL" (empiezas este mes) · CUPOS LIMITADOS · @abrahamrdz.fit |

## Horarios de diciembre (cómo se resumieron)

El calendario se repite igual cada semana, así que en la historia va como tabla de días × horas:

- **6 AM:** ocupado todos los días.
- **Miércoles 6 PM:** ocupado.
- **Viernes 7 y 8 AM:** ocupados.
- **Todo lo demás (7 y 8 AM de lunes a jueves, 6 a 8 PM):** disponible.
- **Sin sesiones:** 14, 24, 25, 29, 30 y 31 de diciembre.

Si se ocupa otro horario, se cambia en `BUSY` dentro de `fuente/src.html`.

## Cómo volver a generarlo

```bash
cd fuente && cp src-15s.html src.html && SINVOZ=1 node build.js && node render.js audio && node render.js cover   # versión sin voz
OUT=../historia-enero-y-diciembre.mp4 node render.js full 4
```

## Versión con tu voz (`historia-enero-y-diciembre-voz.mp4`)

- **Duración:** 33.2 s (Instagram acepta historias de hasta 60 s en un solo cuadro).
- **Voz armada con dos grabaciones:** las partes de "agenda abierta" (0–8.3 s) y "tu planeación" (14.6–24.3 s) son de la segunda grabación. Horarios, diciembre y cierre son de la primera. Entre partes hay pausas de 0.3 s y las cuatro quedan al mismo volumen (±0.5 LUFS).
- **Voz natural:** sin reducción de ruido, porque tu grabación ya viene limpia. Solo lleva un filtro de graves suave, un pequeño recorte en 250 Hz, compresión ligera (2:1) y nivel a −16 LUFS.
- **Música y efectos:** más bajos (−14 dB). La música baja de forma gradual cuando hablas, sin "bombeo". Los efectos son pocos y suaves.
- **Animaciones:** cada texto entra cuando lo dices: "enero", "mañana", "noche", cada punto de "Tu planeación", "ENERO" y "PRESENCIAL". Cada escena tiene un acercamiento lento de cámara para que no se quede quieta.
- **Tiempos:** están en segundos de la voz (objeto `V` en `fuente/src.html`). Escenas: enero 0.0 · horarios 8.6 · tu planeación 14.45 · diciembre 24.55 · CTA 27.75.
- **Para regenerarla:** `node build.js && node render.js audio && OUT=out/video-musica.mp4 node render.js full 4`, luego se mezcla con `voz-limpia.m4a` (música −14 dB con sidechain suave a la voz).
- **Versión de 15 s sin voz:** su código quedó en `fuente/src-15s.html`. Para regenerarla, cópialo como `src.html`.
