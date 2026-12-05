#!/bin/bash
# regenerate world72/main72, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep72
python3 mk_world72.py
python3 mk_main72.py
cp /home/claude/g11/src/world72.js /tmp/w72.mjs && node --check /tmp/w72.mjs
cd /home/claude/g11 && bash build72.sh 2>&1 | tail -1
