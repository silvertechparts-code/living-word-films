#!/bin/bash
# regenerate world98/main98 (the aux files come from mk_aux98.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep98
python3 mk_tail98.py
python3 mk_acts98.py
python3 mk_world98.py
cp /home/claude/g11/src/world98.js /tmp/w98.mjs && node --check /tmp/w98.mjs
python3 mk_main98.py
python3 mk_main98_run.py
cd /home/claude/g11 && bash build98.sh 2>&1 | tail -3
