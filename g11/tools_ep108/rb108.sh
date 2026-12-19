#!/bin/bash
set -e
cd /home/claude/g11/tools_ep108; python3 mk_acts108.py; python3 mk_world108.py; cp /home/claude/g11/src/world108.js /tmp/w108.mjs && node --check /tmp/w108.mjs; python3 mk_main108.py; python3 mk_main108_run.py; cd /home/claude/g11 && bash build108.sh 2>&1 | tail -3
