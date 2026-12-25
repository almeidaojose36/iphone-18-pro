#!/bin/bash
# source/make.sh <out_dir> : same steps as the skill's kit/make.sh, with the page patched for this car (see patch_page.py)
set -euo pipefail
PRJ=$(cd "$(dirname "$0")" && pwd); KIT=${KIT:-$PRJ/../../.claude/skills/3d-product-teardown/kit}; T=$(mktemp -d); cp -r "$KIT" "$T/kit"
python3 "$PRJ/patch_page.py" "$KIT/web/viewer_template.html" "$T/kit/web/viewer_template.html"
bash "$T/kit/make.sh" "$PRJ" "$1"; rm -rf "$T"
python3 "$PRJ/check_sides.py" "$1/alef_model_a.blend" | grep -E "UNEVEN|SIDES"; test ${PIPESTATUS[0]} = 0
