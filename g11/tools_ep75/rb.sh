#!/bin/bash
# regenerate world75/main75, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep75
python3 mk_world75.py
cp /home/claude/g11/src/world75.js /tmp/w75.mjs && node --check /tmp/w75.mjs
if [ -f mk_main75.py ]; then python3 mk_main75.py; cd /home/claude/g11 && bash build75.sh 2>&1 | tail -1; fi
