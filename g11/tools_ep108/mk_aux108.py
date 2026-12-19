#!/usr/bin/env python3
# Derives the Leviticus 18 reflection, question card, subtitle drawer and build script from the Ep107 files (src/subs107.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep108')
from data108 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep108 narration: h1 62.0, h2 69.4, h3 74.3, h4 80.0, question 85.4)
s = open(S + 'src/reflect107.js').read()
L = s.split('\n')
hdr = [
 "// Episode 108, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God set boundaries around the closest relationships: family, marriage, children.\"; h2, \"Boundaries are not there to limit love, but to protect it.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you are trying to guard your family in a world that makes it hard.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"Protect the people God has given you, with faithfulness.\");",
 "// at \"with faithfulness\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W108) from the Ep31 timings onto the Ep108 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep107 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep108 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 79.7->72.4 (the head lifts before \"Protect the people\"), 82.4->79.4 (the open hands at \"with faithfulness\"), 85.4->84.4); IW108 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [79.7, 72.4], [82.4, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW107', 'IW108').replace('W107', 'W108')
bad = [l[:90] for l in s.split('\n') if '107' in l]; assert not bad, bad
open(S + 'src/reflect108.js', 'w').write(s)

# ---- question card (the question: Who has God asked you to protect?  words: who 85.40, has 85.52, god 85.72, asked 86.26, you 86.50, to 86.62, protect 86.74)
s = open(S + 'src/end107.js').read()
s = rep(s, "// Episode 107 final card (question: How will you honor life today?)", "// Episode 108 final card (question: Who has God asked you to protect?)")
old = """  cineTitle(cx, t, ['HOW WILL YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['HONOR LIFE'], 86.0, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.6, 89.9, { ...q, size: 132, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO HAS GOD'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['ASKED YOU'], 86.2, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO PROTECT?'], 86.6, 89.9, { ...q, size: 112, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 107' not in s
open(S + 'src/end108.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs107.js').read()
s = s.replace("subs107.json", "subs108.json").replace("Episode 107", "Episode 108")
assert not any(x in s for x in ('subs107', 'Episode 107')), [l for l in s.split('\n') if 'subs107' in l]
open(S + 'src/subs108.js', 'w').write(s)
if not os.path.exists(S + 'src/subs108.json'):
    open(S + 'src/subs108.json', 'w').write('[]')

# ---- build script
s = open(S + 'build107.sh').read()
s = s.replace('main107.js', 'main108.js').replace('bundle107.js', 'bundle108.js').replace('ep107.html', 'ep108.html').replace('Episode 107 - Leviticus 17', 'Episode 108 - Leviticus 18').replace('Episode 107', 'Episode 108')
assert not any(x in s for x in ('main107', 'bundle107', 'ep107', 'Episode 107', 'Leviticus 17')), [l for l in s.split('\n') if '107' in l]
open(S + 'build108.sh', 'w').write(s); os.chmod(S + 'build108.sh', 0o755)
print('ok')
