#!/bin/bash
# regenerate world103/main103 (the aux files come from mk_aux103.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep103
python3 mk_acts103.py
python3 mk_world103.py
cp /home/claude/g11/src/world103.js /tmp/w103.mjs && node --check /tmp/w103.mjs
python3 mk_main103.py
python3 mk_main103_run.py
cd /home/claude/g11 && bash build103.sh 2>&1 | tail -3
