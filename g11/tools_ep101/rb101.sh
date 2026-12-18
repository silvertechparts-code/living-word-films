#!/bin/bash
# regenerate world101/main101 (the aux files come from mk_aux101.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep101
python3 mk_acts101.py
python3 mk_world101.py
cp /home/claude/g11/src/world101.js /tmp/w101.mjs && node --check /tmp/w101.mjs
python3 mk_main101.py
python3 mk_main101_run.py
cd /home/claude/g11 && bash build101.sh 2>&1 | tail -3
