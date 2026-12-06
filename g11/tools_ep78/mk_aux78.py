#!/usr/bin/env python3
# Derives the Exodus 28 reflection, question card, subtitle drawer, build script and debug scripts from the Ep77 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep78')
from data78 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep78 narration: h1 63.2, h2 67.9, h3 73.7, h4 80.6, question 85.3)
s = open(S + 'src/reflect77.js').read()
L = s.split('\n')
hdr = [
 "// Episode 78, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Aaron carried Israel on his shoulders and over his heart.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Each name was engraved in stone and carried into God's presence.\"); the person lifts their head into soft golden light (h3, \"Who do you carry today? A struggling friend, a sick relative, family far away.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Carry them to God by name. Do not put them down.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W78) from the Ep31 timings onto the Ep78 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep77 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 69.0->66.4, h3 73.4->72.4, h4 81.4->80.0, question 85.3->86.1); IW77 is the inverse", "// Ep78 time -> Ep31 set time (start 62.1->60.0, h1 63.2->61.2, h2 67.9->66.4, h3 73.7->72.4, h4 80.6->80.0, question 85.3->86.1); IW78 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [69.0, 66.4], [73.4, 72.4], [81.4, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.2, 61.2], [67.9, 66.4], [73.7, 72.4], [80.6, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW77', 'IW78').replace('W77', 'W78')
bad = [l[:90] for l in s.split('\n') if 'W77' in l or 'Ep77' in l or 'Episode 77' in l]; assert not bad, bad
open(S + 'src/reflect78.js', 'w').write(s)

# ---- question card (the question: Whose name will you carry to God today? The words follow the narration: whose name / will you carry / to God / today)
s = open(S + 'src/end77.js').read()
s = rep(s, "// Episode 77 final card (question: What small faithful thing will you keep doing?)", "// Episode 78 final card (question: Whose name will you carry to God today?)")
old = """  cineTitle(cx, t, ['WHAT SMALL'], 85.35, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['FAITHFUL THING'], 85.85, 89.9, { ...q, size: 90, y: 520, color: P.cream });
  cineTitle(cx, t, ['WILL YOU'], 86.65, 89.9, { ...q, size: 100, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['KEEP DOING?'], 86.95, 89.9, { ...q, size: 104, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHOSE NAME'], 85.35, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILL YOU CARRY'], 85.85, 89.9, { ...q, size: 90, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO GOD'], 86.45, 89.9, { ...q, size: 108, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.95, 89.9, { ...q, size: 112, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 77' not in s
open(S + 'src/end78.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs77.js').read()
s = s.replace("subs77.json", "subs78.json").replace("Episode 77", "Episode 78")
assert not any(x in s for x in ('subs77', 'Episode 77', 'Ep77')), [l for l in s.split('\n') if 'subs77' in l]
open(S + 'src/subs78.js', 'w').write(s)
if not os.path.exists(S + 'src/subs78.json'):
    open(S + 'src/subs78.json', 'w').write('[]')

# ---- build script
s = open(S + 'build77.sh').read()
s = s.replace('main77.js', 'main78.js').replace('bundle77.js', 'bundle78.js').replace('ep77.html', 'ep78.html').replace('Episode 77 - Exodus 27', 'Episode 78 - Exodus 28').replace('Episode 77', 'Episode 78')
assert not any(x in s for x in ('main77', 'bundle77', 'ep77', 'Episode 77', 'Exodus 27')), [l for l in s.split('\n') if '77' in l]
open(S + 'build78.sh', 'w').write(s); os.chmod(S + 'build78.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep78_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '77.py').read()
    s = s.replace('ep77', 'ep78').replace('main77', 'main78')
    assert not any(x in s for x in ('ep77', 'main77')), [l for l in s.split('\n') if '77' in l]
    open(S + n + '78.py', 'w').write(s)
print('ok')
