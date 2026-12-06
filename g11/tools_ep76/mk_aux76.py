#!/usr/bin/env python3
# Derives the Exodus 26 reflection, question card, subtitle drawer, build script and debug scripts from the Ep75 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep76 narration: h1 63.3, h2 68.3, h3 75.3, h4 81.0, question 85.3)
s = open(S + 'src/reflect75.js').read()
L = s.split('\n')
hdr = [
 "// Episode 76, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The tent had two rooms, and a veil between them.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"God was close enough to dwell among his people, and holy enough to deserve their reverence.\"); the person lifts their head into soft golden light (h3, \"Some days we forget how near he is. Other days, how holy.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Come near with trust, and with wonder.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W76) from the Ep31 timings onto the Ep76 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep75 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 70.2->66.4, h3 74.4->72.4, h4 81.0->80.0, question 85.3->86.1); IW75 is the inverse", "// Ep76 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 68.3->66.4, h3 75.3->72.4, h4 81.0->80.0, question 85.3->86.1); IW76 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [70.2, 66.4], [74.4, 72.4], [81.0, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [68.3, 66.4], [75.3, 72.4], [81.0, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW75', 'IW76').replace('W75', 'W76')
bad = [l[:90] for l in s.split('\n') if 'W75' in l or 'Ep75' in l or 'Episode 75' in l]; assert not bad, bad
open(S + 'src/reflect76.js', 'w').write(s)

# ---- question card (the question: When you pray, is it wonder or habit? The words follow the narration: when you / pray / is it wonder / or habit)
s = open(S + 'src/end75.js').read()
s = rep(s, "// Episode 75 final card (question: Where will you make room for God today?)", "// Episode 76 final card (question: When you pray, is it wonder or habit?)")
old = """  cineTitle(cx, t, ['WHERE WILL'], 85.4, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU MAKE'], 85.7, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['ROOM FOR'], 86.0, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['GOD TODAY?'], 86.4, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHEN YOU'], 85.35, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['PRAY,'], 85.5, 89.9, { ...q, size: 108, y: 520, color: P.cream });
  cineTitle(cx, t, ['IS IT WONDER'], 85.95, 89.9, { ...q, size: 96, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['OR HABIT?'], 86.65, 89.9, { ...q, size: 108, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 75' not in s
open(S + 'src/end76.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs75.js').read()
s = s.replace("subs75.json", "subs76.json").replace("Episode 75", "Episode 76")
assert not any(x in s for x in ('subs75', 'Episode 75', 'Ep75')), [l for l in s.split('\n') if 'subs75' in l]
open(S + 'src/subs76.js', 'w').write(s)
if not os.path.exists(S + 'src/subs76.json'):
    open(S + 'src/subs76.json', 'w').write('[]')

# ---- build script
s = open(S + 'build75.sh').read()
s = s.replace('main75.js', 'main76.js').replace('bundle75.js', 'bundle76.js').replace('ep75.html', 'ep76.html').replace('Episode 75 - Exodus 25', 'Episode 76 - Exodus 26').replace('Episode 75', 'Episode 76')
assert not any(x in s for x in ('main75', 'bundle75', 'ep75', 'Episode 75', 'Exodus 25')), [l for l in s.split('\n') if '75' in l]
open(S + 'build76.sh', 'w').write(s); os.chmod(S + 'build76.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep76_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '75.py').read()
    s = s.replace('ep75', 'ep76').replace('main75', 'main76')
    assert not any(x in s for x in ('ep75', 'main75')), [l for l in s.split('\n') if '75' in l]
    open(S + n + '76.py', 'w').write(s)
print('ok')
