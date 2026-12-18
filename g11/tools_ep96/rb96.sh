#!/bin/bash
# regenerate world96/main96 (the aux files come from mk_aux96.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep96
python3 mk_acts96.py
python3 mk_world96.py
cp /home/claude/g11/src/world96.js /tmp/w96.mjs && node --check /tmp/w96.mjs
python3 mk_main96.py
cd /home/claude/g11 && bash build96.sh 2>&1 | tail -3
