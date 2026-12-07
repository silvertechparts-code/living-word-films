#!/bin/bash
# regenerate world85/main85 (the aux files come from mk_aux85.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep85
python3 mk_world85.py
cp /home/claude/g11/src/world85.js /tmp/w85.mjs && node --check /tmp/w85.mjs
python3 mk_main85.py
cd /home/claude/g11 && bash build85.sh 2>&1 | tail -3
