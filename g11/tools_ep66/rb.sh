#!/bin/bash
# regenerate world66/main66, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep66
python3 mk_world66.py
python3 mk_main66.py
cp /home/claude/g11/src/world66.js /tmp/w66.mjs && node --check /tmp/w66.mjs
cd /home/claude/g11 && bash build66.sh 2>&1 | tail -1
