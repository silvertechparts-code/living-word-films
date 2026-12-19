#!/usr/bin/env python3
# Derives the Leviticus 19 reflection, question card, subtitle drawer and build script from the Ep108 files (src/subs108.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep109')
from data109 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep109 narration: h1 62.0, h2 70.0, h3 74.7, h4 81.2, question 85.2)
s = open(S + 'src/reflect108.js').read()
L = s.split('\n')
hdr = [
 "// Episode 109, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Holiness here is a field's edge left for the poor, a worker paid on time, the truth told.\"; h2, \"And at the center: love your neighbor as yourself.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe holy sounds far away. It starts with the person beside you.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"Be fair, be honest, be kind.\");",
 "// at \"be kind\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W109) from the Ep31 timings onto the Ep109 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep108 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep109 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 79.9->72.4 (the head lifts before \"Be fair\"), 82.4->79.4 (the open hands at \"be kind\"), 85.2->84.4); IW109 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [79.9, 72.4], [82.4, 79.4], [85.2, 84.4], [90, 89.9]];")
s = s.replace('IW108', 'IW109').replace('W108', 'W109')
bad = [l[:90] for l in s.split('\n') if '108' in l]; assert not bad, bad
open(S + 'src/reflect109.js', 'w').write(s)

# ---- question card (the question: Which neighbor is hardest for you to love?  words: which 85.20, neighbor 85.52, is 85.94, hardest 86.12, for 86.68, you 86.84, to 87.00, love 87.14)
s = open(S + 'src/end108.js').read()
s = rep(s, "// Episode 108 final card (question: Who has God asked you to protect?)", "// Episode 109 final card (question: Which neighbor is hardest for you to love?)")
old = """  cineTitle(cx, t, ['WHO HAS GOD'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['ASKED YOU'], 86.2, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO PROTECT?'], 86.6, 89.9, { ...q, size: 112, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHICH NEIGHBOR'], 85.2, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.0, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO LOVE?'], 86.7, 89.9, { ...q, size: 132, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 108' not in s
open(S + 'src/end109.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs108.js').read()
s = s.replace("subs108.json", "subs109.json").replace("Episode 108", "Episode 109")
assert not any(x in s for x in ('subs108', 'Episode 108')), [l for l in s.split('\n') if 'subs108' in l]
open(S + 'src/subs109.js', 'w').write(s)
if not os.path.exists(S + 'src/subs109.json'):
    open(S + 'src/subs109.json', 'w').write('[]')

# ---- build script
s = open(S + 'build108.sh').read()
s = s.replace('main108.js', 'main109.js').replace('bundle108.js', 'bundle109.js').replace('ep108.html', 'ep109.html').replace('Episode 108 - Leviticus 18', 'Episode 109 - Leviticus 19').replace('Episode 108', 'Episode 109')
assert not any(x in s for x in ('main108', 'bundle108', 'ep108', 'Episode 108', 'Leviticus 18')), [l for l in s.split('\n') if '108' in l]
open(S + 'build109.sh', 'w').write(s); os.chmod(S + 'build109.sh', 0o755)
print('ok')
