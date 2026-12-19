#!/bin/bash
set -e
cd /home/claude/g11/tools_ep107; python3 mk_acts107.py; python3 mk_world107.py; cp /home/claude/g11/src/world107.js /tmp/w107.mjs && node --check /tmp/w107.mjs; python3 mk_main107.py; python3 mk_main107_run.py; cd /home/claude/g11 && bash build107.sh 2>&1 | tail -3
