#!/usr/bin/env python3
# Derives the Exodus 2 reflection, question card, subtitle drawer, build script and debug scripts from the Ep51 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25)
s = open(S + 'src/reflect51.js').read()
L = s.split('\n')
hdr = [
 "// Episode 52, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"A mother did what she could. Moses took matters into his own hands, and fled.\");",
 "// the road quietly begins to glow (h2, \"But the chapter says God heard the groaning, and remembered his promise.\"); the person lifts their head into soft golden light (h3, \"When you feel unheard, remember that God hears the cry of the afflicted.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Today, bring your cry to him.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W52) from the Ep31 timings onto the Ep52 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = s.replace('W51', 'W52').replace('Ep51 time', 'Ep52 time')   # also turns IW51 into IW52
s = rep(s, "(h1 61.8->61.4, h2 66.8->66.9, h3 72.6->72.4, h4 79.0->79.0, question 85->86.1)", "(h1 61.8->61.4, h2 67.3->66.9, h3 72.6->72.4, h4 79.0->79.0, question 85->86.1)")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [66.8, 66.9], [72.6, 72.4], [79.0, 79.0], [85, 86.1], [90, 91.1]];", "const WP = [[60, 60], [61.8, 61.4], [67.3, 66.9], [72.6, 72.4], [79.0, 79.0], [85, 86.1], [90, 91.1]];")
open(S + 'src/reflect52.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end51.js').read()
s = rep(s, "// Episode 51 final card (question: What would you refuse to do, whoever asked?)", "// Episode 52 final card (question: What do you need God to hear today?)")
old = """  cineTitle(cx, t, ['WHAT WOULD YOU'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['REFUSE TO DO,'], 85.9, 89.9, { ...q, size: 100, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WHOEVER ASKED?'], 86.6, 89.9, { ...q, size: 100, y: 680, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT DO YOU NEED'], 85.4, 89.9, { ...q, size: 92, y: 430, color: P.cream });
  cineTitle(cx, t, ['GOD TO HEAR'], 85.9, 89.9, { ...q, size: 108, y: 550, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TODAY?'], 86.6, 89.9, { ...q, size: 116, y: 690, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
open(S + 'src/end52.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs51.js').read()
s = s.replace("subs51.json", "subs52.json").replace("Episode 51", "Episode 52")
open(S + 'src/subs52.js', 'w').write(s)
if not os.path.exists(S + 'src/subs52.json'):
    open(S + 'src/subs52.json', 'w').write('[]')

# ---- build script
s = open(S + 'build51.sh').read()
s = s.replace('main51.js', 'main52.js').replace('bundle51.js', 'bundle52.js').replace('ep51.html', 'ep52.html').replace('Episode 51 - Exodus 1', 'Episode 52 - Exodus 2').replace('Episode 51', 'Episode 52')
open(S + 'build52.sh', 'w').write(s)

# ---- debug scripts
os.makedirs('/home/claude/ep52_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '51.py').read()
    s = s.replace('ep51', 'ep52').replace('main51', 'main52')
    open(S + n + '52.py', 'w').write(s)
print('ok')
