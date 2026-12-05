#!/bin/bash
# regenerate world74/main74, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep74
python3 mk_world74.py
cp /home/claude/g11/src/world74.js /tmp/w74.mjs && node --check /tmp/w74.mjs
if [ -f mk_main74.py ]; then python3 mk_main74.py; cd /home/claude/g11 && bash build74.sh 2>&1 | tail -1; fi
