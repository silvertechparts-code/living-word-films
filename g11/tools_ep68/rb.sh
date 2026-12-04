#!/bin/bash
# regenerate world68/main68, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep68
python3 mk_world68.py
python3 mk_main68.py
cp /home/claude/g11/src/world68.js /tmp/w68.mjs && node --check /tmp/w68.mjs
cd /home/claude/g11 && bash build68.sh 2>&1 | tail -1
