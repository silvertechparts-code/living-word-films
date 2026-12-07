#!/bin/bash
# regenerate world91/main91 (the aux files come from mk_aux91.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep91
python3 mk_world91.py
cp /home/claude/g11/src/world91.js /tmp/w91.mjs && node --check /tmp/w91.mjs
python3 mk_main91.py
cd /home/claude/g11 && bash build91.sh 2>&1 | tail -3
