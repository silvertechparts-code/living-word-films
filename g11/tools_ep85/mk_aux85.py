#!/usr/bin/env python3
# Derives the Exodus 35 reflection, question card, subtitle drawer, build script and debug scripts from the Ep84 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep85')
from data85 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep85 narration: h1 62.4, h2 67.6, h3 72.6, h4 81.0, question 85.4)
s = open(S + 'src/reflect84.js').read()
L = s.split('\n')
hdr = [
 "// Episode 85, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Everyone brought something: gold, yarn, gems, skill, hands.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"No one was forced. They each gave as their hearts moved them.\"); the person lifts their head into soft golden light (h3, \"Maybe you think you have nothing the work of God needs. But the tent needed spinners as much as goldsmiths.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Give what you have, willingly.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W85) from the Ep31 timings onto the Ep85 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep84 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.4->66.4, h3 73.0->72.4, h4 78.0->80.0, question 85.4->86.1); IW84 is the inverse", "// Ep85 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.6->66.4, h3 72.6->72.4, h4 81.0->80.0, question 85.4->86.1); IW85 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.4, 66.4], [73.0, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.6, 66.4], [72.6, 72.4], [81.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW84', 'IW85').replace('W84', 'W85')
bad = [l[:90] for l in s.split('\n') if 'W84' in l or 'Ep84' in l or 'Episode 84' in l]; assert not bad, bad
open(S + 'src/reflect85.js', 'w').write(s)

# ---- question card (the question: What can you willingly give this week?  words: what 85.40, can 85.53, you 85.68, willingly 85.80-86.41, give 86.41, this 86.72, week 86.93-87.36)
s = open(S + 'src/end84.js').read()
s = rep(s, "// Episode 84 final card (question: What failure will you bring to his mercy?)", "// Episode 85 final card (question: What can you willingly give this week?)")
old = """  cineTitle(cx, t, ['WHAT FAILURE'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILL YOU BRING'], 86.15, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO HIS'], 86.79, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['MERCY?'], 87.04, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT CAN YOU'], 85.4, 89.9, { ...q, size: 104, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILLINGLY'], 85.8, 89.9, { ...q, size: 124, y: 520, color: P.cream });
  cineTitle(cx, t, ['GIVE THIS'], 86.41, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['WEEK?'], 86.93, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 84' not in s
open(S + 'src/end85.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs84.js').read()
s = s.replace("subs84.json", "subs85.json").replace("Episode 84", "Episode 85")
assert not any(x in s for x in ('subs84', 'Episode 84', 'Ep84')), [l for l in s.split('\n') if 'subs84' in l]
open(S + 'src/subs85.js', 'w').write(s)
if not os.path.exists(S + 'src/subs85.json'):
    open(S + 'src/subs85.json', 'w').write('[]')

# ---- build script
s = open(S + 'build84.sh').read()
s = s.replace('main84.js', 'main85.js').replace('bundle84.js', 'bundle85.js').replace('ep84.html', 'ep85.html').replace('Episode 84 - Exodus 34', 'Episode 85 - Exodus 35').replace('Episode 84', 'Episode 85')
assert not any(x in s for x in ('main84', 'bundle84', 'ep84', 'Episode 84', 'Exodus 34')), [l for l in s.split('\n') if '84' in l]
open(S + 'build85.sh', 'w').write(s); os.chmod(S + 'build85.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep85_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '84.py').read()
    s = s.replace('ep84', 'ep85').replace('main84', 'main85')
    assert not any(x in s for x in ('ep84', 'main84')), [l for l in s.split('\n') if '84' in l]
    open(S + n + '85.py', 'w').write(s)
print('ok')
