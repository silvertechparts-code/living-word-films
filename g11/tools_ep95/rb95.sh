#!/bin/bash
# regenerate world95/main95 (the aux files come from mk_aux95.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep95
python3 mk_acts95.py
python3 mk_world95.py
cp /home/claude/g11/src/world95.js /tmp/w95.mjs && node --check /tmp/w95.mjs
python3 mk_main95.py
cd /home/claude/g11 && bash build95.sh 2>&1 | tail -3
