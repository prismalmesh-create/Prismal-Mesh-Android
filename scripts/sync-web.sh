#!/usr/bin/env bash
set -euo pipefail

# Empaqueta el export estático (out/) de Prismal-Mesh-Web dentro de dist-web/ y ejecuta cap sync android.
# Uso local:
#   WEB_DIR=../Prismal-Mesh-Web npm run sync:web
ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WEB_DIR="${WEB_DIR:-$ROOT_DIR/../Prismal-Mesh-Web}"

if [ ! -d "$WEB_DIR" ]; then
  echo "Error: No se encontró Prismal-Mesh-Web en $WEB_DIR" >&2
  echo "Pasa la ruta con WEB_DIR=/ruta/a/Prismal-Mesh-Web npm run sync:web" >&2
  exit 1
fi

echo "==> Compilando Prismal-Mesh-Web desde $WEB_DIR..."
(
  cd "$WEB_DIR"
  if [ ! -d node_modules ]; then
    npm ci
  fi
  NEXT_PUBLIC_CHECKOUT_URL="${NEXT_PUBLIC_CHECKOUT_URL:-https://crmytelmpleisfdfrxzu.supabase.co/functions/v1/create-checkout}" \
    npm run build
)

echo "==> Preparando dist-web/ (export estático + error.html)..."
rm -rf "$ROOT_DIR/dist-web"
mkdir -p "$ROOT_DIR/dist-web"
cp -R "$WEB_DIR/out/." "$ROOT_DIR/dist-web/"
cp "$ROOT_DIR/www/error.html" "$ROOT_DIR/dist-web/error.html"

echo "==> Sincronizando Capacitor Android..."
cd "$ROOT_DIR"
npx cap sync android
echo "Listo: dist-web/ generado y sincronizado en android/."
