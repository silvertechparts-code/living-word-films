#!/usr/bin/env python3
# Derives the Leviticus 11 reflection, question card, subtitle drawer and build script from the Ep100 files (src/subs100.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep101')
from data101 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and the same warp table (the Ep101 narration: h1 62.5, h2 70.3, h3 75.5, h4 81.5, question 85.4)
s = open(S + 'src/reflect100.js').read()
L = s.split('\n')
hdr = [
 "// Episode 101, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"These food laws set Israel apart, and gave every meal a reminder: you belong to God.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"The details are far from us, but the call is not.\"; h3, \"Maybe holiness starts at the table, with a thank-you before you eat.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"make your next meal a prayer\" in h4 they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W101) from the Ep31 timings onto the Ep101 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep100 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep101 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.8->72.4 (the head lifts at \"a thank-you\"), 81.4->79.4 (the open hands at \"make your next meal a prayer\"), 85.4->84.4); IW101 is the inverse")
s = s.replace('IW100', 'IW101').replace('W100', 'W101')
bad = [l[:90] for l in s.split('\n') if '100' in l]; assert not bad, bad
open(S + 'src/reflect101.js', 'w').write(s)

# ---- question card (the question: How could your next meal become a prayer?  words: how 85.40, could 85.64, your 85.80, next 85.96, meal 86.28, become 86.58, a 86.94, prayer 87.04)
s = open(S + 'src/end100.js').read()
s = rep(s, "// Episode 100 final card (question: Where do you need silence with God?)", "// Episode 101 final card (question: How could your next meal become a prayer?)")
old = """  cineTitle(cx, t, ['WHERE DO YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED SILENCE'], 85.78, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['WITH GOD?'], 86.58, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['HOW COULD YOUR'], 85.4, 89.9, { ...q, size: 88, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEXT MEAL'], 85.96, 89.9, { ...q, size: 112, y: 580, color: P.cream });
  cineTitle(cx, t, ['BECOME A PRAYER?'], 86.58, 89.9, { ...q, size: 84, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 100' not in s
open(S + 'src/end101.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs100.js').read()
s = s.replace("subs100.json", "subs101.json").replace("Episode 100", "Episode 101")
assert not any(x in s for x in ('subs100', 'Episode 100')), [l for l in s.split('\n') if 'subs100' in l]
open(S + 'src/subs101.js', 'w').write(s)
if not os.path.exists(S + 'src/subs101.json'):
    open(S + 'src/subs101.json', 'w').write('[]')

# ---- build script
s = open(S + 'build100.sh').read()
s = s.replace('main100.js', 'main101.js').replace('bundle100.js', 'bundle101.js').replace('ep100.html', 'ep101.html').replace('Episode 100 - Leviticus 10', 'Episode 101 - Leviticus 11').replace('Episode 100', 'Episode 101')
assert not any(x in s for x in ('main100', 'bundle100', 'ep100', 'Episode 100', 'Leviticus 10')), [l for l in s.split('\n') if '100' in l]
open(S + 'build101.sh', 'w').write(s); os.chmod(S + 'build101.sh', 0o755)
print('ok')
