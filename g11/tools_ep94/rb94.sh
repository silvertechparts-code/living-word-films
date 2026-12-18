#!/bin/bash
# regenerate world94/main94 (the aux files come from mk_aux94.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep94
python3 mk_world94.py
cp /home/claude/g11/src/world94.js /tmp/w94.mjs && node --check /tmp/w94.mjs
python3 mk_main94.py
cd /home/claude/g11 && bash build94.sh 2>&1 | tail -3
