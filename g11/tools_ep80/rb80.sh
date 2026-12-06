#!/bin/bash
# regenerate newobj80/world80/main80, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep80
python3 mk_newobj80.py
python3 mk_world80.py
cp /home/claude/g11/src/world80.js /tmp/w80.mjs && node --check /tmp/w80.mjs
if [ -f mk_main80.py ]; then python3 mk_main80.py; cd /home/claude/g11 && bash build80.sh 2>&1 | tail -1; fi
