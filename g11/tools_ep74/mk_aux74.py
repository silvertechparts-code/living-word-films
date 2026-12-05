#!/usr/bin/env python3
# Derives the Exodus 24 reflection, question card, subtitle drawer, build script and debug scripts from the Ep73 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep74 narration: h1 63.3, h2 70.4, h3 74.6, h4 80.8, question 85.3)
s = open(S + 'src/reflect73.js').read()
L = s.split('\n')
hdr = [
 "// Episode 74, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God did not only give Israel rules. He made a covenant, sealed with blood and a shared meal.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Israel answered: we will do everything.\"); the person lifts their head into soft golden light (h3, \"Promises are easy to say and hard to keep, in friendships and in faith.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Keep today's promise, and ask his help.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W74) from the Ep31 timings onto the Ep74 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep73 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.2->66.4, h3 74.4->72.4, h4 80.6->80.0, question 85.3->86.1); IW73 is the inverse", "// Ep74 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.4->66.4, h3 74.6->72.4, h4 80.8->80.0, question 85.3->86.1); IW74 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [70.2, 66.4], [74.4, 72.4], [80.6, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [70.4, 66.4], [74.6, 72.4], [80.8, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW73', 'IW74').replace('W73', 'W74')
bad = [l[:90] for l in s.split('\n') if 'W73' in l or 'Ep73' in l or 'Episode 73' in l]; assert not bad, bad
open(S + 'src/reflect74.js', 'w').write(s)

# ---- question card (three short lines: the whole question stays on screen to the end)
s = open(S + 'src/end73.js').read()
s = rep(s, "// Episode 73 final card (question: Where is the crowd pulling you right now?)", "// Episode 74 final card (question: What promise do you need to keep?)")
old = """  cineTitle(cx, t, ['WHERE IS'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['THE CROWD'], 85.68, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['PULLING YOU'], 86.2, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.7, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT PROMISE'], 85.4, 89.9, { ...q, size: 96, y: 420, color: P.cream });
  cineTitle(cx, t, ['DO YOU NEED'], 86.0, 89.9, { ...q, size: 96, y: 545, color: P.cream });
  cineTitle(cx, t, ['TO KEEP?'], 86.5, 89.9, { ...q, size: 108, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 73' not in s
open(S + 'src/end74.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs73.js').read()
s = s.replace("subs73.json", "subs74.json").replace("Episode 73", "Episode 74")
assert '73' not in s.replace('subs74', ''), [l for l in s.split('\n') if '73' in l]
open(S + 'src/subs74.js', 'w').write(s)
if not os.path.exists(S + 'src/subs74.json'):
    open(S + 'src/subs74.json', 'w').write('[]')

# ---- build script
s = open(S + 'build73.sh').read()
s = s.replace('main73.js', 'main74.js').replace('bundle73.js', 'bundle74.js').replace('ep73.html', 'ep74.html').replace('Episode 73 - Exodus 23', 'Episode 74 - Exodus 24').replace('Episode 73', 'Episode 74')
assert not any(x in s for x in ('main73', 'bundle73', 'ep73', 'Episode 73', 'Exodus 23')), [l for l in s.split('\n') if '73' in l]
open(S + 'build74.sh', 'w').write(s); os.chmod(S + 'build74.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep74_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '73.py').read()
    s = s.replace('ep73', 'ep74').replace('main73', 'main74')
    assert 'ep73' not in s and 'main73' not in s, [l for l in s.split('\n') if '73' in l]
    open(S + n + '74.py', 'w').write(s)
print('ok')
