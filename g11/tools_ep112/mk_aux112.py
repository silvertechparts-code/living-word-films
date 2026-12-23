#!/usr/bin/env python3
# Derives the Leviticus 21 reflection, question card, subtitle drawer and build script from the Ep110 files (src/subs110.js carries the hand patch for a single word wider than 860 px, from Ep88).
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep112')
from data112 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection
s = open(S + 'src/reflect111.js').read()
L = s.split('\n'); assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(["// Episode 112, 1:01-1:25: the series' reflection set (terrace, house, road), re-timed for this narration. Cinematic interpretation: not in Scripture."] + L[4:])
a = [l for l in s.split('\n') if l.startswith('// Ep111 time -> Ep31 set time')]; assert len(a) == 1
s = s.replace(a[0], "// Ep112 time -> Ep31 set time (the head lifts before \"Give him your best\", the hands open at \"not what is left\")")
a = [l for l in s.split('\n') if l.startswith('const WP = ')]; assert len(a) == 1
s = s.replace(a[0], "const WP = [[61.2, 60.0], [62.0, 60.9], [79.6, 72.4], [82.0, 79.4], [85.2, 84.4], [90, 89.9]];")
s = s.replace('IW111', 'IW112').replace('W111', 'W112')
open(S + 'src/reflect112.js', 'w').write(s)
s = open(S + 'src/end111.js').read()
s = rep(s, "// Episode 111 final card (question: Whom has God asked you to serve?)", "// Episode 112 final card (question: What is your best gift for God?)")
old = """  cineTitle(cx, t, ['WHOM HAS'], 85.2, 89.9, { ...q, size: 120, y: 430, color: P.cream });
  cineTitle(cx, t, ['GOD ASKED YOU'], 85.66, 89.9, { ...q, size: 96, y: 580, color: P.cream });
  cineTitle(cx, t, ['TO SERVE?'], 86.55, 89.9, { ...q, size: 140, y: 730, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT IS YOUR'], 85.2, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['BEST GIFT'], 85.7, 89.9, { ...q, size: 140, y: 580, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR GOD?'], 86.3, 89.9, { ...q, size: 130, y: 730, color: P.cream });"""
s = rep(s, old, new); assert 'Episode 111' not in s
open(S + 'src/end112.js', 'w').write(s)
s = open(S + 'src/subs111.js').read().replace('subs111.json', 'subs112.json').replace('Episode 111', 'Episode 112')
open(S + 'src/subs112.js', 'w').write(s)
if not os.path.exists(S + 'src/subs112.json'): open(S + 'src/subs112.json', 'w').write('[]')
s = open(S + 'build111.sh').read()
for a_, b_ in [('main111.js', 'main112.js'), ('bundle111.js', 'bundle112.js'), ('ep111.html', 'ep112.html'), ('Episode 111 - Leviticus 21', 'Episode 112 - Leviticus 22'), ('Episode 111', 'Episode 112')]: s = s.replace(a_, b_)
assert not any(v in s for v in ('main111', 'bundle111', 'ep111', 'Leviticus 21'))
open(S + 'build112.sh', 'w').write(s); os.chmod(S + 'build112.sh', 0o755)
print('ok')
