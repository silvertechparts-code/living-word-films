#!/bin/bash
# regenerate world83/main83 (the aux files come from mk_aux83.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep83
python3 mk_world83.py
cp /home/claude/g11/src/world83.js /tmp/w83.mjs && node --check /tmp/w83.mjs
python3 mk_main83.py
cd /home/claude/g11 && bash build83.sh 2>&1 | tail -3
