#!/bin/bash
# regenerate world64/main64, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep64
python3 mk_world64.py
python3 mk_main64.py
cp /home/claude/g11/src/world64.js /tmp/w64.mjs && node --check /tmp/w64.mjs
cd /home/claude/g11 && bash build64.sh 2>&1 | tail -1
