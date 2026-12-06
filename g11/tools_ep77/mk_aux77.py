#!/usr/bin/env python3
# Derives the Exodus 27 reflection, question card, subtitle drawer, build script and debug scripts from the Ep76 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep77')
from data77 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:02-1:25): the same set, a new warp table (the Ep77 narration: h1 63.3, h2 69.0, h3 73.4, h4 81.4, question 85.3)
s = open(S + 'src/reflect76.js').read()
L = s.split('\n')
hdr = [
 "// Episode 77, 1:02-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Aaron and his sons were to keep the lamps burning from evening to morning.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Mostly unseen, in the quiet hours.\"); the person lifts their head into soft golden light (h3, \"Maybe your faithful work is like that: the early shift, the late study, a prayer nobody knows about.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Keep the lamp lit. It is not wasted.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W77) from the Ep31 timings onto the Ep77 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep76 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 68.3->66.4, h3 75.3->72.4, h4 81.0->80.0, question 85.3->86.1); IW76 is the inverse", "// Ep77 time -> Ep31 set time (start 62.1->60.0, h1 63.3->61.2, h2 69.0->66.4, h3 73.4->72.4, h4 81.4->80.0, question 85.3->86.1); IW77 is the inverse")
s = rep(s, "const WP = [[62.1, 60.0], [63.3, 61.2], [68.3, 66.4], [75.3, 72.4], [81.0, 80.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[62.1, 60.0], [63.3, 61.2], [69.0, 66.4], [73.4, 72.4], [81.4, 80.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW76', 'IW77').replace('W76', 'W77')
bad = [l[:90] for l in s.split('\n') if 'W76' in l or 'Ep76' in l or 'Episode 76' in l]; assert not bad, bad
open(S + 'src/reflect77.js', 'w').write(s)

# ---- question card (the question: What small faithful thing will you keep doing? The words follow the narration: what small / faithful thing / will you / keep doing)
s = open(S + 'src/end76.js').read()
s = rep(s, "// Episode 76 final card (question: When you pray, is it wonder or habit?)", "// Episode 77 final card (question: What small faithful thing will you keep doing?)")
old = """  cineTitle(cx, t, ['WHEN YOU'], 85.35, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['PRAY,'], 85.5, 89.9, { ...q, size: 108, y: 520, color: P.cream });
  cineTitle(cx, t, ['IS IT WONDER'], 85.95, 89.9, { ...q, size: 96, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['OR HABIT?'], 86.65, 89.9, { ...q, size: 108, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT SMALL'], 85.35, 89.9, { ...q, size: 96, y: 400, color: P.cream });
  cineTitle(cx, t, ['FAITHFUL THING'], 85.85, 89.9, { ...q, size: 90, y: 520, color: P.cream });
  cineTitle(cx, t, ['WILL YOU'], 86.65, 89.9, { ...q, size: 100, y: 650, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['KEEP DOING?'], 86.95, 89.9, { ...q, size: 104, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 76' not in s
open(S + 'src/end77.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs76.js').read()
s = s.replace("subs76.json", "subs77.json").replace("Episode 76", "Episode 77")
assert not any(x in s for x in ('subs76', 'Episode 76', 'Ep76')), [l for l in s.split('\n') if 'subs76' in l]
open(S + 'src/subs77.js', 'w').write(s)
if not os.path.exists(S + 'src/subs77.json'):
    open(S + 'src/subs77.json', 'w').write('[]')

# ---- build script
s = open(S + 'build76.sh').read()
s = s.replace('main76.js', 'main77.js').replace('bundle76.js', 'bundle77.js').replace('ep76.html', 'ep77.html').replace('Episode 76 - Exodus 26', 'Episode 77 - Exodus 27').replace('Episode 76', 'Episode 77')
assert not any(x in s for x in ('main76', 'bundle76', 'ep76', 'Episode 76', 'Exodus 26')), [l for l in s.split('\n') if '76' in l]
open(S + 'build77.sh', 'w').write(s); os.chmod(S + 'build77.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep77_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '76.py').read()
    s = s.replace('ep76', 'ep77').replace('main76', 'main77')
    assert not any(x in s for x in ('ep76', 'main76')), [l for l in s.split('\n') if '76' in l]
    open(S + n + '77.py', 'w').write(s)
print('ok')
