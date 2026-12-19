#!/usr/bin/env python3
# Derives the Leviticus 15 reflection, question card, subtitle drawer and build script from the Ep104 files (src/subs104.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep105')
from data105 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the warp table (the Ep105 narration: h1 62.0, h2 69.5, h3 74.3, h4 78.6, question 85.4)
s = open(S + 'src/reflect104.js').read()
L = s.split('\n')
hdr = [
 "// Episode 105, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Nothing here says anyone did wrong. These laws covered natural conditions of the body.\"; h2, \"The reason given: God lived in the midst of his people.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you are embarrassed by your body or illness.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"God did not turn from his people.\");",
 "// at \"Bring him your whole life\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W105) from the Ep31 timings onto the Ep105 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep104 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep105 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 78.1->72.4 (the head lifts before \"God did not turn from his people\"), 80.5->79.4 (the open hands just before \"Bring him your whole life\"), 85.4->84.4); IW105 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [78.1, 72.4], [80.5, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW104', 'IW105').replace('W104', 'W105')
bad = [l[:90] for l in s.split('\n') if '104' in l]; assert not bad, bad
open(S + 'src/reflect105.js', 'w').write(s)

# ---- question card (the question: What are you afraid to bring to God?  words: what 85.40, are 85.60, you 85.72, afraid 85.92, to 86.40, bring 86.54, to 86.80, god 86.94)
s = open(S + 'src/end104.js').read()
s = rep(s, "// Episode 104 final card (question: Who could you welcome back today?)", "// Episode 105 final card (question: What are you afraid to bring to God?)")
old = """  cineTitle(cx, t, ['WHO COULD YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['WELCOME BACK'], 85.9, 89.9, { ...q, size: 108, y: 580, color: P.cream });
  cineTitle(cx, t, ['TODAY?'], 86.64, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['AFRAID TO'], 85.92, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['BRING TO GOD?'], 86.54, 89.9, { ...q, size: 100, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 104' not in s
open(S + 'src/end105.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs104.js').read()
s = s.replace("subs104.json", "subs105.json").replace("Episode 104", "Episode 105")
assert not any(x in s for x in ('subs104', 'Episode 104')), [l for l in s.split('\n') if 'subs104' in l]
open(S + 'src/subs105.js', 'w').write(s)
if not os.path.exists(S + 'src/subs105.json'):
    open(S + 'src/subs105.json', 'w').write('[]')

# ---- build script
s = open(S + 'build104.sh').read()
s = s.replace('main104.js', 'main105.js').replace('bundle104.js', 'bundle105.js').replace('ep104.html', 'ep105.html').replace('Episode 104 - Leviticus 14', 'Episode 105 - Leviticus 15').replace('Episode 104', 'Episode 105')
assert not any(x in s for x in ('main104', 'bundle104', 'ep104', 'Episode 104', 'Leviticus 14')), [l for l in s.split('\n') if '104' in l]
open(S + 'build105.sh', 'w').write(s); os.chmod(S + 'build105.sh', 0o755)
print('ok')
