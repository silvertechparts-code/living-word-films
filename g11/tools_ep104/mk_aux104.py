#!/usr/bin/env python3
# Derives the Leviticus 14 reflection, question card, subtitle drawer and build script from the Ep103 files (src/subs103.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep104')
from data104 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the warp table (the Ep104 narration: h1 62.0, h2 67.5, h3 72.0, h4 78.4, question 85.4)
s = open(S + 'src/reflect103.js').read()
L = s.split('\n')
hdr = [
 "// Episode 104, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"When a person was healed, there was a ceremony to welcome them back.\"; h2, \"And the priest went out to meet them, outside the camp.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe someone you know has been far from family, friends or church.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"welcome them home\" in h4 they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W104) from the Ep31 timings onto the Ep104 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep103 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep104 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 77.9->72.4 (the head lifts before \"Go out to meet them\"), 79.7->79.4 (the open hands just before \"welcome them home\"), 85.4->84.4); IW104 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [77.9, 72.4], [79.7, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW103', 'IW104').replace('W103', 'W104')
bad = [l[:90] for l in s.split('\n') if '103' in l]; assert not bad, bad
open(S + 'src/reflect104.js', 'w').write(s)

# ---- question card (the question: Who could you welcome back today?  words: who 85.40, could 85.56, you 85.72, welcome 85.90, back 86.36, today 86.64)
s = open(S + 'src/end103.js').read()
s = rep(s, "// Episode 103 final card (question: Who around you feels left outside?)", "// Episode 104 final card (question: Who could you welcome back today?)")
old = """  cineTitle(cx, t, ['WHO AROUND YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['FEELS LEFT'], 86.04, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['OUTSIDE?'], 86.74, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO COULD YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['WELCOME BACK'], 85.9, 89.9, { ...q, size: 108, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.64, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 103' not in s
open(S + 'src/end104.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs103.js').read()
s = s.replace("subs103.json", "subs104.json").replace("Episode 103", "Episode 104")
assert not any(x in s for x in ('subs103', 'Episode 103')), [l for l in s.split('\n') if 'subs103' in l]
open(S + 'src/subs104.js', 'w').write(s)
if not os.path.exists(S + 'src/subs104.json'):
    open(S + 'src/subs104.json', 'w').write('[]')

# ---- build script
s = open(S + 'build103.sh').read()
s = s.replace('main103.js', 'main104.js').replace('bundle103.js', 'bundle104.js').replace('ep103.html', 'ep104.html').replace('Episode 103 - Leviticus 13', 'Episode 104 - Leviticus 14').replace('Episode 103', 'Episode 104')
assert not any(x in s for x in ('main103', 'bundle103', 'ep103', 'Episode 103', 'Leviticus 13')), [l for l in s.split('\n') if '103' in l]
open(S + 'build104.sh', 'w').write(s); os.chmod(S + 'build104.sh', 0o755)
print('ok')
