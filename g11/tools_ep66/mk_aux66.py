#!/usr/bin/env python3
# Derives the Exodus 16 reflection, question card, subtitle drawer, build script and debug scripts from the Ep65 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, a new warp table (the Ep66 narration: h1 61.8, h2 67.4, h3 72.2, h4 78.3, i 85.3)
s = open(S + 'src/reflect65.js').read()
L = s.split('\n')
hdr = [
 "// Episode 66, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Each morning Israel gathered only what they needed, and it was enough.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"God was teaching them to trust him one day at a time.\"); the person lifts their head into soft golden light (h3, \"Maybe you are worrying about next month, next year, everything at once.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Ask for today's bread, and trust him with tomorrow.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W66) from the Ep31 timings onto the Ep66 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep65 time -> Ep31 set time (h1 61.8->61.4, h2 66.6->66.9, h3 72.4->72.4, h4 78.2->79.0, question 85.3->86.1); IW65 is the inverse", "// Ep66 time -> Ep31 set time (h1 61.8->61.4, h2 67.4->66.9, h3 72.2->72.4, h4 78.3->79.0, question 85.3->86.1); IW66 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [66.6, 66.9], [72.4, 72.4], [78.2, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [67.4, 66.9], [72.2, 72.4], [78.3, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW65', 'IW66').replace('W65', 'W66')
bad = [l[:90] for l in s.split('\n') if 'W65' in l or 'Ep65' in l]; assert not bad, bad
open(S + 'src/reflect66.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end65.js').read()
s = rep(s, "// Episode 65 final card (question: Where do you take your bitter water?)", "// Episode 66 final card (question: What tomorrow worry will you hand to God?)")
old = """  cineTitle(cx, t, ['WHERE DO YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['TAKE YOUR'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['BITTER'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WATER?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT TOMORROW'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['WORRY WILL YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['HAND'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO GOD?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 65' not in s
open(S + 'src/end66.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs65.js').read()
s = s.replace("subs65.json", "subs66.json").replace("Episode 65", "Episode 66")
open(S + 'src/subs66.js', 'w').write(s)
if not os.path.exists(S + 'src/subs66.json'):
    open(S + 'src/subs66.json', 'w').write('[]')

# ---- build script
s = open(S + 'build65.sh').read()
s = s.replace('main65.js', 'main66.js').replace('bundle65.js', 'bundle66.js').replace('ep65.html', 'ep66.html').replace('Episode 65 - Exodus 15', 'Episode 66 - Exodus 16').replace('Episode 65', 'Episode 66')
open(S + 'build66.sh', 'w').write(s); os.chmod(S + 'build66.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep66_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '65.py').read()
    s = s.replace('ep65', 'ep66').replace('main65', 'main66')
    open(S + n + '66.py', 'w').write(s)
print('ok')
