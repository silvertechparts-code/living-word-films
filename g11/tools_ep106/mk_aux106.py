#!/usr/bin/env python3
# Derives the Leviticus 16 reflection, question card, subtitle drawer and build script from the Ep105 files (src/subs105.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep106')
from data106 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the warp table (the Ep106 narration: h1 62.0, h2 69.0, h3 73.6, h4 78.4, question 85.4)
s = open(S + 'src/reflect105.js').read()
L = s.split('\n')
hdr = [
 "// Episode 106, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Once a year, the whole people stopped, humbled themselves and faced their sins together.\"; h2, \"Their sins were named, and then carried far away.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you carry old guilt that you keep dragging back with you.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"Bring it to God today\");",
 "// at \"and let it be carried away\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W106) from the Ep31 timings onto the Ep106 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep105 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep106 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 77.9->72.4 (the head lifts before \"Bring it to God today\"), 80.0->79.4 (the open hands just before \"and let it be carried away\"), 85.4->84.4); IW106 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [77.9, 72.4], [80.0, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW105', 'IW106').replace('W105', 'W106')
bad = [l[:90] for l in s.split('\n') if '105' in l]; assert not bad, bad
open(S + 'src/reflect106.js', 'w').write(s)

# ---- question card (the question: What guilt do you need to lay down?  words: what 85.40, guilt 85.74, do 86.06, you 86.18, need 86.30, to 86.48, lay 86.60, down 86.84)
s = open(S + 'src/end105.js').read()
s = rep(s, "// Episode 105 final card (question: What are you afraid to bring to God?)", "// Episode 106 final card (question: What guilt do you need to lay down?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['AFRAID TO'], 85.92, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['BRING TO GOD?'], 86.54, 89.9, { ...q, size: 100, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT GUILT'], 85.4, 89.9, { ...q, size: 112, y: 430, color: P.cream });
  cineTitle(cx, t, ['DO YOU NEED'], 86.06, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO LAY DOWN?'], 86.48, 89.9, { ...q, size: 104, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 105' not in s
open(S + 'src/end106.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs105.js').read()
s = s.replace("subs105.json", "subs106.json").replace("Episode 105", "Episode 106")
assert not any(x in s for x in ('subs105', 'Episode 105')), [l for l in s.split('\n') if 'subs105' in l]
open(S + 'src/subs106.js', 'w').write(s)
if not os.path.exists(S + 'src/subs106.json'):
    open(S + 'src/subs106.json', 'w').write('[]')

# ---- build script
s = open(S + 'build105.sh').read()
s = s.replace('main105.js', 'main106.js').replace('bundle105.js', 'bundle106.js').replace('ep105.html', 'ep106.html').replace('Episode 105 - Leviticus 15', 'Episode 106 - Leviticus 16').replace('Episode 105', 'Episode 106')
assert not any(x in s for x in ('main105', 'bundle105', 'ep105', 'Episode 105', 'Leviticus 15')), [l for l in s.split('\n') if '105' in l]
open(S + 'build106.sh', 'w').write(s); os.chmod(S + 'build106.sh', 0o755)
print('ok')
