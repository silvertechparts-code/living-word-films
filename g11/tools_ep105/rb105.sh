#!/bin/bash
# regenerate world105/main105 (the aux files come from mk_aux105.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep105
python3 mk_acts105.py
python3 mk_world105.py
cp /home/claude/g11/src/world105.js /tmp/w105.mjs && node --check /tmp/w105.mjs
python3 mk_main105.py
python3 mk_main105_run.py
cd /home/claude/g11 && bash build105.sh 2>&1 | tail -3
