#!/usr/bin/env python3
# Derives the Exodus 33 reflection, question card, subtitle drawer, build script and debug scripts from the Ep82 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep83')
from data83 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep83 narration: h1 62.4, h2 67.2, h3 72.4, h4 78.0, question 85.4)
s = open(S + 'src/reflect82.js').read()
L = s.split('\n')
hdr = [
 "// Episode 83, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses did not ask for the land. He asked for God to go with them.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Without God's presence, even the promised land was not worth entering.\"); the person lifts their head into soft golden light (h3, \"We often pray for outcomes. Moses prayed for God himself.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Ask for his presence first. He has promised rest.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W83) from the Ep31 timings onto the Ep83 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep82 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.0->66.4, h3 71.5->72.4, h4 78.0->80.0, question 85.4->86.1); IW82 is the inverse", "// Ep83 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.2->66.4, h3 72.4->72.4, h4 78.0->80.0, question 85.4->86.1); IW83 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.0, 66.4], [71.5, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.2, 66.4], [72.4, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW82', 'IW83').replace('W82', 'W83')
bad = [l[:90] for l in s.split('\n') if 'W82' in l or 'Ep82' in l or 'Episode 82' in l]; assert not bad, bad
open(S + 'src/reflect83.js', 'w').write(s)

# ---- question card (the question: What are you asking God for most?  words: what 85.40, you 85.58, asking 85.77, god 86.29, for 86.63, most 86.77-87.29)
s = open(S + 'src/end82.js').read()
s = rep(s, "// Episode 82 final card (question: What do you trust when God is silent?)", "// Episode 83 final card (question: What are you asking God for most?)")
old = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['TRUST WHEN'], 85.78, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD IS'], 86.38, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['SILENT?'], 86.8, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU ASKING'], 85.58, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD FOR'], 86.29, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['MOST?'], 86.77, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 82' not in s
open(S + 'src/end83.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs82.js').read()
s = s.replace("subs82.json", "subs83.json").replace("Episode 82", "Episode 83")
assert not any(x in s for x in ('subs82', 'Episode 82', 'Ep82')), [l for l in s.split('\n') if 'subs82' in l]
open(S + 'src/subs83.js', 'w').write(s)
if not os.path.exists(S + 'src/subs83.json'):
    open(S + 'src/subs83.json', 'w').write('[]')

# ---- build script
s = open(S + 'build82.sh').read()
s = s.replace('main82.js', 'main83.js').replace('bundle82.js', 'bundle83.js').replace('ep82.html', 'ep83.html').replace('Episode 82 - Exodus 32', 'Episode 83 - Exodus 33').replace('Episode 82', 'Episode 83')
assert not any(x in s for x in ('main82', 'bundle82', 'ep82', 'Episode 82', 'Exodus 32')), [l for l in s.split('\n') if '82' in l]
open(S + 'build83.sh', 'w').write(s); os.chmod(S + 'build83.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep83_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '82.py').read()
    s = s.replace('ep82', 'ep83').replace('main82', 'main83')
    assert not any(x in s for x in ('ep82', 'main82')), [l for l in s.split('\n') if '82' in l]
    open(S + n + '83.py', 'w').write(s)
print('ok')
