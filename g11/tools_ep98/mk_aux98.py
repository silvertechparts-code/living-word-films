#!/usr/bin/env python3
# Derives the Leviticus 8 reflection, question card, subtitle drawer and build script from the Ep97 files (src/subs97.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep98')
from data98 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep98 narration: h1 62.5, h2 67.4, h3 72.2, h4 80.5, question 85.4)
s = open(S + 'src/reflect97.js').read()
L = s.split('\n')
hdr = [
 "// Episode 98, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Before Aaron served, he was washed, clothed and anointed.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"God does not only call people. He prepares them.\"; h3, \"Maybe you feel unready for what is in front of you: a role, a child, a job.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"Ask him to prepare you, then take the next step.\" they open their hands and take one step out along the lit road (h4). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W98) from the Ep31 timings onto the Ep98 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep97 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep98 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.0->72.4 (the head lifts as the thought ends), 80.5->79.4 (the open hands at \"Ask him to prepare you\"), 85.4->84.4); IW98 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [78.9, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [78.0, 72.4], [80.5, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW97', 'IW98').replace('W97', 'W98')
bad = [l[:90] for l in s.split('\n') if 'W97' in l or 'Ep97' in l or 'Episode 97' in l]; assert not bad, bad
open(S + 'src/reflect98.js', 'w').write(s)

# ---- question card (the question: What is God preparing you for?  words: what 85.40, is 85.62, god 85.84, preparing 86.30, you 86.82, for 87.04)
s = open(S + 'src/end97.js').read()
s = rep(s, "// Episode 97 final card (question: Who do you need to thank today?)", "// Episode 98 final card (question: What is God preparing you for?)")
old = """  cineTitle(cx, t, ['WHO DO YOU'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO THANK'], 85.84, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.5, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT IS GOD'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['PREPARING'], 86.3, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['YOU FOR?'], 86.82, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 97' not in s
open(S + 'src/end98.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs97.js').read()
s = s.replace("subs97.json", "subs98.json").replace("Episode 97", "Episode 98")
assert not any(x in s for x in ('subs97', 'Episode 97')), [l for l in s.split('\n') if 'subs97' in l]
open(S + 'src/subs98.js', 'w').write(s)
if not os.path.exists(S + 'src/subs98.json'):
    open(S + 'src/subs98.json', 'w').write('[]')

# ---- build script
s = open(S + 'build97.sh').read()
s = s.replace('main97.js', 'main98.js').replace('bundle97.js', 'bundle98.js').replace('ep97.html', 'ep98.html').replace('Episode 97 - Leviticus 7', 'Episode 98 - Leviticus 8').replace('Episode 97', 'Episode 98')
assert not any(x in s for x in ('main97', 'bundle97', 'ep97', 'Episode 97', 'Leviticus 7')), [l for l in s.split('\n') if '97' in l]
open(S + 'build98.sh', 'w').write(s); os.chmod(S + 'build98.sh', 0o755)
print('ok')
