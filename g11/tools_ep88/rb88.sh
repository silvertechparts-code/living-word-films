#!/bin/bash
# regenerate world88/main88 (the aux files come from mk_aux87.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep88
python3 mk_world88.py
cp /home/claude/g11/src/world88.js /tmp/w87.mjs && node --check /tmp/w87.mjs
python3 mk_main88.py
cd /home/claude/g11 && bash build88.sh 2>&1 | tail -3
