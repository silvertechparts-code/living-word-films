#!/usr/bin/env python3
# Derives the Exodus 12 reflection, question card, subtitle drawer, build script and debug scripts from the Ep61 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect61.js').read()
L = s.split('\n')
hdr = [
 "// Episode 62, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Israel could not see the morning yet.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"They marked their doors, dressed for the road, and trusted a word they could not test.\"); the person lifts their head into soft golden light (h3, \"You may be waiting too, on an answer, a result, or a way forward.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Do what is yours to do, and stay ready.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W62) from the Ep31 timings onto the Ep62 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep61 time -> Ep31 set time (h1 61.8->61.4, h2 67.6->66.9, h3 72.9->72.4, h4 78.4->79.0, question 85.3->86.1); IW61 is the inverse", "// Ep62 time -> Ep31 set time (h1 61.8->61.4, h2 66.8->66.9, h3 72.9->72.4, h4 78.4->79.0, question 85.3->86.1); IW62 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [67.6, 66.9], [72.9, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [66.8, 66.9], [72.9, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W61', 'W62')
assert 'W61' not in s and 'Ep61' not in s, [l[:80] for l in s.split('\n') if 'W61' in l or 'Ep61' in l]
open(S + 'src/reflect62.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end61.js').read()
s = rep(s, "// Episode 61 final card (question: What do you do with your anger?)", "// Episode 62 final card (question: What are you waiting on God for?)")
old = """  cineTitle(cx, t, ['WHAT DO YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['DO WITH'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['YOUR'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['ANGER?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['WAITING ON'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 61' not in s
open(S + 'src/end62.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs61.js').read()
s = s.replace("subs61.json", "subs62.json").replace("Episode 61", "Episode 62")
open(S + 'src/subs62.js', 'w').write(s)
if not os.path.exists(S + 'src/subs62.json'):
    open(S + 'src/subs62.json', 'w').write('[]')

# ---- build script
s = open(S + 'build61.sh').read()
s = s.replace('main61.js', 'main62.js').replace('bundle61.js', 'bundle62.js').replace('ep61.html', 'ep62.html').replace('Episode 61 - Exodus 11', 'Episode 62 - Exodus 12').replace('Episode 61', 'Episode 62')
open(S + 'build62.sh', 'w').write(s); os.chmod(S + 'build62.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep62_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '61.py').read()
    s = s.replace('ep61', 'ep62').replace('main61', 'main62')
    open(S + n + '62.py', 'w').write(s)
print('ok')
