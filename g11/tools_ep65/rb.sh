#!/bin/bash
# regenerate world65/main65, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep65
python3 mk_world65.py
python3 mk_main65.py
cp /home/claude/g11/src/world65.js /tmp/w65.mjs && node --check /tmp/w65.mjs
cd /home/claude/g11 && bash build65.sh 2>&1 | tail -1
