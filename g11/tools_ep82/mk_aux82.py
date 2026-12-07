#!/usr/bin/env python3
# Derives the Exodus 32 reflection, question card, subtitle drawer, build script and debug scripts from the Ep81 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep82')
from data82 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep82 narration: h1 62.4, h2 67.0, h3 71.5, h4 78.0, question 85.4)
s = open(S + 'src/reflect81.js').read()
L = s.split('\n')
hdr = [
 "// Episode 82, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses was gone forty days, and the people could not wait.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"When God feels silent, we make something we can see.\"); the person lifts their head into soft golden light (h3, \"Maybe it is money, attention, or a person we ask to save us.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Bring the waiting to God instead. Moses did, and God listened.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W82) from the Ep31 timings onto the Ep82 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep81 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.0->66.4, h3 71.5->72.4, h4 79.0->80.0, question 85.4->86.1); IW81 is the inverse", "// Ep82 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.0->66.4, h3 71.5->72.4, h4 78.0->80.0, question 85.4->86.1); IW82 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.0, 66.4], [71.5, 72.4], [79.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.0, 66.4], [71.5, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW81', 'IW82').replace('W81', 'W82')
bad = [l[:90] for l in s.split('\n') if 'W81' in l or 'Ep81' in l or 'Episode 81' in l]; assert not bad, bad
open(S + 'src/reflect82.js', 'w').write(s)

# ---- question card (the question: What do you trust when God is silent?  words: what 85.40, do 85.53, you 85.59, trust 85.74, when 86.17, god 86.38, is 86.70, silent 86.80-87.31)
s = open(S + 'src/end81.js').read()
s = rep(s, "// Episode 81 final card (question: What gift has God given you to use?)", "// Episode 82 final card (question: What do you trust when God is silent?)")
old = """  cineTitle(cx, t, ['WHAT GIFT'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['HAS GOD'], 85.98, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GIVEN YOU'], 86.55, 89.9, { ...q, size: 112, y: 650, color: P.cream });
  cineTitle(cx, t, ['TO USE?'], 87.0, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['TRUST WHEN'], 85.78, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD IS'], 86.38, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['SILENT?'], 86.8, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 81' not in s
open(S + 'src/end82.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs81.js').read()
s = s.replace("subs81.json", "subs82.json").replace("Episode 81", "Episode 82")
assert not any(x in s for x in ('subs81', 'Episode 81', 'Ep81')), [l for l in s.split('\n') if 'subs81' in l]
open(S + 'src/subs82.js', 'w').write(s)
if not os.path.exists(S + 'src/subs82.json'):
    open(S + 'src/subs82.json', 'w').write('[]')

# ---- build script
s = open(S + 'build81.sh').read()
s = s.replace('main81.js', 'main82.js').replace('bundle81.js', 'bundle82.js').replace('ep81.html', 'ep82.html').replace('Episode 81 - Exodus 31', 'Episode 82 - Exodus 32').replace('Episode 81', 'Episode 82')
assert not any(x in s for x in ('main81', 'bundle81', 'ep81', 'Episode 81', 'Exodus 31')), [l for l in s.split('\n') if '81' in l]
open(S + 'build82.sh', 'w').write(s); os.chmod(S + 'build82.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep82_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '81.py').read()
    s = s.replace('ep81', 'ep82').replace('main81', 'main82')
    assert not any(x in s for x in ('ep81', 'main81')), [l for l in s.split('\n') if '81' in l]
    open(S + n + '82.py', 'w').write(s)
print('ok')
