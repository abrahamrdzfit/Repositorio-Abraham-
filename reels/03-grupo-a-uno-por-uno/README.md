# Reel 3: "Grupo A, uno por uno" (Parte 2 del semáforo)

- **Archivo final:** `reel-grupo-a-uno-por-uno.mp4` · 1080×1920 · 30 fps · 64.8 s · H.264 + AAC
- **Portada:** `portada.png` (cuadro del gancho)
- **Tipo:** confianza con CTA de venta · identificación · cierre con ENTRENAR por DM
- **Formato:** igual que el reel 2 (100 BPM, compás de 2.4 s, Montserrat, paleta AR, cuadro A como en el carrusel, logo solo al final, música y efectos generados en código)

## Storyboard por compás

| Compás | Tiempo | Escena | En pantalla |
|---|---|---|---|
| 1 | 0.0–2.4 s | **Gancho** (carbón) | SEGURO TE HA PASADO ESTO: Compras el suplemento… · PARTE 2 · SEMÁFORO DE SUPLEMENTOS |
| 2 | 2.4–4.8 | Gancho | …y no tienes idea de CUÁNTO TOMAR. (cuchara medidora con "? g") |
| 3 | 4.8–7.2 | Intro | PARTE 2 · Los 6 del GRUPO A + las 6 fichas |
| 4 | 7.2–9.6 | Intro | 01 QUÉ HACEN · 02 CUÁNTO SE USA · 03 A QUIÉN LE SIRVEN · de verdad. |
| 5 | 9.6–12.0 | Intro | La mayoría de las dosis VAN POR KILO (barras de 60 kg y 90 kg) |
| 6 | 12.0–14.4 | Intro | Y si no es tu tipo de esfuerzo, NO TE SUMA. (+0) |
| 7 | 14.4–16.8 | 01 Creatina | Te recuperas MÁS RÁPIDO entre series (batería que se llena) |
| 8 | 16.8–19.2 | 01 Creatina | La que tiene evidencia: MONOHIDRATO |
| 9 | 19.2–21.6 | 01 Creatina | Cargas 20 g al día × 5 días, o 3 g diarios desde el inicio. Después: 3–5 g al día. |
| 10 | 21.6–24.0 | 02 Cafeína | El esfuerzo se siente MÁS LIGERO (medidor que baja) |
| 11 | 24.0–26.4 | 02 Cafeína | 3–6 mg por kilo · 1 h ANTES · En 70 kg: 210 a 420 mg |
| 12 | 26.4–28.8 | 02 Cafeína | MÁS NO ES MEJOR. Te puede quitar el sueño. |
| 13 | 28.8–31.2 | **Bucle 1** (carbón) | Hay uno que te da HORMIGUEO en la piel… y otro que te puede pintar la orina de ROSA. |
| 14 | 31.2–33.6 | 03 Beta-alanina | Retrasa el ARDOR en esfuerzos intensos de 1 a 4 min (línea de 0 a 8 min) |
| 15 | 33.6–36.0 | 03 Beta-alanina | No es instantánea: SE CARGA POR SEMANAS · El hormigueo es normal. |
| 16 | 36.0–38.4 | 04 Bicarbonato | Amortigua el ácido en la sangre · 0.3 g por kilo · EN TOMAS · En 70 kg: ~21 g |
| 17 | 38.4–40.8 | 04 Bicarbonato | Puede caerte PESADO AL ESTÓMAGO · ✓ Pruébalo en un entrenamiento · ✗ Nunca el día de la competencia |
| 18 | 40.8–43.2 | **Bucle 2** (carbón) | Y el último… CASI NADIE LO CONOCE. Pero si corres EN CALOR, te interesa. |
| 19 | 43.2–45.6 | 05 Nitratos | JUGO DE BETABEL · Mismo trabajo, MENOS OXÍGENO (medidor) |
| 20 | 45.6–48.0 | 05 Nitratos | ¿Orina rosa? No te asustes. · Rinden más en gente MENOS ENTRENADA. |
| 21 | 48.0–50.4 | 06 Glicerol | Te ayuda a guardar AGUA antes de sudar (gota que se llena) |
| 22 | 50.4–52.8 | 06 Glicerol | Es para ejercicio LARGO EN CALOR · ✓ Carreras largas en calor · ✗ Tu rutina diaria del gym |
| 23 | 52.8–55.2 | Cierre (piedra) | Si apenas vas empezando: NINGUNO TODAVÍA. Primero la base: COMIDA · SUEÑO · ENTRENAMIENTO |
| 24 | 55.2–57.6 | Cierre | Un suplemento SUMA. Pero lo que te hace avanzar es la ESTRUCTURA. |
| 25–27 | 57.6–64.8 | CTA | Logo AR, @abrahamrdz.fit, ESCRÍBEME POR DM [ENTRENAR] con botón de enviar, y armamos tu plan, presencial o en línea. Estructura primero. |

## Datos que usé (ya corregidos)

- **Creatina:** carga de 20 g/día por 5 días, o 3 g/día desde el inicio. Mantenimiento de 3 a 5 g/día, no de 2 a 3.
- **Beta-alanina:** de 1 a 4 min, igual que en la Parte 1. En el slide 5 dice "1 a 8".
- **Cafeína:** "El esfuerzo se siente más ligero", no la frase de "cargues mas".
- **Intro:** "La mayoría de las dosis van por kilo", porque la creatina y la beta-alanina no van por kilo.
- **Nitratos:** en el reel no aparecen dosis ni minutos. Solo "mismo trabajo, menos oxígeno", la orina rosa y "rinden más en gente menos entrenada", como en tu guion.

## Caption sugerido

> Compras el suplemento… y no tienes idea de cuánto tomar.
> Parte 2 del semáforo: los 6 del grupo A, qué hacen, cuánto se usa y a quién le sirven de verdad.
> Si vas empezando, ninguno todavía. Primero la base.
> Escríbeme ENTRENAR por DM y armamos tu plan, presencial o en línea.
> Fuentes: AIS · Burke, Sports Med 2017 · van Rosendal et al., Sports Med 2010.

## Cómo volver a generarlo

Código en `fuente/`. Se necesitan Node, Playwright y ffmpeg:

```bash
node build.js && node render.js audio && node render.js cover
OUT=../reel-grupo-a-uno-por-uno.mp4 node render.js full 4
```

Cuando llegue la voz se llenan `VOZ` y `DUR_VOZ` en `fuente/src.html` y se pone `USE_VOZ=true`, igual que en el reel 2.
