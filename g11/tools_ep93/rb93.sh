#!/bin/bash
# regenerate world93/main93 (the aux files come from mk_aux93.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep93
python3 mk_world93.py
cp /home/claude/g11/src/world93.js /tmp/w93.mjs && node --check /tmp/w93.mjs
python3 mk_main93.py
cd /home/claude/g11 && bash build93.sh 2>&1 | tail -3
