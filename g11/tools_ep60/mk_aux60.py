#!/usr/bin/env python3
# Derives the Exodus 10 reflection, question card, subtitle drawer, build script and debug scripts from the Ep59 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect59.js').read()
L = s.split('\n')
hdr = [
 "// Episode 60, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Pharaoh would let some go: the men, not the children, the people, not the flocks.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Moses refused. All of us go, he said. Not a hoof stays behind.\"); the person lifts their head into soft golden light (h3, \"We offer God a corner of life, and keep the rest.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Bring all of it: family, work, plans.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Pharaoh.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W60) from the Ep31 timings onto the Ep60 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep59 time -> Ep31 set time (h1 61.8->61.4, h2 69.8->66.9, h3 74.0->72.4, h4 79.2->79.0, question 85.3->86.1); IW59 is the inverse", "// Ep60 time -> Ep31 set time (h1 61.8->61.4, h2 67.8->66.9, h3 73.6->72.4, h4 78.4->79.0, question 85.3->86.1); IW60 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [69.8, 66.9], [74.0, 72.4], [79.2, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [67.8, 66.9], [73.6, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W59', 'W60')
assert 'W59' not in s and 'Ep59' not in s, [l[:80] for l in s.split('\n') if 'W59' in l or 'Ep59' in l]
open(S + 'src/reflect60.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end59.js').read()
s = rep(s, "// Episode 59 final card (question: What warning have you been putting off?)", "// Episode 60 final card (question: What are you holding back from God?)")
old = """  cineTitle(cx, t, ['WHAT WARNING'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['HAVE YOU BEEN'], 85.8, 89.9, { ...q, size: 88, y: 520, color: P.cream });
  cineTitle(cx, t, ['PUTTING'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['OFF?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['HOLDING BACK'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['FROM'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['GOD?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert '59' not in s.replace('89.9', '').replace('85.', ''), [l[:80] for l in s.split('\n') if '59' in l]
open(S + 'src/end60.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs59.js').read()
s = s.replace("subs59.json", "subs60.json").replace("Episode 59", "Episode 60")
open(S + 'src/subs60.js', 'w').write(s)
if not os.path.exists(S + 'src/subs60.json'):
    open(S + 'src/subs60.json', 'w').write('[]')

# ---- build script
s = open(S + 'build59.sh').read()
s = s.replace('main59.js', 'main60.js').replace('bundle59.js', 'bundle60.js').replace('ep59.html', 'ep60.html').replace('Episode 59 - Exodus 9', 'Episode 60 - Exodus 10').replace('Episode 59', 'Episode 60')
open(S + 'build60.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep60_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '59.py').read()
    s = s.replace('ep59', 'ep60').replace('main59', 'main60')
    open(S + n + '60.py', 'w').write(s)
print('ok')
