#!/usr/bin/env python3
# Derives the Genesis 50 reflection, question card, subtitle drawer, build script and debug scripts from the Ep49 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect49.js').read()
L = s.split('\n')
hdr = [
 "// Episode 50, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Joseph's brothers expected payback. They received kindness instead.\");",
 "// the road quietly begins to glow (h2, \"He did not call the evil good. He said God meant it for good.\"); the person lifts their head into soft golden light (h3, \"That does not shrink the harm. Here, the wrong did not get the last word.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, leave judgment to God, and show someone mercy.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W50) from the Ep31 timings onto the Ep50 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W49', 'W50').replace('Ep49 time', 'Ep50 time')   # also turns IW49 into IW50; the reflection clips start at the same times as in Ep49 (h1 61.8, h2 66.8, h3 72.6, h4 79.0, question 85.3)
open(S + 'src/reflect50.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end49.js').read()
s = rep(s, "// Episode 49 final card (question: Who needs an honest, kind word from you?)", "// Episode 50 final card (question: Who do you need to show mercy today?)")
old = """  cineTitle(cx, t, ['WHO NEEDS AN'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['HONEST, KIND'], 86.0, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WORD FROM YOU?'], 86.7, 89.9, { ...q, size: 92, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO DO YOU NEED'], 85.4, 89.9, { ...q, size: 88, y: 430, color: P.cream });
  cineTitle(cx, t, ['TO SHOW MERCY'], 86.0, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.7, 89.9, { ...q, size: 116, y: 690, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end50.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs49.js').read()
s = s.replace("subs49.json", "subs50.json").replace("Episode 49", "Episode 50")
open(S + 'src/subs50.js', 'w').write(s)
if not os.path.exists(S + 'src/subs50.json'):
    open(S + 'src/subs50.json', 'w').write('[]')

# ---- build script
s = open(S + 'build49.sh').read()
s = s.replace('main49.js', 'main50.js').replace('bundle49.js', 'bundle50.js').replace('ep49.html', 'ep50.html').replace('Episode 49 - Genesis 49', 'Episode 50 - Genesis 50').replace('Episode 49', 'Episode 50')
open(S + 'build50.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep50_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '49.py').read()
    s = s.replace('ep49', 'ep50').replace('main49', 'main50')
    open(S + n + '50.py', 'w').write(s)
print('ok')
