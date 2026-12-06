#!/bin/bash
# regenerate newobj79/world79/main79, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep79
python3 mk_newobj79.py
python3 mk_world79.py
cp /home/claude/g11/src/world79.js /tmp/w79.mjs && node --check /tmp/w79.mjs
if [ -f mk_main79.py ]; then python3 mk_main79.py; cd /home/claude/g11 && bash build79.sh 2>&1 | tail -1; fi
