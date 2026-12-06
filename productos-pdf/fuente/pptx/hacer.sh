#!/bin/bash
# Arma Productos-AR-editable.pptx (texto y formas editables) con todos los productos, en el mismo orden que los PDFs.
# Uso: cd productos-pdf/fuente && bash pptx/hacer.sh
set -e
TMP=$(mktemp -d)
F="rutina-express.html recetario.html"
for p in gluteo torso-brazos full-body; do for n in principiante intermedio avanzado; do F="$F $p-$n.html"; done; done
F="$F gym-desde-cero-principiante.html"
for n in principiante intermedio avanzado; do F="$F casa-mancuernas-$n.html"; done
F="$F rutina-casa-principiante.html tecnica.html"
NODE_PATH=$(npm root -g) node pptx/extraer.js $TMP/datos.json $F
python3 pptx/construir.py $TMP/datos.json ../../Productos-AR-editable.pptx
rm -rf $TMP
