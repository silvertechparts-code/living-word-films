#!/usr/bin/env python3
# Derives the Exodus 22 reflection, question card, subtitle drawer, build script and debug scripts from the Ep71 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep72 narration: h1 63.3, h2 69.6, h3 73.5, h4 81.6, question 85.3)
s = open(S + 'src/reflect71.js').read()
L = s.split('\n')
hdr = [
 "// Episode 72, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"In the middle of these laws, God stops at a cloak, a widow, a foreigner.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"He listens when the powerless cry out.\"); the person lifts their head into soft golden light (h3, \"Maybe someone near you is unseen: the new student, the lonely neighbor, the worker nobody greets.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Be the one who notices. God already has.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W72) from the Ep31 timings onto the Ep72 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep71 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 67.8->66.4, h3 74.6->72.4, h4 80.4->80.0, question 85.3->86.1); IW71 is the inverse", "// Ep72 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 69.6->66.4, h3 73.5->72.4, h4 81.6->80.0, question 85.3->86.1); IW72 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [67.8, 66.4], [74.6, 72.4], [80.4, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [69.6, 66.4], [73.5, 72.4], [81.6, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW71', 'IW72').replace('W71', 'W72')
bad = [l[:90] for l in s.split('\n') if 'W71' in l or 'Ep71' in l or 'Episode 71' in l]; assert not bad, bad
open(S + 'src/reflect72.js', 'w').write(s)

# ---- question card (four short lines: the whole question stays on screen to the end)
s = open(S + 'src/end71.js').read()
s = rep(s, "// Episode 71 final card (question: Who around you has the least power?)", "// Episode 72 final card (question: Who near you needs to be noticed?)")
old = """  cineTitle(cx, t, ['WHO AROUND'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU HAS'], 85.95, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['THE LEAST'], 86.3, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['POWER?'], 86.82, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO NEAR'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU NEEDS'], 85.8, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO BE'], 86.2, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['NOTICED?'], 86.45, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 71' not in s
open(S + 'src/end72.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs71.js').read()
s = s.replace("subs71.json", "subs72.json").replace("Episode 71", "Episode 72")
open(S + 'src/subs72.js', 'w').write(s)
if not os.path.exists(S + 'src/subs72.json'):
    open(S + 'src/subs72.json', 'w').write('[]')

# ---- build script
s = open(S + 'build71.sh').read()
s = s.replace('main71.js', 'main72.js').replace('bundle71.js', 'bundle72.js').replace('ep71.html', 'ep72.html').replace('Episode 71 - Exodus 21', 'Episode 72 - Exodus 22').replace('Episode 71', 'Episode 72')
assert not any(x in s for x in ('main71', 'bundle71', 'ep71', 'Episode 71', 'Exodus 21')), [l for l in s.split('\n') if '71' in l]
open(S + 'build72.sh', 'w').write(s); os.chmod(S + 'build72.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep72_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '71.py').read()
    s = s.replace('ep71', 'ep72').replace('main71', 'main72')
    open(S + n + '72.py', 'w').write(s)
open('/home/claude/g11/tools_ep72/rb.sh', 'w').write("""#!/bin/bash
# regenerate world72/main72, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep72
python3 mk_world72.py
python3 mk_main72.py
cp /home/claude/g11/src/world72.js /tmp/w72.mjs && node --check /tmp/w72.mjs
cd /home/claude/g11 && bash build72.sh 2>&1 | tail -1
""")
os.chmod('/home/claude/g11/tools_ep72/rb.sh', 0o755)
print('ok')
