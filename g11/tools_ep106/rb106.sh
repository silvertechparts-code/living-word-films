#!/bin/bash
# regenerate world106/main106 (the aux files come from mk_aux106.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep106
python3 mk_acts106.py
python3 mk_world106.py
cp /home/claude/g11/src/world106.js /tmp/w106.mjs && node --check /tmp/w106.mjs
python3 mk_main106.py
python3 mk_main106_run.py
cd /home/claude/g11 && bash build106.sh 2>&1 | tail -3
