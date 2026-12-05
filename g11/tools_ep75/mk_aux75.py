#!/usr/bin/env python3
# Derives the Exodus 25 reflection, question card, subtitle drawer, build script and debug scripts from the Ep74 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep75')
from data75 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep75 narration: h1 63.3, h2 70.2, h3 74.4, h4 81.0, question 85.3)
s = open(S + 'src/reflect74.js').read()
L = s.split('\n')
hdr = [
 "// Episode 75, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Before God asked for any gold, he said why: so that I may dwell in their midst.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Not far above them, but among them.\"); the person lifts their head into soft golden light (h3, \"Maybe God feels far away today. The tent was built so that he could be near.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Make room for him today.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W75) from the Ep31 timings onto the Ep75 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep74 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.4->66.4, h3 74.6->72.4, h4 80.8->80.0, question 85.3->86.1); IW74 is the inverse", "// Ep75 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.2->66.4, h3 74.4->72.4, h4 81.0->80.0, question 85.3->86.1); IW75 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [70.4, 66.4], [74.6, 72.4], [80.8, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [70.2, 66.4], [74.4, 72.4], [81.0, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW74', 'IW75').replace('W74', 'W75')
bad = [l[:90] for l in s.split('\n') if 'W74' in l or 'Ep74' in l or 'Episode 74' in l]; assert not bad, bad
open(S + 'src/reflect75.js', 'w').write(s)

# ---- question card (four short lines: the whole question stays on screen to the end; the words follow the narration: where will you / make / room for / God today)
s = open(S + 'src/end74.js').read()
s = rep(s, "// Episode 74 final card (question: What promise do you need to keep?)", "// Episode 75 final card (question: Where will you make room for God today?)")
old = """  cineTitle(cx, t, ['WHAT PROMISE'], 85.4, 89.9, { ...q, size: 96, y: 420, color: P.cream });
  cineTitle(cx, t, ['DO YOU NEED'], 86.0, 89.9, { ...q, size: 96, y: 545, color: P.cream });
  cineTitle(cx, t, ['TO KEEP?'], 86.5, 89.9, { ...q, size: 108, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE WILL'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU MAKE'], 85.7, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['ROOM FOR'], 86.0, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['GOD TODAY?'], 86.4, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 74' not in s
open(S + 'src/end75.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs74.js').read()
s = s.replace("subs74.json", "subs75.json").replace("Episode 74", "Episode 75")
assert '74' not in s, [l for l in s.split('\n') if '74' in l]
open(S + 'src/subs75.js', 'w').write(s)
if not os.path.exists(S + 'src/subs75.json'):
    open(S + 'src/subs75.json', 'w').write('[]')

# ---- build script
s = open(S + 'build74.sh').read()
s = s.replace('main74.js', 'main75.js').replace('bundle74.js', 'bundle75.js').replace('ep74.html', 'ep75.html').replace('Episode 74 - Exodus 24', 'Episode 75 - Exodus 25').replace('Episode 74', 'Episode 75')
assert not any(x in s for x in ('main74', 'bundle74', 'ep74', 'Episode 74', 'Exodus 24')), [l for l in s.split('\n') if '74' in l]
open(S + 'build75.sh', 'w').write(s); os.chmod(S + 'build75.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep75_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '74.py').read()
    s = s.replace('ep74', 'ep75').replace('main74', 'main75')
    assert '74' not in s, [l for l in s.split('\n') if '74' in l]
    open(S + n + '75.py', 'w').write(s)
print('ok')
