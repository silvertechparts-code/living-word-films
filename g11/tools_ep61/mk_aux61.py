#!/usr/bin/env python3
# Derives the Exodus 11 reflection, question card, subtitle drawer, build script and debug scripts from the Ep60 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect60.js').read()
L = s.split('\n')
hdr = [
 "// Episode 61, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses left Pharaoh in hot anger. The text does not hide it.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"He was angry, and he still stayed on God's road.\"); the person lifts their head into soft golden light (h3, \"We get angry too, at unfairness, at people who will not listen.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Let it push you toward what is right, not away from God.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W61) from the Ep31 timings onto the Ep61 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep60 time -> Ep31 set time (h1 61.8->61.4, h2 67.8->66.9, h3 73.6->72.4, h4 78.4->79.0, question 85.3->86.1); IW60 is the inverse", "// Ep61 time -> Ep31 set time (h1 61.8->61.4, h2 67.6->66.9, h3 72.9->72.4, h4 78.4->79.0, question 85.3->86.1); IW61 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [67.8, 66.9], [73.6, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [67.6, 66.9], [72.9, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W60', 'W61')
assert 'W60' not in s and 'Ep60' not in s, [l[:80] for l in s.split('\n') if 'W60' in l or 'Ep60' in l]
open(S + 'src/reflect61.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end60.js').read()
s = rep(s, "// Episode 60 final card (question: What are you holding back from God?)", "// Episode 61 final card (question: What do you do with your anger?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['HOLDING BACK'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['FROM'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['GOD?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['DO WITH'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['YOUR'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['ANGER?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 60' not in s
open(S + 'src/end61.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs60.js').read()
s = s.replace("subs60.json", "subs61.json").replace("Episode 60", "Episode 61")
open(S + 'src/subs61.js', 'w').write(s)
if not os.path.exists(S + 'src/subs61.json'):
    open(S + 'src/subs61.json', 'w').write('[]')

# ---- build script
s = open(S + 'build60.sh').read()
s = s.replace('main60.js', 'main61.js').replace('bundle60.js', 'bundle61.js').replace('ep60.html', 'ep61.html').replace('Episode 60 - Exodus 10', 'Episode 61 - Exodus 11').replace('Episode 60', 'Episode 61')
open(S + 'build61.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep61_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '60.py').read()
    s = s.replace('ep60', 'ep61').replace('main60', 'main61')
    open(S + n + '61.py', 'w').write(s)
print('ok')
