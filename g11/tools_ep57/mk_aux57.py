#!/usr/bin/env python3
# Derives the Exodus 7 reflection, question card, subtitle drawer, build script and debug scripts from the Ep56 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect56.js').read()
L = s.split('\n')
hdr = [
 "// Episode 57, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Pharaoh saw a staff swallow staffs, and a river turn to blood.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Then he turned and went back into his house, unmoved.\"); the person lifts their head into soft golden light (h3, \"A closed heart can see a sign and still look away. We do it too.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, soften one thing you know you should change.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Pharaoh.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W57) from the Ep31 timings onto the Ep57 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep56 time -> Ep31 set time (h1 61.8->61.4, h2 69.0->66.9, h3 74.2->72.4, h4 79.6->79.0, question 85->86.1); IW56 is the inverse", "// Ep57 time -> Ep31 set time (h1 61.8->61.4, h2 67.2->66.9, h3 72.4->72.4, h4 79.0->79.0, question 85.3->86.1); IW57 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [69.0, 66.9], [74.2, 72.4], [79.6, 79.0], [85, 86.1], [90, 91.1]];", "const WP = [[60, 60], [61.8, 61.4], [67.2, 66.9], [72.4, 72.4], [79.0, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('W56', 'W57')   # also turns IW56 into IW57
assert 'W56' not in s and 'Ep56' not in s, [l[:80] for l in s.split('\n') if 'W56' in l or 'Ep56' in l]
open(S + 'src/reflect57.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end56.js').read()
s = rep(s, "// Episode 56 final card (question: Which promise of God is hardest to hear?)", "// Episode 57 final card (question: What truth are you tempted to ignore?)")
old = """  cineTitle(cx, t, ['WHICH PROMISE'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['OF GOD'], 85.8, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO HEAR?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT TRUTH'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['TEMPTED'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO IGNORE?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end57.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs56.js').read()
s = s.replace("subs56.json", "subs57.json").replace("Episode 56", "Episode 57")
open(S + 'src/subs57.js', 'w').write(s)
if not os.path.exists(S + 'src/subs57.json'):
    open(S + 'src/subs57.json', 'w').write('[]')

# ---- build script
s = open(S + 'build56.sh').read()
s = s.replace('main56.js', 'main57.js').replace('bundle56.js', 'bundle57.js').replace('ep56.html', 'ep57.html').replace('Episode 56 - Exodus 6', 'Episode 57 - Exodus 7').replace('Episode 56', 'Episode 57')
open(S + 'build57.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep57_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '56.py').read()
    s = s.replace('ep56', 'ep57').replace('main56', 'main57')
    open(S + n + '57.py', 'w').write(s)
print('ok')
