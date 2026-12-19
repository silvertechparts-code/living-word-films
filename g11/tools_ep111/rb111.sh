#!/bin/bash
set -e
cd /home/claude/g11/tools_ep111; python3 mk_newobj111.py; python3 mk_acts111.py; python3 mk_world111.py; cp /home/claude/g11/src/world111.js /tmp/w111.mjs && node --check /tmp/w111.mjs; python3 mk_main111.py; python3 mk_main111_run.py; cd /home/claude/g11 && bash build111.sh 2>&1 | tail -3
