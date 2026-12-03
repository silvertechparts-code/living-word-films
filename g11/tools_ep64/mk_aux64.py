#!/usr/bin/env python3
# Derives the Exodus 14 reflection, question card, subtitle drawer, build script and debug scripts from the Ep63 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, the same warp table re-timed to the Ep64 narration (h1 61.8, h2 66.6, h3 72.4, h4 78.2, i 85.3)
s = open(S + 'src/reflect63.js').read()
L = s.split('\n')
hdr = [
 "// Episode 64, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The sea was ahead, the army behind, and fear everywhere.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Do not be afraid. Stand firm. The LORD said: go forward.\"); the person lifts their head into soft golden light (h3, \"When fear corners you, bring it to God, then take the step he shows you.\");",
 "// they open their hands and take one step out along the lit road (h4, \"The sea that blocked Israel became their road.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W64) from the Ep31 timings onto the Ep64 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep63 time -> Ep31 set time (h1 61.8->61.4, h2 66.8->66.9, h3 72.9->72.4, h4 78.4->79.0, question 85.3->86.1); IW63 is the inverse", "// Ep64 time -> Ep31 set time (h1 61.8->61.4, h2 66.6->66.9, h3 72.4->72.4, h4 78.2->79.0, question 85.3->86.1); IW64 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [66.8, 66.9], [72.9, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [66.6, 66.9], [72.4, 72.4], [78.2, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W63', 'W64')
bad = [l[:90] for l in s.split('\n') if 'W63' in l or 'Ep63' in l]; assert not bad, bad
open(S + 'src/reflect64.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end63.js').read()
s = rep(s, "// Episode 63 final card (question: What longer road are you walking right now?)", "// Episode 64 final card (question: What sea are you afraid to cross?)")
old = """  cineTitle(cx, t, ['WHAT LONGER'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ROAD ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['WALKING'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT SEA'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['AFRAID'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO CROSS?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 63' not in s
open(S + 'src/end64.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs63.js').read()
s = s.replace("subs63.json", "subs64.json").replace("Episode 63", "Episode 64")
open(S + 'src/subs64.js', 'w').write(s)
if not os.path.exists(S + 'src/subs64.json'):
    open(S + 'src/subs64.json', 'w').write('[]')

# ---- build script
s = open(S + 'build63.sh').read()
s = s.replace('main63.js', 'main64.js').replace('bundle63.js', 'bundle64.js').replace('ep63.html', 'ep64.html').replace('Episode 63 - Exodus 13', 'Episode 64 - Exodus 14').replace('Episode 63', 'Episode 64')
open(S + 'build64.sh', 'w').write(s); os.chmod(S + 'build64.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep64_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '63.py').read()
    s = s.replace('ep63', 'ep64').replace('main63', 'main64')
    open(S + n + '64.py', 'w').write(s)
print('ok')
