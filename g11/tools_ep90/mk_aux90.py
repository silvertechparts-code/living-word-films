#!/usr/bin/env python3
# Derives the Exodus 40 reflection, question card, subtitle drawer, build script and debug scripts from the Ep89 files (src/subs89.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep90')
from data90 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the same warp table (the Ep90 narration: h1 62.5, h2 68.2, h3 72.6, h4 77.9, question 85.4, the same anchors as Ep89)
s = open(S + 'src/reflect89.js').read()
L = s.split('\n')
hdr = [
 "// Episode 90, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"They set everything in place, as commanded. Then the glory came.\");",
 "// the road quietly begins to glow while the person stays still (the end of h1 and h2, \"They did not make the glory. They made a place for it.\"); the person lifts their head into soft golden light (h3, \"Maybe all you can do is prepare: show up, set things in order.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Then wait for the cloud, and move when it moves.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W90) from the Ep31 timings onto the Ep90 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep89 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep90 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 72.6->72.4, question 85.4->86.1; between them the slope is 1.11 and 1.07, as in the previous episode); IW90 is the inverse")
s = s.replace('IW89', 'IW90').replace('W89', 'W90')
bad = [l[:90] for l in s.split('\n') if 'W89' in l or 'Ep89' in l or 'Episode 89' in l]; assert not bad, bad
open(S + 'src/reflect90.js', 'w').write(s)

# ---- question card (the question: What place are you making ready for God?  words: what 85.40, place 85.61, are 86.05, you 86.20, making 86.45, ready 86.84, for 87.06, god 87.23-87.81)
s = open(S + 'src/end89.js').read()
s = rep(s, "// Episode 89 final card (question: Whose good work will you bless today?)", "// Episode 90 final card (question: What place are you making ready for God?)")
old = """  cineTitle(cx, t, ['WHOSE GOOD WORK'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['WILL YOU'], 86.13, 89.9, { ...q, size: 124, y: 580, color: P.cream });
  cineTitle(cx, t, ['BLESS TODAY?'], 86.44, 89.9, { ...q, size: 118, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT PLACE'], 85.4, 89.9, { ...q, size: 112, y: 430, color: P.cream });
  cineTitle(cx, t, ['ARE YOU MAKING'], 86.05, 89.9, { ...q, size: 92, y: 580, color: P.cream });
  cineTitle(cx, t, ['READY FOR GOD?'], 86.84, 89.9, { ...q, size: 92, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 89' not in s
open(S + 'src/end90.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs89.js').read()
s = s.replace("subs89.json", "subs90.json").replace("Episode 89", "Episode 90")
assert not any(x in s for x in ('subs89', 'Episode 89')), [l for l in s.split('\n') if 'subs89' in l]
open(S + 'src/subs90.js', 'w').write(s)
if not os.path.exists(S + 'src/subs90.json'):
    open(S + 'src/subs90.json', 'w').write('[]')

# ---- build script
s = open(S + 'build89.sh').read()
s = s.replace('main89.js', 'main90.js').replace('bundle89.js', 'bundle90.js').replace('ep89.html', 'ep90.html').replace('Episode 89 - Exodus 39', 'Episode 90 - Exodus 40').replace('Episode 89', 'Episode 90')
assert not any(x in s for x in ('main89', 'bundle89', 'ep89', 'Episode 89', 'Exodus 39')), [l for l in s.split('\n') if '89' in l]
open(S + 'build90.sh', 'w').write(s); os.chmod(S + 'build90.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep90_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '89.py').read()
    s = s.replace('ep89', 'ep90').replace('main89', 'main90')
    assert not any(x in s for x in ('ep89', 'main89')), [l for l in s.split('\n') if '89' in l]
    open(S + n + '90.py', 'w').write(s)
print('ok')
