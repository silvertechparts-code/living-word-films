#!/usr/bin/env python3
# Derives the Exodus 29 reflection, question card, subtitle drawer, build script and debug scripts from the Ep78 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep79')
from data79 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep79 narration: h1 63.2, h2 68.9, h3 72.9, h4 80.5, question 85.3)
s = open(S + 'src/reflect78.js').read()
L = s.split('\n')
hdr = [
 "// Episode 79, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Twice a day, every day, Israel was told to come to the altar.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"And God promised: there I will meet you.\"); the person lifts their head into soft golden light (h3, \"Maybe prayer feels small and repetitive. But a steady rhythm is how a heart learns to listen.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Start small: one morning, and one evening.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W79) from the Ep31 timings onto the Ep79 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep78 time -> Ep31 set time (start 62.1->60.0, h1 63.2->61.2, h2 67.9->66.4, h3 73.7->72.4, h4 80.6->80.0, question 85.3->86.1); IW78 is the inverse", "// Ep79 time -> Ep31 set time (start 62.1->60.0, h1 63.2->61.2, h2 68.9->66.4, h3 72.9->72.4, h4 80.5->80.0, question 85.3->86.1); IW79 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.2, 61.2], [67.9, 66.4], [73.7, 72.4], [80.6, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.2, 61.2], [68.9, 66.4], [72.9, 72.4], [80.5, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW78', 'IW79').replace('W78', 'W79')
bad = [l[:90] for l in s.split('\n') if 'W78' in l or 'Ep78' in l or 'Episode 78' in l]; assert not bad, bad
open(S + 'src/reflect79.js', 'w').write(s)

# ---- question card (the question: When will you set aside time for God? The words follow the narration: when will you / set aside / time / for God)
s = open(S + 'src/end78.js').read()
s = rep(s, "// Episode 78 final card (question: Whose name will you carry to God today?)", "// Episode 79 final card (question: When will you set aside time for God?)")
old = """  cineTitle(cx, t, ['WHOSE NAME'], 85.35, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILL YOU CARRY'], 85.85, 89.9, { ...q, size: 90, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO GOD'], 86.45, 89.9, { ...q, size: 108, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.95, 89.9, { ...q, size: 112, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHEN WILL YOU'], 85.35, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['SET ASIDE'], 85.88, 89.9, { ...q, size: 104, y: 520, color: P.cream });
  cineTitle(cx, t, ['TIME'], 86.33, 89.9, { ...q, size: 112, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR GOD?'], 86.72, 89.9, { ...q, size: 112, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 78' not in s
open(S + 'src/end79.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs78.js').read()
s = s.replace("subs78.json", "subs79.json").replace("Episode 78", "Episode 79")
assert not any(x in s for x in ('subs78', 'Episode 78', 'Ep78')), [l for l in s.split('\n') if 'subs78' in l]
open(S + 'src/subs79.js', 'w').write(s)
if not os.path.exists(S + 'src/subs79.json'):
    open(S + 'src/subs79.json', 'w').write('[]')

# ---- build script
s = open(S + 'build78.sh').read()
s = s.replace('main78.js', 'main79.js').replace('bundle78.js', 'bundle79.js').replace('ep78.html', 'ep79.html').replace('Episode 78 - Exodus 28', 'Episode 79 - Exodus 29').replace('Episode 78', 'Episode 79')
assert not any(x in s for x in ('main78', 'bundle78', 'ep78', 'Episode 78', 'Exodus 28')), [l for l in s.split('\n') if '78' in l]
open(S + 'build79.sh', 'w').write(s); os.chmod(S + 'build79.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep79_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '78.py').read()
    s = s.replace('ep78', 'ep79').replace('main78', 'main79')
    assert not any(x in s for x in ('ep78', 'main78')), [l for l in s.split('\n') if '78' in l]
    open(S + n + '79.py', 'w').write(s)
print('ok')
