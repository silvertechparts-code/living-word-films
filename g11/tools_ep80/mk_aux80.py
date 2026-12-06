#!/usr/bin/env python3
# Derives the Exodus 30 reflection, question card, subtitle drawer, build script and debug scripts from the Ep79 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep80')
from data80 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep80 narration: h1 62.4, h2 67.6, h3 71.2, h4 78.0, question 85.4)
s = open(S + 'src/reflect79.js').read()
L = s.split('\n')
hdr = [
 "// Episode 80, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"In God's count, the rich paid no more, and the poor no less.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Rich and poor stood at the same line.\"); the person lifts their head into soft golden light (h3, \"Maybe you feel like you have less to give: less money, less talent, less time.\");",
 "// they open their hands and take one step out along the lit road (h4, \"God does not weigh you against anyone. You count.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W80) from the Ep31 timings onto the Ep80 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep79 time -> Ep31 set time (start 62.1->60.0, h1 63.2->61.2, h2 68.9->66.4, h3 72.9->72.4, h4 80.5->80.0, question 85.3->86.1); IW79 is the inverse", "// Ep80 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.6->66.4, h3 71.2->72.4, h4 78.0->80.0, question 85.4->86.1); IW80 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.2, 61.2], [68.9, 66.4], [72.9, 72.4], [80.5, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.6, 66.4], [71.2, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = rep(s, "export const RT = { t0: 62.1, end: 85 };", "export const RT = { t0: 61.2, end: 85 };")
s = s.replace('IW79', 'IW80').replace('W79', 'W80')
bad = [l[:90] for l in s.split('\n') if 'W79' in l or 'Ep79' in l or 'Episode 79' in l]; assert not bad, bad
open(S + 'src/reflect80.js', 'w').write(s)

# ---- question card (the question: Do you really believe you count to God?  words: do 85.40, you 85.47, really 85.61, believe 86.04, you 86.52, count 86.65, to 86.94, god 87.01)
s = open(S + 'src/end79.js').read()
s = rep(s, "// Episode 79 final card (question: When will you set aside time for God?)", "// Episode 80 final card (question: Do you really believe you count to God?)")
old = """  cineTitle(cx, t, ['WHEN WILL YOU'], 85.35, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['SET ASIDE'], 85.88, 89.9, { ...q, size: 104, y: 520, color: P.cream });
  cineTitle(cx, t, ['TIME'], 86.33, 89.9, { ...q, size: 112, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR GOD?'], 86.72, 89.9, { ...q, size: 112, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['DO YOU REALLY'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['BELIEVE YOU'], 85.98, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['COUNT'], 86.58, 89.9, { ...q, size: 124, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO GOD?'], 86.88, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 79' not in s
open(S + 'src/end80.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs79.js').read()
s = s.replace("subs79.json", "subs80.json").replace("Episode 79", "Episode 80")
assert not any(x in s for x in ('subs79', 'Episode 79', 'Ep79')), [l for l in s.split('\n') if 'subs79' in l]
open(S + 'src/subs80.js', 'w').write(s)
if not os.path.exists(S + 'src/subs80.json'):
    open(S + 'src/subs80.json', 'w').write('[]')

# ---- build script
s = open(S + 'build79.sh').read()
s = s.replace('main79.js', 'main80.js').replace('bundle79.js', 'bundle80.js').replace('ep79.html', 'ep80.html').replace('Episode 79 - Exodus 29', 'Episode 80 - Exodus 30').replace('Episode 79', 'Episode 80')
assert not any(x in s for x in ('main79', 'bundle79', 'ep79', 'Episode 79', 'Exodus 29')), [l for l in s.split('\n') if '79' in l]
open(S + 'build80.sh', 'w').write(s); os.chmod(S + 'build80.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep80_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '79.py').read()
    s = s.replace('ep79', 'ep80').replace('main79', 'main80')
    assert not any(x in s for x in ('ep79', 'main79')), [l for l in s.split('\n') if '79' in l]
    open(S + n + '80.py', 'w').write(s)
print('ok')
