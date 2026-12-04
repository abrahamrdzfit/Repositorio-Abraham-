# Marca AR · kit de marca

| Archivo | Qué es |
|---|---|
| `manual-marca-AR.pdf` | Manual visual (16 páginas, carta horizontal) |
| `BRIEF-MARCA-AR.md` | El manual completo en texto, listo para pegar en un proyecto o mandar a un diseñador |
| `logo/` | Monograma SVG/PNG (olivo, hueso, carbón), firmas horizontal y vertical, fotos de perfil 1080 px |
| `colores/` | `paleta.css` y `paleta.json` |
| `tipografia/` | Montserrat variable + notas |
| `fuente/` | HTML del manual, ejemplos e `render.js` |

## Regenerar el PDF y las firmas

```bash
cd marca/fuente && node render.js
```

Necesita Node y Playwright.
