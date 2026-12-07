#!/usr/bin/env python3
# Derives the Leviticus 1 reflection, question card, subtitle drawer, build script and debug scripts from the Ep90 files (src/subs90.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep91')
from data91 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep91 narration: h1 62.5, h2 67.6, h3 74.0, h4 78.5, question 85.4)
s = open(S + 'src/reflect90.js').read()
L = s.split('\n')
hdr = [
 "// Episode 91, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"The whole offering went up in smoke, all for God.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"A hand laid on its head: it was his own gift, and it was accepted.\"); the person lifts their head into soft golden light (h3, \"Maybe we give God what is left of our day.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Give him the first and the best, with an open hand.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W91) from the Ep31 timings onto the Ep91 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep90 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep91 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 74.0->72.4 (the head lifts), 80.4->79.4 (the open hands at \"open hand\"), 85.4->84.9; the slope is .97 up to h3 and 1.1 after it); IW91 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [72.6, 72.4], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [74.0, 72.4], [80.4, 79.4], [85.4, 84.9], [90, 89.9]];")
s = s.replace('IW90', 'IW91').replace('W90', 'W91')
bad = [l[:90] for l in s.split('\n') if 'W90' in l or 'Ep90' in l or 'Episode 90' in l]; assert not bad, bad
open(S + 'src/reflect91.js', 'w').write(s)

# ---- question card (the question: What are you holding back from God?  words: what 85.40, are 85.55, you 85.59, holding 85.75, back 86.19, from 86.47, god 86.69-87.1)
s = open(S + 'src/end90.js').read()
s = rep(s, "// Episode 90 final card (question: What place are you making ready for God?)", "// Episode 91 final card (question: What are you holding back from God?)")
old = """  cineTitle(cx, t, ['WHAT PLACE'], 85.4, 89.9, { ...q, size: 112, y: 430, color: P.cream });
  cineTitle(cx, t, ['ARE YOU MAKING'], 86.05, 89.9, { ...q, size: 92, y: 580, color: P.cream });
  cineTitle(cx, t, ['READY FOR GOD?'], 86.84, 89.9, { ...q, size: 92, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['HOLDING BACK'], 85.75, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['FROM GOD?'], 86.47, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 90' not in s
open(S + 'src/end91.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs90.js').read()
s = s.replace("subs90.json", "subs91.json").replace("Episode 90", "Episode 91")
assert not any(x in s for x in ('subs90', 'Episode 90')), [l for l in s.split('\n') if 'subs90' in l]
open(S + 'src/subs91.js', 'w').write(s)
if not os.path.exists(S + 'src/subs91.json'):
    open(S + 'src/subs91.json', 'w').write('[]')

# ---- build script
s = open(S + 'build90.sh').read()
s = s.replace('main90.js', 'main91.js').replace('bundle90.js', 'bundle91.js').replace('ep90.html', 'ep91.html').replace('Episode 90 - Exodus 40', 'Episode 91 - Leviticus 1').replace('Episode 90', 'Episode 91')
assert not any(x in s for x in ('main90', 'bundle90', 'ep90', 'Episode 90', 'Exodus 40')), [l for l in s.split('\n') if '90' in l]
open(S + 'build91.sh', 'w').write(s); os.chmod(S + 'build91.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep91_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '90.py').read()
    s = s.replace('ep90', 'ep91').replace('main90', 'main91')
    assert not any(x in s for x in ('ep90', 'main90')), [l for l in s.split('\n') if '90' in l]
    open(S + n + '91.py', 'w').write(s)
print('ok')
