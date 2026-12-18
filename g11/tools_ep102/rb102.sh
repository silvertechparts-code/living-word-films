#!/bin/bash
# regenerate world102/main102 (the aux files come from mk_aux102.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep102
python3 mk_acts102.py
python3 mk_world102.py
cp /home/claude/g11/src/world102.js /tmp/w102.mjs && node --check /tmp/w102.mjs
python3 mk_main102.py
python3 mk_main102_run.py
cd /home/claude/g11 && bash build102.sh 2>&1 | tail -3
