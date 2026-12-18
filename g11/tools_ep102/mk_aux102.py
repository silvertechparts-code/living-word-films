#!/usr/bin/env python3
# Derives the Leviticus 12 reflection, question card, subtitle drawer and build script from the Ep101 files (src/subs101.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep102')
from data102 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep102 narration: h1 62.0, h2 67.4, h3 72.0, h4 78.6, question 85.4)
s = open(S + 'src/reflect101.js').read()
L = s.split('\n')
hdr = [
 "// Episode 102, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The law gave a new mother time, and a way back to worship.\"; h2, \"And if she was poor, two birds were enough.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you are recovering from a birth, an illness or a hard year.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"there is a way back\" in h4 they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W102) from the Ep31 timings onto the Ep102 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep101 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep102 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 78.2->72.4 (the head lifts at \"hard year\" and \"take the time\"), 80.8->79.4 (the open hands at \"there is a way back\"), 85.4->84.4); IW102 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [78.8, 72.4], [81.4, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.0, 60.9], [78.2, 72.4], [80.8, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW101', 'IW102').replace('W101', 'W102')
bad = [l[:90] for l in s.split('\n') if '101' in l]; assert not bad, bad
open(S + 'src/reflect102.js', 'w').write(s)

# ---- question card (the question: What are you recovering from right now?  words: what 85.40, are 85.62, you 85.74, recovering 86.08, from 86.74, right 86.96, now 87.26)
s = open(S + 'src/end101.js').read()
s = rep(s, "// Episode 101 final card (question: How could your next meal become a prayer?)", "// Episode 102 final card (question: What are you recovering from right now?)")
old = """  cineTitle(cx, t, ['HOW COULD YOUR'], 85.4, 89.9, { ...q, size: 88, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEXT MEAL'], 85.96, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['BECOME A PRAYER?'], 86.58, 89.9, { ...q, size: 84, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['RECOVERING FROM'], 86.08, 89.9, { ...q, size: 84, y: 580, color: P.cream });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.96, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 101' not in s
open(S + 'src/end102.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs101.js').read()
s = s.replace("subs101.json", "subs102.json").replace("Episode 101", "Episode 102")
assert not any(x in s for x in ('subs101', 'Episode 101')), [l for l in s.split('\n') if 'subs101' in l]
open(S + 'src/subs102.js', 'w').write(s)
if not os.path.exists(S + 'src/subs102.json'):
    open(S + 'src/subs102.json', 'w').write('[]')

# ---- build script
s = open(S + 'build101.sh').read()
s = s.replace('main101.js', 'main102.js').replace('bundle101.js', 'bundle102.js').replace('ep101.html', 'ep102.html').replace('Episode 101 - Leviticus 11', 'Episode 102 - Leviticus 12').replace('Episode 101', 'Episode 102')
assert not any(x in s for x in ('main101', 'bundle101', 'ep101', 'Episode 101', 'Leviticus 11')), [l for l in s.split('\n') if '101' in l]
open(S + 'build102.sh', 'w').write(s); os.chmod(S + 'build102.sh', 0o755)
print('ok')
