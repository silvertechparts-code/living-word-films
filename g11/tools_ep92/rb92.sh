#!/bin/bash
# regenerate world92/main92 (the aux files come from mk_aux92.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep92
python3 mk_world92.py
cp /home/claude/g11/src/world92.js /tmp/w92.mjs && node --check /tmp/w92.mjs
python3 mk_main92.py
cd /home/claude/g11 && bash build92.sh 2>&1 | tail -3
