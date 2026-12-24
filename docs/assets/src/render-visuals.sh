#!/usr/bin/env bash
# Builds the README visuals: writes the two sources from the package's own pattern engine
# (gen-visuals.py), then renders them with headless Chrome:
#   docs/assets/banner.svg          -> docs/assets/banner.png          (2560 x 720, transparent corners)
#   docs/assets/social-preview.html -> docs/assets/social-preview.png  (1280 x 640)
# No network needed: the font (JetBrains Mono) is embedded in both sources.
# Usage: docs/assets/src/render-visuals.sh        (CHROME=/path/to/chrome for another browser)
set -euo pipefail

CHROME=${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}
assets=$(cd "$(dirname "$0")/.." && pwd)

if [ ! -x "$CHROME" ] && ! command -v "$CHROME" >/dev/null 2>&1; then
  echo "ko: Chrome not found: $CHROME (set CHROME=...)" >&2
  exit 1
fi

python3 "$assets/src/gen-visuals.py"

# Throwaway profile: the user's Chrome profile is left alone.
profile=$(mktemp -d "${TMPDIR:-/tmp}/render-visuals.XXXXXX")
trap 'rm -rf "$profile"' EXIT

NOSANDBOX=""; [ "$(id -u)" = 0 ] && NOSANDBOX=--no-sandbox  # root in a container
shot() { # shot <source> <png> <width> <height> <scale> [extra flag]
  "$CHROME" ${NOSANDBOX:+"$NOSANDBOX"} --headless --disable-gpu --hide-scrollbars --user-data-dir="$profile" \
    --force-device-scale-factor="$5" --window-size="$3,$4" --virtual-time-budget=5000 ${6:+"$6"} \
    --screenshot="$assets/$2" "file://$assets/$1" >/dev/null 2>&1
  [ -s "$assets/$2" ] || { echo "ko: $2 not rendered" >&2; exit 1; }
  echo "ok: $2"
}

shot banner.svg banner.png 1280 360 2 --default-background-color=00000000
shot social-preview.html social-preview.png 1280 640 1
