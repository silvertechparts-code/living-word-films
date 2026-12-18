#!/usr/bin/env python3
# Derives the Leviticus 5 reflection, question card, subtitle drawer and build script from the Ep94 files (src/subs94.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep95')
from data95 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep95 narration: h1 62.5, h2 67.0, h3 73.6, h4 80.2, question 85.4)
s = open(S + 'src/reflect94.js').read()
L = s.split('\n')
hdr = [
 "// Episode 95, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God asked people to say what they had done.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"And he made forgiveness reachable: a lamb, two birds, or a handful of flour.\"; h3, \"Maybe something is still unsaid, because it feels too big or too shameful.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"He has made a way\" they open their hands and take one step out along the lit road (h4, \"Name it before God today. He has made a way.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W95) from the Ep31 timings onto the Ep95 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep94 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep95 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.0->72.4 (the head lifts as the thought ends), 82.0->79.4 (the open hands at \"he has made a way\"), 85.4->84.4); IW95 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [74.2, 72.4], [81.3, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [78.0, 72.4], [82.0, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW94', 'IW95').replace('W94', 'W95')
bad = [l[:90] for l in s.split('\n') if 'W94' in l or 'Ep94' in l or 'Episode 94' in l]; assert not bad, bad
open(S + 'src/reflect95.js', 'w').write(s)

# ---- question card (the question: What do you need to say to God?  words: what 85.40, do 85.58, you 85.64, need 85.80, to 86.00, say 86.12, to 86.36, god 86.52)
s = open(S + 'src/end94.js').read()
s = rep(s, "// Episode 94 final card (question: What mistake do you still carry?)", "// Episode 95 final card (question: What do you need to say to God?)")
old = """  cineTitle(cx, t, ['WHAT MISTAKE'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['DO YOU STILL'], 86.22, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['CARRY?'], 86.78, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED TO SAY'], 85.98, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 86.48, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 94' not in s
open(S + 'src/end95.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs94.js').read()
s = s.replace("subs94.json", "subs95.json").replace("Episode 94", "Episode 95")
assert not any(x in s for x in ('subs94', 'Episode 94')), [l for l in s.split('\n') if 'subs94' in l]
open(S + 'src/subs95.js', 'w').write(s)
if not os.path.exists(S + 'src/subs95.json'):
    open(S + 'src/subs95.json', 'w').write('[]')

# ---- build script
s = open(S + 'build94.sh').read()
s = s.replace('main94.js', 'main95.js').replace('bundle94.js', 'bundle95.js').replace('ep94.html', 'ep95.html').replace('Episode 94 - Leviticus 4', 'Episode 95 - Leviticus 5').replace('Episode 94', 'Episode 95')
assert not any(x in s for x in ('main94', 'bundle94', 'ep94', 'Episode 94', 'Leviticus 4')), [l for l in s.split('\n') if '94' in l]
open(S + 'build95.sh', 'w').write(s); os.chmod(S + 'build95.sh', 0o755)
print('ok')
