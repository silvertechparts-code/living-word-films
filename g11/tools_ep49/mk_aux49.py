#!/usr/bin/env python3
# Derives the Genesis 49 reflection, question card, subtitle drawer, build script and debug scripts from the Ep48 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect48.js').read()
L = s.split('\n')
hdr = [
 "// Episode 49, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Jacob told each son the truth, some hard, some hopeful.\");",
 "// the road quietly begins to glow (h2, \"In the middle of it he prayed: Lord, I wait for your salvation.\"); the person lifts their head into soft golden light (h3, \"Honesty and hope can live together. We tell the truth, and we wait on God.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, say one honest, kind word to someone.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W49) from the Ep31 timings onto the Ep49 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W48', 'W49').replace('Ep48 time', 'Ep49 time')   # also turns IW48 into IW49; the reflection clips start at the same times as in Ep48 (h1 61.8, h2 66.8, h3 72.6, h4 79.0, question 85.3)
open(S + 'src/reflect49.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end48.js').read()
s = rep(s, "// Episode 48 final card (question: Who in your life needs your blessing today?)", "// Episode 49 final card (question: Who needs an honest, kind word from you?)")
old = """  cineTitle(cx, t, ['WHO IN YOUR'], 85.4, 89.9, { ...q, size: 90, y: 430, color: P.cream });
  cineTitle(cx, t, ['LIFE NEEDS YOUR'], 86.0, 89.9, { ...q, size: 92, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['BLESSING TODAY?'], 86.7, 89.9, { ...q, size: 92, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHO NEEDS AN'], 85.4, 89.9, { ...q, size: 96, y: 430, color: P.cream });
  cineTitle(cx, t, ['HONEST, KIND'], 86.0, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WORD FROM YOU?'], 86.7, 89.9, { ...q, size: 92, y: 680, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end49.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs48.js').read()
s = s.replace("subs48.json", "subs49.json").replace("Episode 48", "Episode 49")
open(S + 'src/subs49.js', 'w').write(s)
if not os.path.exists(S + 'src/subs49.json'):
    open(S + 'src/subs49.json', 'w').write('[]')

# ---- build script
s = open(S + 'build48.sh').read()
s = s.replace('main48.js', 'main49.js').replace('bundle48.js', 'bundle49.js').replace('ep48.html', 'ep49.html').replace('Episode 48 - Genesis 48', 'Episode 49 - Genesis 49').replace('Episode 48', 'Episode 49')
open(S + 'build49.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep49_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '48.py').read()
    s = s.replace('ep48', 'ep49').replace('main48', 'main49')
    open(S + n + '49.py', 'w').write(s)
print('ok')
