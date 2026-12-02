#!/usr/bin/env python3
# Derives the Exodus 8 reflection, question card, subtitle drawer, build script and debug scripts from the Ep57 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect57.js').read()
L = s.split('\n')
hdr = [
 "// Episode 58, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"When the frogs came, Pharaoh promised to free the people. When they left, he took it back.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"It is easy to promise God anything while it hurts.\"); the person lifts their head into soft golden light (h3, \"Think of a promise you made in a hard week.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Keep it today, now the pressure is off.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Pharaoh.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W58) from the Ep31 timings onto the Ep58 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep57 time -> Ep31 set time (h1 61.8->61.4, h2 67.2->66.9, h3 72.4->72.4, h4 79.0->79.0, question 85.3->86.1); IW57 is the inverse", "// Ep58 time -> Ep31 set time (h1 61.8->61.4, h2 68.2->66.9, h3 73.6->72.4, h4 78.6->79.0, question 85.3->86.1); IW58 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [67.2, 66.9], [72.4, 72.4], [79.0, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [68.2, 66.9], [73.6, 72.4], [78.6, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W57', 'W58')
assert 'W57' not in s and 'Ep57' not in s, [l[:80] for l in s.split('\n') if 'W57' in l or 'Ep57' in l]
open(S + 'src/reflect58.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end57.js').read()
s = rep(s, "// Episode 57 final card (question: What truth are you tempted to ignore?)", "// Episode 58 final card (question: What did you promise God when it hurt?)")
old = """  cineTitle(cx, t, ['WHAT TRUTH'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['TEMPTED'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO IGNORE?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DID YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['PROMISE GOD'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['WHEN IT'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['HURT?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end58.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs57.js').read()
s = s.replace("subs57.json", "subs58.json").replace("Episode 57", "Episode 58")
open(S + 'src/subs58.js', 'w').write(s)
if not os.path.exists(S + 'src/subs58.json'):
    open(S + 'src/subs58.json', 'w').write('[]')

# ---- build script
s = open(S + 'build57.sh').read()
s = s.replace('main57.js', 'main58.js').replace('bundle57.js', 'bundle58.js').replace('ep57.html', 'ep58.html').replace('Episode 57 - Exodus 7', 'Episode 58 - Exodus 8').replace('Episode 57', 'Episode 58')
open(S + 'build58.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep58_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '57.py').read()
    s = s.replace('ep57', 'ep58').replace('main57', 'main58')
    open(S + n + '58.py', 'w').write(s)
print('ok')
