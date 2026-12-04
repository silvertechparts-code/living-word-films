#!/bin/bash
# regenerate world69/main69, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep69
python3 mk_world69.py
python3 mk_main69.py
cp /home/claude/g11/src/world69.js /tmp/w69.mjs && node --check /tmp/w69.mjs
cd /home/claude/g11 && bash build69.sh 2>&1 | tail -1
