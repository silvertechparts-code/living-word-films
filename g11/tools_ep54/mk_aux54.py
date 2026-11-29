#!/usr/bin/env python3
# Derives the Exodus 4 reflection, question card, subtitle drawer, build script and debug scripts from the Ep53 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect53.js').read()
L = s.split('\n')
hdr = [
 "// Episode 54, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses gave God every reason to choose someone else.\");",
 "// the road quietly begins to glow (h2, \"God kept the call, and gave Moses his brother to help.\"); the person lifts their head into soft golden light (h3, \"We say send someone else when we fear speaking up, apologizing, or beginning.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, say yes to one small step, and let someone walk beside you.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W54) from the Ep31 timings onto the Ep54 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W53', 'W54').replace('Ep53 time', 'Ep54 time')   # also turns IW53 into IW54
s = s.replace('the Ep53 narration', 'the Ep54 narration')
open(S + 'src/reflect54.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end53.js').read()
s = rep(s, "// Episode 53 final card (question: Where is God asking you to step forward?)", "// Episode 54 final card (question: Where are you saying: send someone else?)")
old = """  cineTitle(cx, t, ['WHERE IS GOD'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['ASKING YOU TO'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['STEP FORWARD?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['SAYING: SEND'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['SOMEONE ELSE?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end54.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs53.js').read()
s = s.replace("subs53.json", "subs54.json").replace("Episode 53", "Episode 54")
open(S + 'src/subs54.js', 'w').write(s)
if not os.path.exists(S + 'src/subs54.json'):
    open(S + 'src/subs54.json', 'w').write('[]')

# ---- build script
s = open(S + 'build53.sh').read()
s = s.replace('main53.js', 'main54.js').replace('bundle53.js', 'bundle54.js').replace('ep53.html', 'ep54.html').replace('Episode 53 - Exodus 3', 'Episode 54 - Exodus 4').replace('Episode 53', 'Episode 54')
open(S + 'build54.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep54_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '53.py').read()
    s = s.replace('ep53', 'ep54').replace('main53', 'main54')
    open(S + n + '54.py', 'w').write(s)
print('ok')
