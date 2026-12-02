# Historia: lista de espera ENERO 2027 + horarios DICIEMBRE 2026

- **Archivo:** `historia-enero-y-diciembre.mp4` · 1080×1920 · 30 fps · 15.0 s · H.264 + AAC
- **Portada:** `portada.png`
- **Formato:** mismo estilo de los reels (100 BPM, Montserrat, paleta AR, música y efectos en código)

| Tiempo | Escena | En pantalla |
|---|---|---|
| 0.0–2.4 s | Enero | ENTRENAMIENTO PRESENCIAL · LISTA DE ESPERA ABIERTA · ENERO 2027 · Aparta tu lugar desde hoy y arranca el año entrenando con plan. |
| 2.4–4.8 | Nuevos horarios (carbón) | Más espacios en la MAÑANA y NOCHE · Escríbeme y armamos el que te acomode · Arrancas el lunes 4 de enero |
| 4.8–7.2 | Incluye | Valoración inicial · Programa personalizado · Corrección de técnica · Ajuste cada 4 semanas · Sesiones de 1 hora, Smart Fit Plaza Real, Monterrey |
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
cd fuente && node build.js && node render.js audio && node render.js cover
OUT=../historia-enero-y-diciembre.mp4 node render.js full 4
```
