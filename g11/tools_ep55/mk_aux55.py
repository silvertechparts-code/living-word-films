#!/usr/bin/env python3
# Derives the Exodus 5 reflection, question card, subtitle drawer, build script and debug scripts from the Ep54 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect54.js').read()
L = s.split('\n')
hdr = [
 "// Episode 55, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses obeyed, and things got worse.\");",
 "// the road quietly begins to glow (h2, \"He took his complaint straight to God, and the chapter records his words.\"); the person lifts their head into soft golden light (h3, \"When doing right makes life harder, we may doubt. Honest prayer is not a lack of faith.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, bring God what hurts, in your own words.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W55) from the Ep31 timings onto the Ep55 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W54', 'W55').replace('Ep54 time', 'Ep55 time')   # also turns IW54 into IW55
s = s.replace('the Ep54 narration', 'the Ep55 narration')
assert 'W54' not in s and 'Ep54' not in s, [l[:80] for l in s.split('\n') if 'W54' in l or 'Ep54' in l]
open(S + 'src/reflect55.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end54.js').read()
s = rep(s, "// Episode 54 final card (question: Where are you saying: send someone else?)", "// Episode 55 final card (question: When it gets harder, where do you turn?)")
old = """  cineTitle(cx, t, ['WHERE ARE YOU'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['SAYING: SEND'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['SOMEONE ELSE?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHEN IT GETS'], 85.4, 89.9, { ...q, size: 100, y: 430, color: P.cream });
  cineTitle(cx, t, ['HARDER, WHERE'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['DO YOU TURN?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end55.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs54.js').read()
s = s.replace("subs54.json", "subs55.json").replace("Episode 54", "Episode 55")
open(S + 'src/subs55.js', 'w').write(s)
if not os.path.exists(S + 'src/subs55.json'):
    open(S + 'src/subs55.json', 'w').write('[]')

# ---- build script
s = open(S + 'build54.sh').read()
s = s.replace('main54.js', 'main55.js').replace('bundle54.js', 'bundle55.js').replace('ep54.html', 'ep55.html').replace('Episode 54 - Exodus 4', 'Episode 55 - Exodus 5').replace('Episode 54', 'Episode 55')
open(S + 'build55.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep55_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '54.py').read()
    s = s.replace('ep54', 'ep55').replace('main54', 'main55')
    open(S + n + '55.py', 'w').write(s)
print('ok')
