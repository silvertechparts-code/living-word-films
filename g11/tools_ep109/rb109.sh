#!/bin/bash
set -e
cd /home/claude/g11/tools_ep109; python3 mk_acts109.py; python3 mk_world109.py; cp /home/claude/g11/src/world109.js /tmp/w109.mjs && node --check /tmp/w109.mjs; python3 mk_main109.py; python3 mk_main109_run.py; cd /home/claude/g11 && bash build109.sh 2>&1 | tail -3
