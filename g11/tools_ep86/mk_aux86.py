#!/usr/bin/env python3
# Derives the Exodus 36 reflection, question card, subtitle drawer, build script and debug scripts from the Ep85 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep86')
from data86 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep86 narration: h1 62.4, h2 68.4, h3 75.4, h4 79.5, question 85.4)
s = open(S + 'src/reflect85.js').read()
L = s.split('\n')
hdr = [
 "// Episode 86, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses had to tell the people to stop giving. There was already more than enough.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Maybe today's pressure, from ads and screens and comparison, says you never have enough.\"); the person lifts their head into soft golden light (h3, \"Here, God's people stopped, because they had enough.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Give freely, and when you have enough, thank God.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W86) from the Ep31 timings onto the Ep86 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep85 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.6->66.4, h3 72.6->72.4, h4 81.0->80.0, question 85.4->86.1); IW85 is the inverse", "// Ep86 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 68.4->66.4, h3 75.4->72.4, h4 79.5->80.0, question 85.4->86.1); IW86 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.6, 66.4], [72.6, 72.4], [81.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [68.4, 66.4], [75.4, 72.4], [79.5, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW85', 'IW86').replace('W85', 'W86')
bad = [l[:90] for l in s.split('\n') if 'W85' in l or 'Ep85' in l or 'Episode 85' in l]; assert not bad, bad
open(S + 'src/reflect86.js', 'w').write(s)

# ---- question card (the question: What would enough look like for you?  words: what 85.40, would 85.59, enough 85.75-86.08, look 86.08, like 86.31, for 86.50, you 86.67-87.05)
s = open(S + 'src/end85.js').read()
s = rep(s, "// Episode 85 final card (question: What can you willingly give this week?)", "// Episode 86 final card (question: What would enough look like for you?)")
old = """  cineTitle(cx, t, ['WHAT CAN YOU'], 85.4, 89.9, { ...q, size: 104, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILLINGLY'], 85.8, 89.9, { ...q, size: 124, y: 520, color: P.cream });
  cineTitle(cx, t, ['GIVE THIS'], 86.41, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['WEEK?'], 86.93, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT WOULD'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['ENOUGH'], 85.75, 89.9, { ...q, size: 124, y: 520, color: P.cream });
  cineTitle(cx, t, ['LOOK LIKE'], 86.08, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['FOR YOU?'], 86.5, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 85' not in s
open(S + 'src/end86.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs85.js').read()
s = s.replace("subs85.json", "subs86.json").replace("Episode 85", "Episode 86")
assert not any(x in s for x in ('subs85', 'Episode 85', 'Ep85')), [l for l in s.split('\n') if 'subs85' in l]
open(S + 'src/subs86.js', 'w').write(s)
if not os.path.exists(S + 'src/subs86.json'):
    open(S + 'src/subs86.json', 'w').write('[]')

# ---- build script
s = open(S + 'build85.sh').read()
s = s.replace('main85.js', 'main86.js').replace('bundle85.js', 'bundle86.js').replace('ep85.html', 'ep86.html').replace('Episode 85 - Exodus 35', 'Episode 86 - Exodus 36').replace('Episode 85', 'Episode 86')
assert not any(x in s for x in ('main85', 'bundle85', 'ep85', 'Episode 85', 'Exodus 35')), [l for l in s.split('\n') if '85' in l]
open(S + 'build86.sh', 'w').write(s); os.chmod(S + 'build86.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep86_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '85.py').read()
    s = s.replace('ep85', 'ep86').replace('main85', 'main86')
    assert not any(x in s for x in ('ep85', 'main85')), [l for l in s.split('\n') if '85' in l]
    open(S + n + '86.py', 'w').write(s)
print('ok')
