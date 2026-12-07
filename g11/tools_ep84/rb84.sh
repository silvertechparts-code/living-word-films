#!/bin/bash
# regenerate world84/main84 (the aux files come from mk_aux84.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep84
python3 mk_world84.py
cp /home/claude/g11/src/world84.js /tmp/w84.mjs && node --check /tmp/w84.mjs
python3 mk_main84.py
cd /home/claude/g11 && bash build84.sh 2>&1 | tail -3
