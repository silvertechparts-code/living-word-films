#!/usr/bin/env python3
# Derives the Exodus 23 reflection, question card, subtitle drawer, build script and debug scripts from the Ep72 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep73 narration: h1 63.3, h2 70.2, h3 74.4, h4 80.6, question 85.3)
s = open(S + 'src/reflect72.js').read()
L = s.split('\n')
hdr = [
 "// Episode 73, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God's law asks for honesty when it costs you, and kindness even to an enemy.\");",
 "// the road quietly begins to glow while the person stays still, and does not move with anything else (h2, \"Do not follow the crowd in doing wrong.\"); the person lifts their head into soft golden light (h3, \"Maybe the crowd today is a group chat, a team, or a workplace.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Stay honest, stay kind, and take your day of rest.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W73) from the Ep31 timings onto the Ep73 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep72 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 69.6->66.4, h3 73.5->72.4, h4 81.6->80.0, question 85.3->86.1); IW72 is the inverse", "// Ep73 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.2->66.4, h3 74.4->72.4, h4 80.6->80.0, question 85.3->86.1); IW73 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [69.6, 66.4], [73.5, 72.4], [81.6, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [70.2, 66.4], [74.4, 72.4], [80.6, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW72', 'IW73').replace('W72', 'W73')
bad = [l[:90] for l in s.split('\n') if 'W72' in l or 'Ep72' in l or 'Episode 72' in l]; assert not bad, bad
open(S + 'src/reflect73.js', 'w').write(s)

# ---- question card (four short lines: the whole question stays on screen to the end)
s = open(S + 'src/end72.js').read()
s = rep(s, "// Episode 72 final card (question: Who near you needs to be noticed?)", "// Episode 73 final card (question: Where is the crowd pulling you right now?)")
old = """  cineTitle(cx, t, ['WHO NEAR'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU NEEDS'], 85.8, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO BE'], 86.2, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['NOTICED?'], 86.45, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE IS'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['THE CROWD'], 85.68, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['PULLING YOU'], 86.2, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.7, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 72' not in s
open(S + 'src/end73.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs72.js').read()
s = s.replace("subs72.json", "subs73.json").replace("Episode 72", "Episode 73")
assert '72' not in s.replace('subs73', ''), [l for l in s.split('\n') if '72' in l]
open(S + 'src/subs73.js', 'w').write(s)
if not os.path.exists(S + 'src/subs73.json'):
    open(S + 'src/subs73.json', 'w').write('[]')

# ---- build script
s = open(S + 'build72.sh').read()
s = s.replace('main72.js', 'main73.js').replace('bundle72.js', 'bundle73.js').replace('ep72.html', 'ep73.html').replace('Episode 72 - Exodus 22', 'Episode 73 - Exodus 23').replace('Episode 72', 'Episode 73')
assert not any(x in s for x in ('main72', 'bundle72', 'ep72', 'Episode 72', 'Exodus 22')), [l for l in s.split('\n') if '72' in l]
open(S + 'build73.sh', 'w').write(s); os.chmod(S + 'build73.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep73_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '72.py').read()
    s = s.replace('ep72', 'ep73').replace('main72', 'main73')
    assert 'ep72' not in s and 'main72' not in s, [l for l in s.split('\n') if '72' in l]
    open(S + n + '73.py', 'w').write(s)
open('/home/claude/g11/tools_ep73/rb.sh', 'w').write("""#!/bin/bash
# regenerate world73/main73, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep73
python3 mk_world73.py
python3 mk_main73.py
cp /home/claude/g11/src/world73.js /tmp/w73.mjs && node --check /tmp/w73.mjs
cd /home/claude/g11 && bash build73.sh 2>&1 | tail -1
""")
os.chmod('/home/claude/g11/tools_ep73/rb.sh', 0o755)
print('ok')
