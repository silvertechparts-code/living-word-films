#!/bin/bash
# regenerate world99/main99 (the aux files come from mk_aux99.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep99
python3 mk_tail99.py
python3 mk_acts99.py
python3 mk_world99.py
cp /home/claude/g11/src/world99.js /tmp/w99.mjs && node --check /tmp/w99.mjs
python3 mk_main99.py
python3 mk_main99_run.py
cd /home/claude/g11 && bash build99.sh 2>&1 | tail -3
