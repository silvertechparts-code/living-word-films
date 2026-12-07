#!/bin/bash
# regenerate world90/main90 (the aux files come from mk_aux90.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep90
python3 mk_world90.py
cp /home/claude/g11/src/world90.js /tmp/w90.mjs && node --check /tmp/w90.mjs
python3 mk_main90.py
cd /home/claude/g11 && bash build90.sh 2>&1 | tail -3
