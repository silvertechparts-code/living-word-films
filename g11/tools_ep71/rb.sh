#!/bin/bash
# regenerate world71/main71, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep71
python3 mk_world71.py
python3 mk_main71.py
cp /home/claude/g11/src/world71.js /tmp/w71.mjs && node --check /tmp/w71.mjs
cd /home/claude/g11 && bash build71.sh 2>&1 | tail -1
