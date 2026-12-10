#!/usr/bin/env bash
# Prepara _site/ con lo que publica Pages: las páginas generadas, sus recursos
# y la capa de identidad descargada en _identidad/. Lo ejecuta el workflow
# reutilizable de core después de construir y verificar.

set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
cd "$RAIZ"

if [ ! -d _identidad ]; then
  echo "preparar-sitio: falta _identidad/; ejecuta el build o scripts/identidad.sh" >&2
  exit 1
fi

rm -rf _site
mkdir -p _site
cp -R index.html portfolio.html comicteca.html api.html eventos.html ia.html \
  styles.css app.js robots.txt sitemap.xml favicon.svg favicon.png \
  assets .nojekyll _site/
mkdir -p _site/_identidad
cp _identidad/identidad.css _identidad/menu.js _site/_identidad/
