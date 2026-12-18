#!/usr/bin/env python3
# Derives the Leviticus 10 reflection, question card, subtitle drawer and build script from the Ep99 files (src/subs99.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep100')
from data100 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep100 narration: h1 62.5, h2 70.3, h3 76.3, h4 80.4, question 85.4)
s = open(S + 'src/reflect99.js').read()
L = s.split('\n')
hdr = [
 "// Episode 100, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"This is one of the hardest chapters. God is holy, and nearness to him is not casual.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"It also shows a father who lost two sons. He is silent.\"; h3, \"And then the LORD spoke to Aaron himself.\"); the person lifts their head into soft golden light as the thought ends;",
 "// at \"stay near him\" in h4 (\"When words fail, stay near him. He still speaks.\") they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W100) from the Ep31 timings onto the Ep100 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep99 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep100 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, 78.8->72.4 (the head lifts as the thought ends), 81.4->79.4 (the open hands at \"stay near him\"), 85.4->84.4); IW100 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [79.0, 72.4], [81.4, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [78.8, 72.4], [81.4, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW99', 'IW100').replace('W99', 'W100')
bad = [l[:90] for l in s.split('\n') if 'W99' in l or 'Ep99' in l or 'Episode 99' in l]; assert not bad, bad
open(S + 'src/reflect100.js', 'w').write(s)

# ---- question card (the question: Where do you need silence with God?  words: where 85.40, do 85.56, you 85.64, need 85.78, silence 86.10, with 86.58, god 86.78)
s = open(S + 'src/end99.js').read()
s = rep(s, "// Episode 99 final card (question: Where have you seen God this week?)", "// Episode 100 final card (question: Where do you need silence with God?)")
old = """  cineTitle(cx, t, ['WHERE HAVE'], 85.4, 89.9, { ...q, size: 108, y: 430, color: P.cream });
  cineTitle(cx, t, ['YOU SEEN GOD'], 85.84, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['THIS WEEK?'], 86.6, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE DO YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['NEED SILENCE'], 85.78, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['WITH GOD?'], 86.58, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 99' not in s
open(S + 'src/end100.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs99.js').read()
s = s.replace("subs99.json", "subs100.json").replace("Episode 99", "Episode 100")
assert not any(x in s for x in ('subs99', 'Episode 99')), [l for l in s.split('\n') if 'subs99' in l]
open(S + 'src/subs100.js', 'w').write(s)
if not os.path.exists(S + 'src/subs100.json'):
    open(S + 'src/subs100.json', 'w').write('[]')

# ---- build script
s = open(S + 'build99.sh').read()
s = s.replace('main99.js', 'main100.js').replace('bundle99.js', 'bundle100.js').replace('ep99.html', 'ep100.html').replace('Episode 99 - Leviticus 9', 'Episode 100 - Leviticus 10').replace('Episode 99', 'Episode 100')
assert not any(x in s for x in ('main99', 'bundle99', 'ep99', 'Episode 99', 'Leviticus 9')), [l for l in s.split('\n') if '99' in l]
open(S + 'build100.sh', 'w').write(s); os.chmod(S + 'build100.sh', 0o755)
print('ok')
