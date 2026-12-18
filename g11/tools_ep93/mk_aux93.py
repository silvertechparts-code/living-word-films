#!/usr/bin/env python3
# Derives the Leviticus 3 reflection, question card, subtitle drawer and build script from the Ep92 files (src/subs92.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep93')
from data93 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep93 narration: h1 62.5, h2 71.65, h3 76.1, h4 81.65, question 85.4)
s = open(S + 'src/reflect92.js').read()
L = s.split('\n')
hdr = [
 "// Episode 93, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"In this offering, ordinary families came close to God, each with their own animal and a hand on its head.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Nobody needed an invitation from a king.\"); the person lifts their head into soft golden light (h3, \"Maybe you feel too small, too busy or too far from him.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Come near anyway. He made a way.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W93) from the Ep31 timings onto the Ep93 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep92 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep93 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 76.1->72.4 (the head lifts), 81.65->79.4 (the open hands at \"come near\"), 85.4->84.4; the slope is .82 up to h3, 1.26 up to h4, 1.33 up to the question and 1.2 at the end); IW93 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [73.2, 72.4], [80.6, 79.4], [85.4, 84.9], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [76.1, 72.4], [81.65, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW92', 'IW93').replace('W92', 'W93')
bad = [l[:90] for l in s.split('\n') if 'W92' in l or 'Ep92' in l or 'Episode 92' in l]; assert not bad, bad
open(S + 'src/reflect93.js', 'w').write(s)

# ---- question card (the question: What keeps you from coming close to God?  words: what 85.40, keeps 85.68, you 85.98, from 86.16, coming 86.42, close 86.76, to 87.06, god 87.20-87.67)
s = open(S + 'src/end92.js').read()
s = rep(s, "// Episode 92 final card (question: What ordinary work can you offer today?)", "// Episode 93 final card (question: What keeps you from coming close to God?)")
old = """  cineTitle(cx, t, ['WHAT ORDINARY'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['WORK CAN YOU'], 86.34, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['OFFER TODAY?'], 86.98, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT KEEPS YOU'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['FROM COMING'], 86.16, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['CLOSE TO GOD?'], 86.76, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 92' not in s
open(S + 'src/end93.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs92.js').read()
s = s.replace("subs92.json", "subs93.json").replace("Episode 92", "Episode 93")
assert not any(x in s for x in ('subs92', 'Episode 92')), [l for l in s.split('\n') if 'subs92' in l]
open(S + 'src/subs93.js', 'w').write(s)
if not os.path.exists(S + 'src/subs93.json'):
    open(S + 'src/subs93.json', 'w').write('[]')

# ---- build script
s = open(S + 'build92.sh').read()
s = s.replace('main92.js', 'main93.js').replace('bundle92.js', 'bundle93.js').replace('ep92.html', 'ep93.html').replace('Episode 92 - Leviticus 2', 'Episode 93 - Leviticus 3').replace('Episode 92', 'Episode 93')
assert not any(x in s for x in ('main92', 'bundle92', 'ep92', 'Episode 92', 'Leviticus 2')), [l for l in s.split('\n') if '92' in l]
open(S + 'build93.sh', 'w').write(s); os.chmod(S + 'build93.sh', 0o755)
print('ok')
