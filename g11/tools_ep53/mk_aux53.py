#!/usr/bin/env python3
# Derives the Exodus 3 reflection, question card, subtitle drawer, build script and debug scripts from the Ep52 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect52.js').read()
L = s.split('\n')
hdr = [
 "// Episode 53, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses asked God: who am I?\");",
 "// the road quietly begins to glow (h2, \"God did not list his strengths. He said: I will be with you.\"); the person lifts their head into soft golden light (h3, \"We often feel unqualified. The promise is not that we are enough, but that God is with us.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, take the next step, trusting his presence.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W53) from the Ep31 timings onto the Ep53 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W52', 'W53').replace('Ep52 time', 'Ep53 time')   # also turns IW52 into IW53
s = rep(s, "(h1 61.8->61.4, h2 67.3->66.9, h3 72.6->72.4, h4 79.0->79.0, question 85->86.1)", "(h1 61.8->61.4, h2 65.9->66.9, h3 71.2->72.4, h4 79.0->79.0, question 85->86.1)")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [67.3, 66.9], [72.6, 72.4], [79.0, 79.0], [85, 86.1], [90, 91.1]];", "const WP = [[60, 60], [61.8, 61.4], [65.9, 66.9], [71.2, 72.4], [79.0, 79.0], [85, 86.1], [90, 91.1]];")
s = s.replace('the Ep52 narration', 'the Ep53 narration')
open(S + 'src/reflect53.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end52.js').read()
s = rep(s, "// Episode 52 final card (question: What do you need God to hear today?)", "// Episode 53 final card (question: Where is God asking you to step forward?)")
old = """  cineTitle(cx, t, ['WHAT DO YOU NEED'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['GOD TO HEAR'], 85.9, 89.9, { ...q, size: 108, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.6, 89.9, { ...q, size: 116, y: 690, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE IS GOD'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['ASKING YOU TO'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['STEP FORWARD?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end53.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs52.js').read()
s = s.replace("subs52.json", "subs53.json").replace("Episode 52", "Episode 53")
open(S + 'src/subs53.js', 'w').write(s)
if not os.path.exists(S + 'src/subs53.json'):
    open(S + 'src/subs53.json', 'w').write('[]')

# ---- build script
s = open(S + 'build52.sh').read()
s = s.replace('main52.js', 'main53.js').replace('bundle52.js', 'bundle53.js').replace('ep52.html', 'ep53.html').replace('Episode 52 - Exodus 2', 'Episode 53 - Exodus 3').replace('Episode 52', 'Episode 53')
open(S + 'build53.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep53_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '52.py').read()
    s = s.replace('ep52', 'ep53').replace('main52', 'main53')
    open(S + n + '53.py', 'w').write(s)
print('ok')
