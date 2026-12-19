#!/usr/bin/env python3
# Derives the Leviticus 21 reflection, question card, subtitle drawer and build script from the Ep110 files (src/subs110.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep111')
from data111 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep111 narration: h1 62.0, h2 68.0, h3 74.0, h4 80.0, question 85.2)
s = open(S + 'src/reflect110.js').read()
L = s.split('\n')
hdr = [
 "// Episode 111, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Those who served at God's altar were held to a higher standard.\"; h2, \"It was never for show: they carried the people's gifts to God.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you serve others, as a parent, a teacher or a volunteer.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"Serve with care. God himself makes you holy for it.\");",
 "// at \"makes you holy for it\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W111) from the Ep31 timings onto the Ep111 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep110 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep111 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 78.8->72.4 (the head lifts before \"Serve with care\"), 82.6->79.4 (the open hands at \"makes you holy\"), 85.2->84.4); IW111 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [78.8, 72.4], [82.6, 79.4], [85.2, 84.4], [90, 89.9]];")
s = s.replace('IW110', 'IW111').replace('W110', 'W111')
bad = [l[:90] for l in s.split('\n') if '110' in l]; assert not bad, bad
open(S + 'src/reflect111.js', 'w').write(s)

# ---- question card (the question: Whom has God asked you to serve?  words: whom 85.20, has 85.42, god 85.66, asked 86.20, you 86.44, to 86.58, serve 86.70)
s = open(S + 'src/end110.js').read()
s = rep(s, "// Episode 110 final card (question: What shows that you belong to God?)", "// Episode 111 final card (question: Whom has God asked you to serve?)")
old = """  cineTitle(cx, t, ['WHAT SHOWS'], 85.2, 89.9, { ...q, size: 116, y: 430, color: P.cream });
  cineTitle(cx, t, ['THAT YOU BELONG'], 85.95, 89.9, { ...q, size: 84, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 86.7, 89.9, { ...q, size: 140, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHOM HAS'], 85.2, 89.9, { ...q, size: 120, y: 430, color: P.cream });
  cineTitle(cx, t, ['GOD ASKED YOU'], 85.66, 89.9, { ...q, size: 96, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO SERVE?'], 86.55, 89.9, { ...q, size: 140, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 110' not in s
open(S + 'src/end111.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs110.js').read()
s = s.replace("subs110.json", "subs111.json").replace("Episode 110", "Episode 111")
assert not any(x in s for x in ('subs110', 'Episode 110')), [l for l in s.split('\n') if 'subs110' in l]
open(S + 'src/subs111.js', 'w').write(s)
if not os.path.exists(S + 'src/subs111.json'):
    open(S + 'src/subs111.json', 'w').write('[]')

# ---- build script
s = open(S + 'build110.sh').read()
s = s.replace('main110.js', 'main111.js').replace('bundle110.js', 'bundle111.js').replace('ep110.html', 'ep111.html').replace('Episode 110 - Leviticus 20', 'Episode 111 - Leviticus 21').replace('Episode 110', 'Episode 111')
assert not any(x in s for x in ('main110', 'bundle110', 'ep110', 'Episode 110', 'Leviticus 20')), [l for l in s.split('\n') if '110' in l]
open(S + 'build111.sh', 'w').write(s); os.chmod(S + 'build111.sh', 0o755)
print('ok')
