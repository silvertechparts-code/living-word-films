#!/bin/bash
# regenerate world87/main87 (the aux files come from mk_aux87.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep87
python3 mk_world87.py
cp /home/claude/g11/src/world87.js /tmp/w87.mjs && node --check /tmp/w87.mjs
python3 mk_main87.py
cd /home/claude/g11 && bash build87.sh 2>&1 | tail -3
