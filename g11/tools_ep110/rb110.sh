#!/bin/bash
set -e
cd /home/claude/g11/tools_ep110; python3 mk_acts110.py; python3 mk_world110.py; cp /home/claude/g11/src/world110.js /tmp/w110.mjs && node --check /tmp/w110.mjs; python3 mk_main110.py; python3 mk_main110_run.py; cd /home/claude/g11 && bash build110.sh 2>&1 | tail -3
