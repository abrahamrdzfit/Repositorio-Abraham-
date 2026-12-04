# Carrusel 01 · Quién soy

**Tipo:** confianza (para fijar en el perfil) · **Formato:** 6 slides 1080 × 1350 · **Marca:** AR

| Slide | Foto | Texto |
|---|---|---|
| 01 | Retrato B/N | Hola, soy Abraham · El entrenador que sí sabe de **nutrición.** |
| 02 | Cuclillas de frente | Entreno presencial y **en línea.** · Smart Fit Plaza Real · FaSPyN UANL |
| 03 | — (carbón) | No te voy a prometer ~~cambios en 30 días.~~ · Te voy a dar **estructura.** |
| 04 | — | Cómo trabajo: 01 rutina que sí puedas seguir · 02 comida que sí disfrutes · 03 ajustes según cómo vas avanzando |
| 05 | Mano en la barbilla | ¿Y tú qué estás **buscando?** |
| 06 | De lado con la seña | Escríbeme **"HOLA"** por DM |

## Caption sugerido

Si apenas me conoces, hola. Soy Abraham.

Entreno gente en Smart Fit Plaza Real y en línea, y estudio Nutrición en la UANL. Por eso no te voy a dar solo una rutina: te voy a ayudar a que el entrenamiento y la comida tengan sentido juntos.

Sin promesas de 30 días. Con estructura, con cabeza y con gusto.

¿Qué estás buscando ahorita? Escríbeme "HOLA" por DM y platicamos.

## Archivos

- `slide-0N.png`: 2160 × 2700 (doble resolución), listos para Instagram.
- `carrusel-quien-soy.pptx`: texto editable. Necesita **Montserrat** instalada (Google Fonts) para verse igual.

## Regenerar

```bash
cd fuente
python3 recortar.py <foto> img/<nombre>.png     # fotos a color: silueta nítida en PNG transparente
python3 tono_bn.py <foto> img/retrato-bn.png    # retrato B/N: blanco de estudio → arena (sin recorte)
node render.js                                  # PNGs 2x + layout.json
python3 hacer_pptx.py                           # PPTX con las mismas posiciones
```

Las fotos no se difuminan: las de color se recortan por el fondo del estudio y conservan su sombra natural; el retrato B/N se tiñe para que su fondo sea exactamente el arena de la marca.
