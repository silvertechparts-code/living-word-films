#!/usr/bin/env python3
# Derives the Exodus 13 reflection, question card, subtitle drawer, build script and debug scripts from the Ep62 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, the same warp table (the Ep63 narration is placed at the same times as Ep62: h1 61.8, h2 66.8, h3 72.9, h4 78.4, i 85.3)
s = open(S + 'src/reflect62.js').read()
L = s.split('\n')
hdr = [
 "// Episode 63, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God did not take Israel the short way, but the longer road.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"The text says war might have made them turn back.\"); the person lifts their head into soft golden light (h3, \"Maybe your road is longer than you planned.\");",
 "// they open their hands and take one step out along the lit road (h4, \"A longer road is not a lost road. The LORD went before them, day and night.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W63) from the Ep31 timings onto the Ep63 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W62', 'W63').replace('Ep62 time', 'Ep63 time')
assert 'W62' not in s and 'Ep62' not in s, [l[:80] for l in s.split('\n') if 'W62' in l or 'Ep62' in l]
open(S + 'src/reflect63.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end62.js').read()
s = rep(s, "// Episode 62 final card (question: What are you waiting on God for?)", "// Episode 63 final card (question: What longer road are you walking right now?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['WAITING ON'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT LONGER'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ROAD ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['WALKING'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 62' not in s
open(S + 'src/end63.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs62.js').read()
s = s.replace("subs62.json", "subs63.json").replace("Episode 62", "Episode 63")
open(S + 'src/subs63.js', 'w').write(s)
if not os.path.exists(S + 'src/subs63.json'):
    open(S + 'src/subs63.json', 'w').write('[]')

# ---- build script
s = open(S + 'build62.sh').read()
s = s.replace('main62.js', 'main63.js').replace('bundle62.js', 'bundle63.js').replace('ep62.html', 'ep63.html').replace('Episode 62 - Exodus 12', 'Episode 63 - Exodus 13').replace('Episode 62', 'Episode 63')
open(S + 'build63.sh', 'w').write(s); os.chmod(S + 'build63.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep63_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '62.py').read()
    s = s.replace('ep62', 'ep63').replace('main62', 'main63')
    open(S + n + '63.py', 'w').write(s)
print('ok')
