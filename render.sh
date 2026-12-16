#!/bin/bash
# usage: render.sh file.html prefix count
f=$1; pre=$2; n=$3
h=$((844*n))
google-chrome --headless=new --user-data-dir=/tmp/chromeprof-$pre --disable-gpu --no-sandbox --hide-scrollbars --force-device-scale-factor=2 \
  --window-size=390,$h --screenshot="/tmp/$pre-full.png" --virtual-time-budget=12000 "file:///downloads/mockups/$f" 2>/dev/null
python3 - "$pre" "$n" <<'PY'
import sys
from PIL import Image
pre, n = sys.argv[1], int(sys.argv[2])
im = Image.open(f"/tmp/{pre}-full.png")
print("full", im.size)
for i in range(n):
    box = (0, i*1688, 780, (i+1)*1688)
    im.crop(box).save(f"/downloads/mockups/out/{pre}-{i+1:02d}.png")
PY
