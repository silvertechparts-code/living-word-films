#!/bin/bash
# regenerate world67/main67, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep67
python3 mk_world67.py
python3 mk_main67.py
cp /home/claude/g11/src/world67.js /tmp/w67.mjs && node --check /tmp/w67.mjs
cd /home/claude/g11 && bash build67.sh 2>&1 | tail -1
