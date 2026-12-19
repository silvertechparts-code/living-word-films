#!/usr/bin/env python3
# Derives the Leviticus 17 reflection, question card, subtitle drawer and build script from the Ep106 files (src/subs106.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep107')
from data107 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep107 narration: h1 62.0, h2 67.4, h3 73.6, h4 81.3, question 85.4)
s = open(S + 'src/reflect106.js').read()
L = s.split('\n')
hdr = [
 "// Episode 107, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God teaches that life is his gift, and blood is its sign.\"; h2, \"A people who handled blood with reverence learned to respect life itself.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe we treat life cheaply: our health, a stranger's pain, the creatures we depend on.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"Treat every life as God's gift today.\");",
 "// at \"as God's gift\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W107) from the Ep31 timings onto the Ep107 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep106 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep107 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 80.8->72.4 (the head lifts before \"Treat every life\"), 82.4->79.4 (the open hands at \"as God's gift\"), 85.4->84.4); IW107 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [80.8, 72.4], [82.4, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW106', 'IW107').replace('W106', 'W107')
bad = [l[:90] for l in s.split('\n') if '106' in l]; assert not bad, bad
open(S + 'src/reflect107.js', 'w').write(s)

# ---- question card (the question: How will you honor life today?  words: how 85.40, will 85.66, you 85.84, honor 86.00, life 86.32, today 86.60)
s = open(S + 'src/end106.js').read()
s = rep(s, "// Episode 106 final card (question: What guilt do you need to lay down?)", "// Episode 107 final card (question: How will you honor life today?)")
old = """  cineTitle(cx, t, ['WHAT GUILT'], 85.4, 89.9, { ...q, size: 112, y: 430, color: P.cream });
  cineTitle(cx, t, ['DO YOU NEED'], 86.06, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO LAY DOWN?'], 86.48, 89.9, { ...q, size: 104, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['HOW WILL YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['HONOR LIFE'], 86.0, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.6, 89.9, { ...q, size: 132, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 106' not in s
open(S + 'src/end107.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs106.js').read()
s = s.replace("subs106.json", "subs107.json").replace("Episode 106", "Episode 107")
assert not any(x in s for x in ('subs106', 'Episode 106')), [l for l in s.split('\n') if 'subs106' in l]
open(S + 'src/subs107.js', 'w').write(s)
if not os.path.exists(S + 'src/subs107.json'):
    open(S + 'src/subs107.json', 'w').write('[]')

# ---- build script
s = open(S + 'build106.sh').read()
s = s.replace('main106.js', 'main107.js').replace('bundle106.js', 'bundle107.js').replace('ep106.html', 'ep107.html').replace('Episode 106 - Leviticus 16', 'Episode 107 - Leviticus 17').replace('Episode 106', 'Episode 107')
assert not any(x in s for x in ('main106', 'bundle106', 'ep106', 'Episode 106', 'Leviticus 16')), [l for l in s.split('\n') if '106' in l]
open(S + 'build107.sh', 'w').write(s); os.chmod(S + 'build107.sh', 0o755)
print('ok')
