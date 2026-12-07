#!/bin/bash
# regenerate world89/main89 (the aux files come from mk_aux89.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep89
python3 mk_world89.py
cp /home/claude/g11/src/world89.js /tmp/w88.mjs && node --check /tmp/w88.mjs
python3 mk_main89.py
cd /home/claude/g11 && bash build89.sh 2>&1 | tail -3
