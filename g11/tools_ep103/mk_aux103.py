#!/usr/bin/env python3
# Derives the Leviticus 13 reflection, question card, subtitle drawer and build script from the Ep102 files (src/subs102.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep103')
from data103 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the warp table (the Ep103 narration: h1 62.0, h2 67.9, h3 72.4, h4 78.6, question 85.4)
s = open(S + 'src/reflect102.js').read()
L = s.split('\n')
hdr = [
 "// Episode 103, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"This chapter is hard to read. These laws were about worship, not guilt.\"; h2, \"Still, a person lived alone, calling out a warning.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe someone near you is alone with a sickness, a label or a secret.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"Go to them\" in h4 they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W103) from the Ep31 timings onto the Ep103 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep102 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep103 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 78.2->72.4 (the head lifts before \"Do not leave them outside the camp\"), 80.8->79.4 (the open hands just before \"Go to them\"), 85.4->84.4); IW103 is the inverse")
s = s.replace('IW102', 'IW103').replace('W102', 'W103')
bad = [l[:90] for l in s.split('\n') if '102' in l]; assert not bad, bad
open(S + 'src/reflect103.js', 'w').write(s)

# ---- question card (the question: Who around you feels left outside?  words: who 85.40, around 85.58, you 85.88, feels 86.04, left 86.38, outside 86.74)
s = open(S + 'src/end102.js').read()
s = rep(s, "// Episode 102 final card (question: What are you recovering from right now?)", "// Episode 103 final card (question: Who around you feels left outside?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['RECOVERING FROM'], 86.08, 89.9, { ...q, size: 84, y: 580, color: P.cream });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.96, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO AROUND YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['FEELS LEFT'], 86.04, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['OUTSIDE?'], 86.74, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 102' not in s
open(S + 'src/end103.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs102.js').read()
s = s.replace("subs102.json", "subs103.json").replace("Episode 102", "Episode 103")
assert not any(x in s for x in ('subs102', 'Episode 102')), [l for l in s.split('\n') if 'subs102' in l]
open(S + 'src/subs103.js', 'w').write(s)
if not os.path.exists(S + 'src/subs103.json'):
    open(S + 'src/subs103.json', 'w').write('[]')

# ---- build script
s = open(S + 'build102.sh').read()
s = s.replace('main102.js', 'main103.js').replace('bundle102.js', 'bundle103.js').replace('ep102.html', 'ep103.html').replace('Episode 102 - Leviticus 12', 'Episode 103 - Leviticus 13').replace('Episode 102', 'Episode 103')
assert not any(x in s for x in ('main102', 'bundle102', 'ep102', 'Episode 102', 'Leviticus 12')), [l for l in s.split('\n') if '102' in l]
open(S + 'build103.sh', 'w').write(s); os.chmod(S + 'build103.sh', 0o755)
print('ok')
