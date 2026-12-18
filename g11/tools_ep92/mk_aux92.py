#!/usr/bin/env python3
# Derives the Leviticus 2 reflection, question card, subtitle drawer and build script from the Ep91 files (src/subs91.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep92')
from data92 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep92 narration: h1 62.5, h2 69.36, h3 73.27, h4 80.53, question 85.4)
s = open(S + 'src/reflect91.js').read()
L = s.split('\n')
hdr = [
 "// Episode 92, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God asked for bread and oil, the ordinary food of a working family.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"He receives what our hands have made.\"); the person lifts their head into soft golden light (h3, \"Maybe your work feels too small to matter: the dishes, the spreadsheet, the late shift.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Offer it to him today, and it becomes a gift.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W92) from the Ep31 timings onto the Ep92 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep91 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep92 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 73.2->72.4 (the head lifts), 80.6->79.4 (the open hands at \"offer it\"), 85.4->84.9; the slope is 1.05 up to h3, .95 after it and 1.15 at the end); IW92 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [74.0, 72.4], [80.4, 79.4], [85.4, 84.9], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [73.2, 72.4], [80.6, 79.4], [85.4, 84.9], [90, 89.9]];")
s = s.replace('IW91', 'IW92').replace('W91', 'W92')
bad = [l[:90] for l in s.split('\n') if 'W91' in l or 'Ep91' in l or 'Episode 91' in l]; assert not bad, bad
open(S + 'src/reflect92.js', 'w').write(s)

# ---- question card (the question: What ordinary work can you offer today?  words: what 85.40, ordinary 85.76, work 86.34, can 86.62, you 86.76, offer 86.98, today 87.28-87.69)
s = open(S + 'src/end91.js').read()
s = rep(s, "// Episode 91 final card (question: What are you holding back from God?)", "// Episode 92 final card (question: What ordinary work can you offer today?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['HOLDING BACK'], 85.75, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['FROM GOD?'], 86.47, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ORDINARY'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['WORK CAN YOU'], 86.34, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['OFFER TODAY?'], 86.98, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 91' not in s
open(S + 'src/end92.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs91.js').read()
s = s.replace("subs91.json", "subs92.json").replace("Episode 91", "Episode 92")
assert not any(x in s for x in ('subs91', 'Episode 91')), [l for l in s.split('\n') if 'subs91' in l]
open(S + 'src/subs92.js', 'w').write(s)
if not os.path.exists(S + 'src/subs92.json'):
    open(S + 'src/subs92.json', 'w').write('[]')

# ---- build script
s = open(S + 'build91.sh').read()
s = s.replace('main91.js', 'main92.js').replace('bundle91.js', 'bundle92.js').replace('ep91.html', 'ep92.html').replace('Episode 91 - Leviticus 1', 'Episode 92 - Leviticus 2').replace('Episode 91', 'Episode 92')
assert not any(x in s for x in ('main91', 'bundle91', 'ep91', 'Episode 91', 'Leviticus 1')), [l for l in s.split('\n') if '91' in l]
open(S + 'build92.sh', 'w').write(s); os.chmod(S + 'build92.sh', 0o755)
print('ok')
