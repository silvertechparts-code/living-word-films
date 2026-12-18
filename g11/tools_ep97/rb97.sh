#!/bin/bash
# regenerate world97/main97 (the aux files come from mk_aux97.py once), syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep97
python3 mk_tail97.py
python3 mk_acts97.py
python3 mk_world97.py
cp /home/claude/g11/src/world97.js /tmp/w97.mjs && node --check /tmp/w97.mjs
python3 mk_main97.py
python3 mk_main97_run.py
cd /home/claude/g11 && bash build97.sh 2>&1 | tail -3
