#!/bin/bash
# regenerate world82/main82 (the aux files come from mk_aux82.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep82
python3 mk_world82.py
cp /home/claude/g11/src/world82.js /tmp/w82.mjs && node --check /tmp/w82.mjs
python3 mk_main82.py
cd /home/claude/g11 && bash build82.sh 2>&1 | tail -3
