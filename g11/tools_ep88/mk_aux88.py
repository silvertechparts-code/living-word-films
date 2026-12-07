#!/usr/bin/env python3
# Derives the Exodus 38 reflection, question card, subtitle drawer, build script and debug scripts from the Ep87 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep88')
from data88 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep88 narration: h1 62.5, h2 68.0, h3 72.6, h4 79.8, question 85.4)
s = open(S + 'src/reflect87.js').read()
L = s.split('\n')
hdr = [
 "// Episode 88, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The basin was made from the mirrors of women who served at the tent.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"A personal thing, now part of where the priests washed.\"); the person lifts their head into soft golden light (h3, \"Maybe your time, your talent, your favorite thing could become part of something bigger.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Give it, and see what God makes.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W88) from the Ep31 timings onto the Ep88 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep87 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.4->66.4, h3 72.9->72.4, h4 78.1->80.0, question 85.4->86.1); IW87 is the inverse", "// Ep88 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h2 68.0->66.4, h3 72.6->72.4, h4 79.8->80.0, question 85.4->86.1); IW88 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.4, 66.4], [72.9, 72.4], [78.1, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [68.0, 66.4], [72.6, 72.4], [79.8, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW87', 'IW88').replace('W87', 'W88')
bad = [l[:90] for l in s.split('\n') if 'W87' in l or 'Ep87' in l or 'Episode 87' in l]; assert not bad, bad
open(S + 'src/reflect88.js', 'w').write(s)

# ---- question card (the question: What personal thing could you offer to God?  words: what 85.40, personal 85.61, thing 86.10, could 86.48, you 86.66, offer 86.80, to 87.14, God 87.25-87.80)
s = open(S + 'src/end87.js').read()
s = rep(s, "// Episode 87 final card (question: What small task will you do well today?)", "// Episode 88 final card (question: What personal thing could you offer to God?)")
old = """  cineTitle(cx, t, ['WHAT SMALL TASK'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['WILL YOU DO'], 86.48, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['WELL TODAY?'], 86.88, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT PERSONAL'], 85.4, 89.9, { ...q, size: 104, y: 400, color: P.cream });
  cineTitle(cx, t, ['THING COULD'], 86.1, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['YOU OFFER'], 86.66, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 87.14, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 87' not in s
open(S + 'src/end88.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs87.js').read()
s = s.replace("subs87.json", "subs88.json").replace("Episode 87", "Episode 88")
assert not any(x in s for x in ('subs87', 'Episode 87', 'Ep87')), [l for l in s.split('\n') if 'subs87' in l]
# NOTE: src/subs88.js was patched by hand afterwards (a single word wider than 860 px is drawn at about 50.5 px; subWidths reports w as drawn and raw at 52 px)
open(S + 'src/subs88.js', 'w').write(s)
if not os.path.exists(S + 'src/subs88.json'):
    open(S + 'src/subs88.json', 'w').write('[]')

# ---- build script
s = open(S + 'build87.sh').read()
s = s.replace('main87.js', 'main88.js').replace('bundle87.js', 'bundle88.js').replace('ep87.html', 'ep88.html').replace('Episode 87 - Exodus 37', 'Episode 88 - Exodus 38').replace('Episode 87', 'Episode 88')
assert not any(x in s for x in ('main87', 'bundle87', 'ep87', 'Episode 87', 'Exodus 37')), [l for l in s.split('\n') if '87' in l]
open(S + 'build88.sh', 'w').write(s); os.chmod(S + 'build88.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep88_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '87.py').read()
    s = s.replace('ep87', 'ep88').replace('main87', 'main88')
    assert not any(x in s for x in ('ep87', 'main87')), [l for l in s.split('\n') if '87' in l]
    open(S + n + '88.py', 'w').write(s)
print('ok')
