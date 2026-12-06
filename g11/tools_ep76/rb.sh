#!/bin/bash
# regenerate newobj76/world76/main76, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep76
python3 mk_newobj76.py
python3 mk_world76.py
cp /home/claude/g11/src/world76.js /tmp/w76.mjs && node --check /tmp/w76.mjs
if [ -f mk_main76.py ]; then python3 mk_main76.py; cd /home/claude/g11 && bash build76.sh 2>&1 | tail -1; fi
