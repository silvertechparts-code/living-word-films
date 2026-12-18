#!/bin/bash
# regenerate world100/main100 (the aux files come from mk_aux100.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep100
python3 mk_tail100.py
python3 mk_acts100.py
python3 mk_world100.py
cp /home/claude/g11/src/world100.js /tmp/w100.mjs && node --check /tmp/w100.mjs
python3 mk_main100.py
python3 mk_main100_run.py
cd /home/claude/g11 && bash build100.sh 2>&1 | tail -3
