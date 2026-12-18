#!/usr/bin/env python3
# Derives the Leviticus 9 reflection, question card, subtitle drawer and build script from the Ep98 files (src/subs98.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep99')
from data99 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep99 narration: h1 62.5, h2 69.6, h3 74.2, h4 81.4, question 85.4)
s = open(S + 'src/reflect98.js').read()
L = s.split('\n')
hdr = [
 "// Episode 99, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God did not stay far away. On that day his glory appeared to all the people.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"They had done what he commanded, and he came.\"; h3, \"Maybe you wonder whether he sees your small steps of faith, your quiet prayers.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"Keep showing up. He still comes near.\" they open their hands and take one step out along the lit road (h4). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W99) from the Ep31 timings onto the Ep99 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep98 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep99 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 79.0->72.4 (the head lifts as the thought ends), 81.4->79.4 (the open hands at \"Keep showing up\"), 85.4->84.4); IW99 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [78.0, 72.4], [80.5, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [79.0, 72.4], [81.4, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW98', 'IW99').replace('W98', 'W99')
bad = [l[:90] for l in s.split('\n') if 'W98' in l or 'Ep98' in l or 'Episode 98' in l]; assert not bad, bad
open(S + 'src/reflect99.js', 'w').write(s)

# ---- question card (the question: Where have you seen God this week?  words: where 85.40, have 85.56, you 85.70, seen 85.84, god 86.20, this 86.60, week 86.86)
s = open(S + 'src/end98.js').read()
s = rep(s, "// Episode 98 final card (question: What is God preparing you for?)", "// Episode 99 final card (question: Where have you seen God this week?)")
old = """  cineTitle(cx, t, ['WHAT IS GOD'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['PREPARING'], 86.3, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['YOU FOR?'], 86.82, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE HAVE'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['YOU SEEN GOD'], 85.84, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['THIS WEEK?'], 86.6, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 98' not in s
open(S + 'src/end99.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs98.js').read()
s = s.replace("subs98.json", "subs99.json").replace("Episode 98", "Episode 99")
assert not any(x in s for x in ('subs98', 'Episode 98')), [l for l in s.split('\n') if 'subs98' in l]
open(S + 'src/subs99.js', 'w').write(s)
if not os.path.exists(S + 'src/subs99.json'):
    open(S + 'src/subs99.json', 'w').write('[]')

# ---- build script
s = open(S + 'build98.sh').read()
s = s.replace('main98.js', 'main99.js').replace('bundle98.js', 'bundle99.js').replace('ep98.html', 'ep99.html').replace('Episode 98 - Leviticus 8', 'Episode 99 - Leviticus 9').replace('Episode 98', 'Episode 99')
assert not any(x in s for x in ('main98', 'bundle98', 'ep98', 'Episode 98', 'Leviticus 8')), [l for l in s.split('\n') if '98' in l]
open(S + 'build99.sh', 'w').write(s); os.chmod(S + 'build99.sh', 0o755)
print('ok')
