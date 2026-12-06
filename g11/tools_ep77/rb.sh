#!/bin/bash
# regenerate newobj77/world77/main77, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep77
python3 mk_newobj77.py
python3 mk_world77.py
cp /home/claude/g11/src/world77.js /tmp/w77.mjs && node --check /tmp/w77.mjs
if [ -f mk_main77.py ]; then python3 mk_main77.py; cd /home/claude/g11 && bash build77.sh 2>&1 | tail -1; fi
