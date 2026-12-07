#!/usr/bin/env python3
# Derives the Exodus 37 reflection, question card, subtitle drawer, build script and debug scripts from the Ep86 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep87')
from data87 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep87 narration: h1 62.4, h2 67.4, h3 72.9, h4 78.1, question 85.4)
s = open(S + 'src/reflect86.js').read()
L = s.split('\n')
hdr = [
 "// Episode 87, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Gold, wood, rings, poles: every piece was made by hand.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"The ark was built piece by piece, not in one flash of inspiration.\"); the person lifts their head into soft golden light (h3, \"Most good things are made that way: one careful task after another.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Do today's small piece well. It may belong to something holy.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W87) from the Ep31 timings onto the Ep87 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep86 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 68.4->66.4, h3 75.4->72.4, h4 79.5->80.0, question 85.4->86.1); IW86 is the inverse", "// Ep87 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.4->66.4, h3 72.9->72.4, h4 78.1->80.0, question 85.4->86.1); IW87 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [68.4, 66.4], [75.4, 72.4], [79.5, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.4, 66.4], [72.9, 72.4], [78.1, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW86', 'IW87').replace('W86', 'W87')
bad = [l[:90] for l in s.split('\n') if 'W86' in l or 'Ep86' in l or 'Episode 86' in l]; assert not bad, bad
open(S + 'src/reflect87.js', 'w').write(s)

# ---- question card (the question: What small task will you do well today?  words: what 85.40, small 85.58, task 85.97, will 86.48, you 86.60, do 86.71, well 86.88, today 87.10-87.61)
s = open(S + 'src/end86.js').read()
s = rep(s, "// Episode 86 final card (question: What would enough look like for you?)", "// Episode 87 final card (question: What small task will you do well today?)")
old = """  cineTitle(cx, t, ['WHAT WOULD'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['ENOUGH'], 85.75, 89.9, { ...q, size: 124, y: 520, color: P.cream });
  cineTitle(cx, t, ['LOOK LIKE'], 86.08, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['FOR YOU?'], 86.5, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT SMALL TASK'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['WILL YOU DO'], 86.48, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['WELL TODAY?'], 86.88, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 86' not in s
open(S + 'src/end87.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs86.js').read()
s = s.replace("subs86.json", "subs87.json").replace("Episode 86", "Episode 87")
assert not any(x in s for x in ('subs86', 'Episode 86', 'Ep86')), [l for l in s.split('\n') if 'subs86' in l]
open(S + 'src/subs87.js', 'w').write(s)
if not os.path.exists(S + 'src/subs87.json'):
    open(S + 'src/subs87.json', 'w').write('[]')

# ---- build script
s = open(S + 'build86.sh').read()
s = s.replace('main86.js', 'main87.js').replace('bundle86.js', 'bundle87.js').replace('ep86.html', 'ep87.html').replace('Episode 86 - Exodus 36', 'Episode 87 - Exodus 37').replace('Episode 86', 'Episode 87')
assert not any(x in s for x in ('main86', 'bundle86', 'ep86', 'Episode 86', 'Exodus 36')), [l for l in s.split('\n') if '86' in l]
open(S + 'build87.sh', 'w').write(s); os.chmod(S + 'build87.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep87_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '86.py').read()
    s = s.replace('ep86', 'ep87').replace('main86', 'main87')
    assert not any(x in s for x in ('ep86', 'main86')), [l for l in s.split('\n') if '86' in l]
    open(S + n + '87.py', 'w').write(s)
print('ok')
