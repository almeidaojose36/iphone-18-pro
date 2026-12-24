#!/bin/bash
# make.sh <project_dir> <out_dir> [backdrop_dir] : build -> export -> compress -> page -> checks
# project_dir holds build.py and product.json. Nothing outside out_dir and the tool cache is written.
set -euo pipefail
KIT=$(cd "$(dirname "$0")" && pwd); PRJ=$(cd "$1" && pwd); mkdir -p "$2"; OUT=$(cd "$2" && pwd); BD=${3:-}
W=${TEARDOWN_CACHE:-$HOME/.cache/3d-product-teardown}; mkdir -p "$W"
python3 -c "import bpy, shapely, numpy, PIL" 2>/dev/null || pip install -q bpy shapely numpy pillow
cp "$KIT"/web/*.mjs "$KIT"/web/*.js "$KIT"/web/package.json "$W"/
[ -d "$W/node_modules/three" ] || (cd "$W" && npm install --silent --no-fund --no-audit)
[ -f "$W/three.min.js" ] || (cd "$W" && npx esbuild three-entry.js --bundle --minify --format=iife --global-name=THREE3D --outfile=three.min.js --log-level=error)
run() { local log="$OUT/.$1.log"; shift; "$@" > "$log" 2>&1 || { grep -vE "^\s*$" "$log" | tail -25; exit 1; }; }   # Blender is noisy: show its output only when it fails
PYTHONPATH="$KIT" run build python3 "$PRJ/build.py" "$OUT"; grep saved "$OUT/.build.log" || true
SLUG=$(python3 -c "import json,sys; print(json.load(open(sys.argv[1]))['slug'])" "$PRJ/product.json")
run export python3 "$KIT/export_web.py" "$OUT/$SLUG.blend" "$OUT/$SLUG.glb"; grep -o "triangles.*" "$OUT/.export.log" || true
(cd "$W" && node compress.mjs "$OUT/$SLUG.glb" "$OUT/.web.glb" $(python3 -c "import json,sys; c = json.load(open(sys.argv[1])); print(c.get('normalBits', 8), c.get('snap', 0))" "$PRJ/product.json") && node pack.mjs "$KIT/web/viewer_template.html" "$OUT/.web.glb" three.min.js "$PRJ/product.json" "$OUT/${SLUG}_preview.html" $BD)
run verify python3 "$KIT/verify.py" "$OUT" & V=$!; (cd "$W" && node test.mjs "$OUT/${SLUG}_preview.html") & T=$!
wait $V && grep -E "VERIFY" "$OUT/.verify.log"; wait $T; rm -f "$OUT"/.*.log "$OUT/.web.glb"
