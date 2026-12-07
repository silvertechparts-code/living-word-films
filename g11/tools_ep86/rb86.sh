#!/bin/bash
# regenerate world86/main86 (the aux files come from mk_aux86.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep86
python3 mk_world86.py
cp /home/claude/g11/src/world86.js /tmp/w86.mjs && node --check /tmp/w86.mjs
python3 mk_main86.py
cd /home/claude/g11 && bash build86.sh 2>&1 | tail -3
