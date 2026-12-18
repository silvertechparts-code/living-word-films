#!/usr/bin/env python3
# Derives the Leviticus 6 reflection, question card, subtitle drawer and build script from the Ep95 files (src/subs95.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep96')
from data96 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep96 narration: h1 62.5, h2 70.3, h3 75.6, h4 82.0, question 85.4)
s = open(S + 'src/reflect95.js').read()
L = s.split('\n')
hdr = [
 "// Episode 96, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The chapter has two parts: make it right with your neighbor, and keep the fire lit before God.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"A fifth was added, an honest repair and not a minimum.\"; h3, \"Maybe there is a debt you never repaid, or a prayer gone cold.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"Repay it. Rekindle it.\" they open their hands and take one step out along the lit road (h4). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W96) from the Ep31 timings onto the Ep96 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep95 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep96 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.6->72.4 (the head lifts as the thought ends), 82.0->79.4 (the open hands at \"Repay it\"), 85.4->84.4); IW96 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [78.0, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [78.6, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW95', 'IW96').replace('W95', 'W96')
bad = [l[:90] for l in s.split('\n') if 'W95' in l or 'Ep95' in l or 'Episode 95' in l]; assert not bad, bad
open(S + 'src/reflect96.js', 'w').write(s)

# ---- question card (the question: What do you need to make right today?  words: what 85.40, do 85.60, you 85.68, need 85.86, to 86.06, make 86.16, right 86.46, today 86.76)
s = open(S + 'src/end95.js').read()
s = rep(s, "// Episode 95 final card (question: What do you need to say to God?)", "// Episode 96 final card (question: What do you need to make right today?)")
old = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO SAY'], 85.98, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 86.48, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO MAKE'], 85.86, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['RIGHT TODAY?'], 86.46, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 95' not in s
open(S + 'src/end96.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs95.js').read()
s = s.replace("subs95.json", "subs96.json").replace("Episode 95", "Episode 96")
assert not any(x in s for x in ('subs95', 'Episode 95')), [l for l in s.split('\n') if 'subs95' in l]
open(S + 'src/subs96.js', 'w').write(s)
if not os.path.exists(S + 'src/subs96.json'):
    open(S + 'src/subs96.json', 'w').write('[]')

# ---- build script
s = open(S + 'build95.sh').read()
s = s.replace('main95.js', 'main96.js').replace('bundle95.js', 'bundle96.js').replace('ep95.html', 'ep96.html').replace('Episode 95 - Leviticus 5', 'Episode 96 - Leviticus 6').replace('Episode 95', 'Episode 96')
assert not any(x in s for x in ('main95', 'bundle95', 'ep95', 'Episode 95', 'Leviticus 5')), [l for l in s.split('\n') if '95' in l]
open(S + 'build96.sh', 'w').write(s); os.chmod(S + 'build96.sh', 0o755)
print('ok')
