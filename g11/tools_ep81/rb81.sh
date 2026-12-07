#!/bin/bash
# regenerate newobj81/world81/main81, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep81
python3 mk_newobj81.py
python3 mk_world81.py
cp /home/claude/g11/src/world81.js /tmp/w81.mjs && node --check /tmp/w81.mjs
if [ -f mk_main81.py ]; then python3 mk_main81.py; cd /home/claude/g11 && bash build81.sh 2>&1 | tail -1; fi
