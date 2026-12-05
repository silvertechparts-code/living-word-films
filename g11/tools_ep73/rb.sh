#!/bin/bash
# regenerate world73/main73, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep73
python3 mk_world73.py
python3 mk_main73.py
cp /home/claude/g11/src/world73.js /tmp/w73.mjs && node --check /tmp/w73.mjs
cd /home/claude/g11 && bash build73.sh 2>&1 | tail -1
