#!/bin/bash
# regenerate world70/main70, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep70
python3 mk_world70.py
python3 mk_main70.py
cp /home/claude/g11/src/world70.js /tmp/w70.mjs && node --check /tmp/w70.mjs
cd /home/claude/g11 && bash build70.sh 2>&1 | tail -1
