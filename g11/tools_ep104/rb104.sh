#!/bin/bash
# regenerate world104/main104 (the aux files come from mk_aux104.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep104
python3 mk_acts104.py
python3 mk_world104.py
cp /home/claude/g11/src/world104.js /tmp/w104.mjs && node --check /tmp/w104.mjs
python3 mk_main104.py
python3 mk_main104_run.py
cd /home/claude/g11 && bash build104.sh 2>&1 | tail -3
