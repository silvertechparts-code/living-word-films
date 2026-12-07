#!/usr/bin/env python3
# Derives the Exodus 31 reflection, question card, subtitle drawer, build script and debug scripts from the Ep80 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep81')
from data81 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep81 narration: h1 62.4, h2 67.0, h3 71.5, h4 79.0, question 85.4)
s = open(S + 'src/reflect80.js').read()
L = s.split('\n')
hdr = [
 "// Episode 81, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God called a craftsman by name and filled him with skill.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Not a prophet or a priest. A maker of things.\"); the person lifts their head into soft golden light (h3, \"Your gift may look ordinary: cooking, fixing, teaching, drawing, coding, caring for someone.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Use it well, and rest too. The same God gave both.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W81) from the Ep31 timings onto the Ep81 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep80 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.6->66.4, h3 71.2->72.4, h4 78.0->80.0, question 85.4->86.1); IW80 is the inverse", "// Ep81 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.0->66.4, h3 71.5->72.4, h4 79.0->80.0, question 85.4->86.1); IW81 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.6, 66.4], [71.2, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.0, 66.4], [71.5, 72.4], [79.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW80', 'IW81').replace('W80', 'W81')
bad = [l[:90] for l in s.split('\n') if 'W80' in l or 'Ep80' in l or 'Episode 80' in l]; assert not bad, bad
open(S + 'src/reflect81.js', 'w').write(s)

# ---- question card (the question: What gift has God given you to use?  words: what 85.40, gift 85.60, has 85.95, god 86.13, given 86.57, you 86.84, to 86.95, use 87.05-87.66)
s = open(S + 'src/end80.js').read()
s = rep(s, "// Episode 80 final card (question: Do you really believe you count to God?)", "// Episode 81 final card (question: What gift has God given you to use?)")
old = """  cineTitle(cx, t, ['DO YOU REALLY'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['BELIEVE YOU'], 85.98, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['COUNT'], 86.58, 89.9, { ...q, size: 124, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO GOD?'], 86.88, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT GIFT'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['HAS GOD'], 85.98, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GIVEN YOU'], 86.55, 89.9, { ...q, size: 112, y: 650, color: P.cream });
  cineTitle(cx, t, ['TO USE?'], 87.0, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 80' not in s
open(S + 'src/end81.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs80.js').read()
s = s.replace("subs80.json", "subs81.json").replace("Episode 80", "Episode 81")
assert not any(x in s for x in ('subs80', 'Episode 80', 'Ep80')), [l for l in s.split('\n') if 'subs80' in l]
open(S + 'src/subs81.js', 'w').write(s)
if not os.path.exists(S + 'src/subs81.json'):
    open(S + 'src/subs81.json', 'w').write('[]')

# ---- build script
s = open(S + 'build80.sh').read()
s = s.replace('main80.js', 'main81.js').replace('bundle80.js', 'bundle81.js').replace('ep80.html', 'ep81.html').replace('Episode 80 - Exodus 30', 'Episode 81 - Exodus 31').replace('Episode 80', 'Episode 81')
assert not any(x in s for x in ('main80', 'bundle80', 'ep80', 'Episode 80', 'Exodus 30')), [l for l in s.split('\n') if '80' in l]
open(S + 'build81.sh', 'w').write(s); os.chmod(S + 'build81.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep81_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '80.py').read()
    s = s.replace('ep80', 'ep81').replace('main80', 'main81')
    assert not any(x in s for x in ('ep80', 'main80')), [l for l in s.split('\n') if '80' in l]
    open(S + n + '81.py', 'w').write(s)
print('ok')
