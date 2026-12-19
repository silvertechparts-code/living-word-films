#!/usr/bin/env python3
# Derives the Leviticus 20 reflection, question card, subtitle drawer and build script from the Ep109 files (src/subs109.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep110')
from data110 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep110 narration: h1 62.0, h2 69.0, h3 75.5, h4 80.5, question 85.2)
s = open(S + 'src/reflect109.js').read()
L = s.split('\n')
hdr = [
 "// Episode 110, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Set apart can sound cold. Here it means belonging: you are my own.\"; h2, \"God does not choose people to look down on others, but to belong to him.\");",
 "// the road quietly begins to glow while the person stays still (h3, \"Maybe you feel out of place because of your faith.\"); the person lifts their head into soft golden light as the next thought begins (h4, \"You are not alone. You belong to him.\");",
 "// at \"you belong to him\" they open their hands and take one step out along the lit road. Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W110) from the Ep31 timings onto the Ep110 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep109 time -> Ep31 set time')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "// Ep110 time -> Ep31 set time (start 61.2->60.0, h1 62.0->60.9, 79.3->72.4 (the head lifts before \"You are not alone\"), 82.1->79.4 (the open hands at \"you belong to him\"), 85.2->84.4); IW110 is the inverse")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1, len(a)
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [79.3, 72.4], [82.1, 79.4], [85.2, 84.4], [90, 89.9]];")
s = s.replace('IW109', 'IW110').replace('W109', 'W110')
bad = [l[:90] for l in s.split('\n') if '109' in l]; assert not bad, bad
open(S + 'src/reflect110.js', 'w').write(s)

# ---- question card (the question: What shows that you belong to God?  words: what 85.20, shows 85.52, that 85.94, you 86.16, belong 86.32, to 86.72, god 86.86)
s = open(S + 'src/end109.js').read()
s = rep(s, "// Episode 109 final card (question: Which neighbor is hardest for you to love?)", "// Episode 110 final card (question: What shows that you belong to God?)")
old = """  cineTitle(cx, t, ['WHICH NEIGHBOR'], 85.2, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.0, 89.9, { ...q, size: 116, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO LOVE?'], 86.7, 89.9, { ...q, size: 132, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT SHOWS'], 85.2, 89.9, { ...q, size: 116, y: 430, color: P.cream });
  cineTitle(cx, t, ['THAT YOU BELONG'], 85.95, 89.9, { ...q, size: 84, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO GOD?'], 86.7, 89.9, { ...q, size: 140, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 109' not in s
open(S + 'src/end110.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs109.js').read()
s = s.replace("subs109.json", "subs110.json").replace("Episode 109", "Episode 110")
assert not any(x in s for x in ('subs109', 'Episode 109')), [l for l in s.split('\n') if 'subs109' in l]
open(S + 'src/subs110.js', 'w').write(s)
if not os.path.exists(S + 'src/subs110.json'):
    open(S + 'src/subs110.json', 'w').write('[]')

# ---- build script
s = open(S + 'build109.sh').read()
s = s.replace('main109.js', 'main110.js').replace('bundle109.js', 'bundle110.js').replace('ep109.html', 'ep110.html').replace('Episode 109 - Leviticus 19', 'Episode 110 - Leviticus 20').replace('Episode 109', 'Episode 110')
assert not any(x in s for x in ('main109', 'bundle109', 'ep109', 'Episode 109', 'Leviticus 19')), [l for l in s.split('\n') if '109' in l]
open(S + 'build110.sh', 'w').write(s); os.chmod(S + 'build110.sh', 0o755)
print('ok')
