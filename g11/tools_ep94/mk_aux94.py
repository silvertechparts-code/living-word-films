#!/usr/bin/env python3
# Derives the Leviticus 4 reflection, question card, subtitle drawer and build script from the Ep93 files (src/subs93.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep94')
from data94 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set and a new warp table (the Ep94 narration: h1 62.5, h2 69.0, h3 74.2, h4 81.3, question 85.4)
s = open(S + 'src/reflect93.js').read()
L = s.split('\n')
hdr = [
 "// Episode 94, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Even mistakes you never meant to make can weigh on you for years.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"God knew that, and gave a way to be forgiven.\"); the person lifts their head into soft golden light (h3, \"Maybe you still replay something you said or did without thinking, long ago.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Bring it to him, and let it go today.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W94) from the Ep31 timings onto the Ep94 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep93 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep94 time -> Ep31 set time (start 61.2->60.0, h1 62.5->61.2, h3 74.2->72.4 (the head lifts), 81.3->79.4 (the open hands at \"bring it to him\"), 85.4->84.4); IW94 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.5, 61.2], [76.1, 72.4], [81.65, 79.4], [85.4, 84.4], [90, 89.9]];", "const WP = [[61.2, 60.0], [62.5, 61.2], [74.2, 72.4], [81.3, 79.4], [85.4, 84.4], [90, 89.9]];")
s = s.replace('IW93', 'IW94').replace('W93', 'W94')
bad = [l[:90] for l in s.split('\n') if 'W93' in l or 'Ep93' in l or 'Episode 93' in l]; assert not bad, bad
open(S + 'src/reflect94.js', 'w').write(s)

# ---- question card (the question: What mistake do you still carry?  words: what 85.40, mistake 85.72, do 86.22, you 86.34, still 86.50, carry 86.78)
s = open(S + 'src/end93.js').read()
s = rep(s, "// Episode 93 final card (question: What keeps you from coming close to God?)", "// Episode 94 final card (question: What mistake do you still carry?)")
old = """  cineTitle(cx, t, ['WHAT KEEPS YOU'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['FROM COMING'], 86.16, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['CLOSE TO GOD?'], 86.76, 89.9, { ...q, size: 108, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT MISTAKE'], 85.4, 89.9, { ...q, size: 104, y: 430, color: P.cream });
  cineTitle(cx, t, ['DO YOU STILL'], 86.22, 89.9, { ...q, size: 100, y: 580, color: P.cream });
  cineTitle(cx, t, ['CARRY?'], 86.78, 89.9, { ...q, size: 124, y: 730, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 93' not in s
open(S + 'src/end94.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs93.js').read()
s = s.replace("subs93.json", "subs94.json").replace("Episode 93", "Episode 94")
assert not any(x in s for x in ('subs93', 'Episode 93')), [l for l in s.split('\n') if 'subs93' in l]
open(S + 'src/subs94.js', 'w').write(s)
if not os.path.exists(S + 'src/subs94.json'):
    open(S + 'src/subs94.json', 'w').write('[]')

# ---- build script
s = open(S + 'build93.sh').read()
s = s.replace('main93.js', 'main94.js').replace('bundle93.js', 'bundle94.js').replace('ep93.html', 'ep94.html').replace('Episode 93 - Leviticus 3', 'Episode 94 - Leviticus 4').replace('Episode 93', 'Episode 94')
assert not any(x in s for x in ('main93', 'bundle93', 'ep93', 'Episode 93', 'Leviticus 3')), [l for l in s.split('\n') if '93' in l]
open(S + 'build94.sh', 'w').write(s); os.chmod(S + 'build94.sh', 0o755)
print('ok')
