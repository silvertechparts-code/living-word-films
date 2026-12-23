#!/bin/bash
set -e
cd /home/claude/g11/tools_ep112; python3 mk_newobj112.py; python3 mk_acts112.py; python3 mk_world112.py; cp /home/claude/g11/src/world112.js /tmp/w112.mjs && node --check /tmp/w112.mjs; python3 mk_main112.py; cd /home/claude/g11 && bash build112.sh 2>&1 | tail -3
