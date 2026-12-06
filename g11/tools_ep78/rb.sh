#!/bin/bash
# regenerate newobj78/world78/main78, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep78
python3 mk_newobj78.py
python3 mk_world78.py
cp /home/claude/g11/src/world78.js /tmp/w78.mjs && node --check /tmp/w78.mjs
if [ -f mk_main78.py ]; then python3 mk_main78.py; cd /home/claude/g11 && bash build78.sh 2>&1 | tail -1; fi
