#!/usr/bin/env python3
# Derives the Exodus 1 reflection, question card, subtitle drawer, build script and debug scripts from the Ep50 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect50.js').read()
L = s.split('\n')
hdr = [
 "// Episode 51, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Two women with no power said no to a king.\");",
 "// the road quietly begins to glow (h2, \"They did not fight. They refused to do wrong, because they feared God.\"); the person lifts their head into soft golden light (h3, \"Some of us are pressed to go along with something wrong, at work, at school or online.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, quietly choose what is right.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W51) from the Ep31 timings onto the Ep51 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W50', 'W51').replace('Ep50 time', 'Ep51 time')   # also turns IW50 into IW51; the reflection clips start at the same times as in Ep50 (h1 61.8, h2 66.8, h3 72.6, h4 79.0, question 85.3)
open(S + 'src/reflect51.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end50.js').read()
s = rep(s, "// Episode 50 final card (question: Who do you need to show mercy today?)", "// Episode 51 final card (question: What would you refuse to do, whoever asked?)")
old = """  cineTitle(cx, t, ['WHO DO YOU NEED'], 85.4, 89.9, { ...q, size: 88, y: 430, color: P.cream });
  cineTitle(cx, t, ['TO SHOW MERCY'], 86.0, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.7, 89.9, { ...q, size: 116, y: 690, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT WOULD YOU'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['REFUSE TO DO,'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WHOEVER ASKED?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end51.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs50.js').read()
s = s.replace("subs50.json", "subs51.json").replace("Episode 50", "Episode 51")
open(S + 'src/subs51.js', 'w').write(s)
if not os.path.exists(S + 'src/subs51.json'):
    open(S + 'src/subs51.json', 'w').write('[]')

# ---- build script
s = open(S + 'build50.sh').read()
s = s.replace('main50.js', 'main51.js').replace('bundle50.js', 'bundle51.js').replace('ep50.html', 'ep51.html').replace('Episode 50 - Genesis 50', 'Episode 51 - Exodus 1').replace('Episode 50', 'Episode 51')
open(S + 'build51.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep51_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '50.py').read()
    s = s.replace('ep50', 'ep51').replace('main50', 'main51')
    open(S + n + '51.py', 'w').write(s)
print('ok')
