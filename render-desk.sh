#!/bin/bash
# usage: render-desk.sh file.html prefix count  (1440x900 desktop screens, DPR 2)
f=$1; pre=$2; n=$3
h=$((900*n))
google-chrome --headless=new --user-data-dir=/tmp/chromeprof-$pre --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=2 \
  --window-size=1440,$h --screenshot="/tmp/$pre-full.png" --virtual-time-budget=12000 "file:///downloads/mockups/$f" 2>/dev/null
python3 - "$pre" "$n" <<'PY'
import sys
from PIL import Image
pre, n = sys.argv[1], int(sys.argv[2])
im = Image.open(f"/tmp/{pre}-full.png")
print("full", im.size)
for i in range(n):
    im.crop((0, i*1800, 2880, (i+1)*1800)).save(f"/downloads/mockups/out/{pre}-{i+1:02d}.png")
PY
