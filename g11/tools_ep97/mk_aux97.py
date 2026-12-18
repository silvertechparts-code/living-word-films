#!/usr/bin/env python3
# Derives the Leviticus 7 reflection, question card, subtitle drawer and build script from the Ep96 files (src/subs96.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep97')
from data97 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep97 narration: h1 62.5, h2 67.4, h3 73.0, h4 82.0, question 85.4)
s = open(S + 'src/reflect96.js').read()
L = s.split('\n')
hdr = [
 "// Episode 97, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"A thank-you offering had to be eaten the same day.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Gratitude is meant to be spoken today, not stored.\"; h3, \"Maybe someone helped you this week, and you never told them. Maybe God did, and you never thanked him.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"Say it today, while it is fresh.\" they open their hands and take one step out along the lit road (h4). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W97) from the Ep31 timings onto the Ep97 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep96 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep97 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.9->72.4 (the head lifts as the thought ends), 82.0->79.4 (the open hands at \"Say it today\"), 85.4->84.4); IW97 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [78.6, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [78.9, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW96', 'IW97').replace('W96', 'W97')
bad = [l[:90] for l in s.split('\n') if 'W96' in l or 'Ep96' in l or 'Episode 96' in l]; assert not bad, bad
open(S + 'src/reflect97.js', 'w').write(s)

# ---- question card (the question: Who do you need to thank today?  words: who 85.40, do 85.56, you 85.68, need 85.84, to 86.06, thank 86.22, today 86.50)
s = open(S + 'src/end96.js').read()
s = rep(s, "// Episode 96 final card (question: What do you need to make right today?)", "// Episode 97 final card (question: Who do you need to thank today?)")
old = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO MAKE'], 85.86, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['RIGHT TODAY?'], 86.46, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO DO YOU'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO THANK'], 85.84, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.5, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 96' not in s
open(S + 'src/end97.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs96.js').read()
s = s.replace("subs96.json", "subs97.json").replace("Episode 96", "Episode 97")
assert not any(x in s for x in ('subs96', 'Episode 96')), [l for l in s.split('\n') if 'subs96' in l]
open(S + 'src/subs97.js', 'w').write(s)
if not os.path.exists(S + 'src/subs97.json'):
    open(S + 'src/subs97.json', 'w').write('[]')

# ---- build script
s = open(S + 'build96.sh').read()
s = s.replace('main96.js', 'main97.js').replace('bundle96.js', 'bundle97.js').replace('ep96.html', 'ep97.html').replace('Episode 96 - Leviticus 6', 'Episode 97 - Leviticus 7').replace('Episode 96', 'Episode 97')
assert not any(x in s for x in ('main96', 'bundle96', 'ep96', 'Episode 96', 'Leviticus 6')), [l for l in s.split('\n') if '96' in l]
open(S + 'build97.sh', 'w').write(s); os.chmod(S + 'build97.sh', 0o755)
print('ok')
