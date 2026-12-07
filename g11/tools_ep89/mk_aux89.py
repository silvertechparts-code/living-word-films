#!/usr/bin/env python3
# Derives the Exodus 39 reflection, question card, subtitle drawer, build script and debug scripts from the Ep88 files (src/subs88.js carries the hand patch for a single word wider than 860 px).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep89')
from data89 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep89 narration: h1 62.5, h2 69.2, h3 72.6, h4 77.4, question 85.4). The warp is nearly linear (1.11 and 1.07): the person stands still while the road begins to glow at the end of h1, the head lifts into the light with "blessed" (75.2), the hands open with the last words of h4
s = open(S + 'src/reflect88.js').read()
L = s.split('\n')
hdr = [
 "// Episode 89, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Again and again the chapter says it: just as the LORD had commanded Moses.\");",
 "// the road quietly begins to glow while the person stays still (the end of h1 and h2, \"They did the work as it was given.\"); the person lifts their head into soft golden light (h3, \"Then Moses looked over all of it, and he blessed them.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Finish well, and bless the good work you see in other people.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W89) from the Ep31 timings onto the Ep89 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep88 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep89 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 72.6->72.4, question 85.4->86.1; between them the slope is 1.11 and 1.07); IW89 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [68.0, 66.4], [72.6, 72.4], [79.8, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [72.6, 72.4], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW88', 'IW89').replace('W88', 'W89')
bad = [l[:90] for l in s.split('\n') if 'W88' in l or 'Ep88' in l or 'Episode 88' in l]; assert not bad, bad
open(S + 'src/reflect89.js', 'w').write(s)

# ---- question card (the question: Whose good work will you bless today?  words: whose 85.40, good 85.60, work 85.79, will 86.13, you 86.25, bless 86.44, today 86.78-87.28)
s = open(S + 'src/end88.js').read()
s = rep(s, "// Episode 88 final card (question: What personal thing could you offer to God?)", "// Episode 89 final card (question: Whose good work will you bless today?)")
old = """  cineTitle(cx, t, ['WHAT PERSONAL'], 85.4, 89.9, { ...q, size: 104, y: 400, color: P.cream });
  cineTitle(cx, t, ['THING COULD'], 86.1, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['YOU OFFER'], 86.66, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 87.14, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHOSE GOOD WORK'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['WILL YOU'], 86.13, 89.9, { ...q, size: 124, y: 580, color: P.cream });
  cineTitle(cx, t, ['BLESS TODAY?'], 86.44, 89.9, { ...q, size: 118, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 88' not in s
open(S + 'src/end89.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs88.js').read()
s = s.replace("subs88.json", "subs89.json").replace("Episode 88", "Episode 89")
assert not any(x in s for x in ('subs88', 'Episode 88')), [l for l in s.split('\n') if 'subs88' in l]   # (the comment about the Ep88 word stays: it is where the patch came from)
open(S + 'src/subs89.js', 'w').write(s)
if not os.path.exists(S + 'src/subs89.json'):
    open(S + 'src/subs89.json', 'w').write('[]')

# ---- build script
s = open(S + 'build88.sh').read()
s = s.replace('main88.js', 'main89.js').replace('bundle88.js', 'bundle89.js').replace('ep88.html', 'ep89.html').replace('Episode 88 - Exodus 38', 'Episode 89 - Exodus 39').replace('Episode 88', 'Episode 89')
assert not any(x in s for x in ('main88', 'bundle88', 'ep88', 'Episode 88', 'Exodus 38')), [l for l in s.split('\n') if '88' in l]
open(S + 'build89.sh', 'w').write(s); os.chmod(S + 'build89.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep89_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '88.py').read()
    s = s.replace('ep88', 'ep89').replace('main88', 'main89')
    assert not any(x in s for x in ('ep88', 'main88')), [l for l in s.split('\n') if '88' in l]
    open(S + n + '89.py', 'w').write(s)
print('ok')
