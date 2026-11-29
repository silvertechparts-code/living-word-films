#!/usr/bin/env python3
# Derives the Exodus 6 reflection, question card, subtitle drawer, build script and debug scripts from the Ep55 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect55.js').read()
L = s.split('\n')
hdr = [
 "// Episode 56, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"God answered a crushed people with promises: I will free you, I will be your God.\");",
 "// the road quietly begins to glow (h2, \"They could not listen, but the promise did not wait.\"); the person lifts their head into soft golden light (h3, \"When we are too tired to hear, God's word still stands.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, rest on a promise you cannot feel yet.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W56) from the Ep31 timings onto the Ep56 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep55 time -> Ep31 set time (h1 61.8->61.4, h2 65.9->66.9, h3 71.2->72.4, h4 79.0->79.0, question 85->86.1); IW55 is the inverse", "// Ep56 time -> Ep31 set time (h1 61.8->61.4, h2 69.0->66.9, h3 74.2->72.4, h4 79.6->79.0, question 85->86.1); IW56 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [65.9, 66.9], [71.2, 72.4], [79.0, 79.0], [85, 86.1], [90, 91.1]];", "const WP = [[60, 60], [61.8, 61.4], [69.0, 66.9], [74.2, 72.4], [79.6, 79.0], [85, 86.1], [90, 91.1]];")
s = s.replace('W55', 'W56')   # also turns IW55 into IW56
assert 'W55' not in s and 'Ep55' not in s, [l[:80] for l in s.split('\n') if 'W55' in l or 'Ep55' in l]
open(S + 'src/reflect56.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end55.js').read()
s = rep(s, "// Episode 55 final card (question: When it gets harder, where do you turn?)", "// Episode 56 final card (question: Which promise of God is hardest to hear?)")
old = """  cineTitle(cx, t, ['WHEN IT GETS'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['HARDER, WHERE'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['DO YOU TURN?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHICH PROMISE'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['OF GOD'], 85.8, 89.9, { ...q, size: 100, y: 520, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO HEAR?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end56.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs55.js').read()
s = s.replace("subs55.json", "subs56.json").replace("Episode 55", "Episode 56")
open(S + 'src/subs56.js', 'w').write(s)
if not os.path.exists(S + 'src/subs56.json'):
    open(S + 'src/subs56.json', 'w').write('[]')

# ---- build script
s = open(S + 'build55.sh').read()
s = s.replace('main55.js', 'main56.js').replace('bundle55.js', 'bundle56.js').replace('ep55.html', 'ep56.html').replace('Episode 55 - Exodus 5', 'Episode 56 - Exodus 6').replace('Episode 55', 'Episode 56')
open(S + 'build56.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep56_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '55.py').read()
    s = s.replace('ep55', 'ep56').replace('main55', 'main56')
    open(S + n + '56.py', 'w').write(s)
print('ok')
