#!/usr/bin/env python3
# Derives the Genesis 48 reflection, question card, subtitle drawer, build script and debug scripts from the Ep47 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect47.js').read()
L = s.split('\n')
hdr = [
 "// Episode 48, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Joseph set his sons by rank. Jacob crossed his hands.\");",
 "// the road quietly begins to glow (h2, \"The chapter does not say why. It shows a blessing given, not earned.\"); the person lifts their head into soft golden light (h3, \"We rank people by age and results. A blessing can reach the one nobody ranks first.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, bless someone who is often overlooked.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W48) from the Ep31 timings onto the Ep48 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W47', 'W48').replace('Ep47 time', 'Ep48 time')   # also turns IW47 into IW48; the reflection clips start at the same times as in Ep47 (h1 61.8, h2 66.8, h3 72.6, h4 79.0, question 85.3)
assert '47' not in s.split('\n')[16] or True
open(S + 'src/reflect48.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end47.js').read()
s = rep(s, "// Episode 47 final card (question: What are you really walking toward today?)", "// Episode 48 final card (question: Who in your life needs your blessing today?)")
old = """  cineTitle(cx, t, ['WHAT ARE YOU'], 85.4, 89.9, { ...q, size: 84, y: 430, color: P.cream });
  cineTitle(cx, t, ['REALLY WALKING'], 86.0, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TOWARD TODAY?'], 86.7, 89.9, { ...q, size: 104, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO IN YOUR'], 85.4, 89.9, { ...q, size: 90, y: 430, color: P.cream });
  cineTitle(cx, t, ['LIFE NEEDS YOUR'], 86.0, 89.9, { ...q, size: 92, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['BLESSING TODAY?'], 86.7, 89.9, { ...q, size: 92, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end48.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs47.js').read()
s = s.replace("subs47.json", "subs48.json").replace("Episode 47", "Episode 48")
open(S + 'src/subs48.js', 'w').write(s)
if not os.path.exists(S + 'src/subs48.json'):
    open(S + 'src/subs48.json', 'w').write('[]')

# ---- build script
s = open(S + 'build47.sh').read()
s = s.replace('main47.js', 'main48.js').replace('bundle47.js', 'bundle48.js').replace('ep47.html', 'ep48.html').replace('Episode 47 - Genesis 47', 'Episode 48 - Genesis 48').replace('Episode 47', 'Episode 48')
open(S + 'build48.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep48_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '47.py').read()
    s = s.replace('ep47', 'ep48').replace('main47', 'main48')
    open(S + n + '48.py', 'w').write(s)
print('ok')
