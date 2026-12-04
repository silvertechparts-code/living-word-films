#!/usr/bin/env python3
# Derives the Exodus 21 reflection, question card, subtitle drawer, build script and debug scripts from the Ep70 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep71 narration: h1 63.3, h2 67.8, h3 74.6, h4 80.4, i 85.3)
s = open(S + 'src/reflect70.js').read()
L = s.split('\n')
hdr = [
 "// Episode 71, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"These laws set limits, in a world where people were owned.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Jesus called for deeper justice. The Church teaches no person may be bought or sold.\"); the person lifts their head into soft golden light (h3, \"Someone near you may have little power: a worker, a stranger, a child.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Notice them, and treat them with justice.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W71) from the Ep31 timings onto the Ep71 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "export const RT = { t0: 60, end: 85 };", "export const RT = { t0: 62.1, end: 85 };")
s = rep(s, "// Ep70 time -> Ep31 set time (h1 61.8->61.4, h2 67.6->66.9, h3 72.4->72.4, h4 78.4->79.0, question 85.3->86.1); IW70 is the inverse", "// Ep71 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 67.8->66.4, h3 74.6->72.4, h4 80.4->80.0, question 85.3->86.1); IW71 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [67.6, 66.9], [72.4, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [67.8, 66.4], [74.6, 72.4], [80.4, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW70', 'IW71').replace('W70', 'W71')
s = rep(s, "sunElev: t => lerp(14, 20, smooth(60, 80, W71(t)))", "sunElev: t => lerp(14, 20, smooth(60, 80, W71(t)))")
bad = [l[:90] for l in s.split('\n') if 'W70' in l or 'Ep70' in l or 'Episode 70' in l]; assert not bad, bad
open(S + 'src/reflect71.js', 'w').write(s)

# ---- question card (four short lines: the whole question stays on screen to the end)
s = open(S + 'src/end70.js').read()
s = rep(s, "// Episode 70 final card (question: Which commandment is hardest for you right now?)", "// Episode 71 final card (question: Who around you has the least power?)")
old = """  cineTitle(cx, t, ['WHICH'], 85.4, 89.9, { ...q, size: 88, y: 340, color: P.cream });
  cineTitle(cx, t, ['COMMANDMENT'], 85.75, 89.9, { ...q, size: 88, y: 450, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.3, 89.9, { ...q, size: 96, y: 560, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR YOU'], 86.85, 89.9, { ...q, size: 96, y: 670, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 87.15, 89.9, { ...q, size: 96, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO AROUND'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU HAS'], 85.95, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['THE LEAST'], 86.3, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['POWER?'], 86.82, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 70' not in s
open(S + 'src/end71.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs70.js').read()
s = s.replace("subs70.json", "subs71.json").replace("Episode 70", "Episode 71")
open(S + 'src/subs71.js', 'w').write(s)
if not os.path.exists(S + 'src/subs71.json'):
    open(S + 'src/subs71.json', 'w').write('[]')

# ---- build script
s = open(S + 'build70.sh').read()
s = s.replace('main70.js', 'main71.js').replace('bundle70.js', 'bundle71.js').replace('ep70.html', 'ep71.html').replace('Episode 70 - Exodus 20', 'Episode 71 - Exodus 21').replace('Episode 70', 'Episode 71')
assert not any(x in s for x in ('main70', 'bundle70', 'ep70', 'Episode 70', 'Exodus 20')), [l for l in s.split('\n') if '70' in l]
open(S + 'build71.sh', 'w').write(s); os.chmod(S + 'build71.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep71_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '70.py').read()
    s = s.replace('ep70', 'ep71').replace('main70', 'main71')
    open(S + n + '71.py', 'w').write(s)
open('/home/claude/g11/tools_ep71/rb.sh', 'w').write("""#!/bin/bash
# regenerate world71/main71, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep71
python3 mk_world71.py
python3 mk_main71.py
cp /home/claude/g11/src/world71.js /tmp/w71.mjs && node --check /tmp/w71.mjs
cd /home/claude/g11 && bash build71.sh 2>&1 | tail -1
""")
os.chmod('/home/claude/g11/tools_ep71/rb.sh', 0o755)
print('ok')
