#!/usr/bin/env python3
# Derives the Exodus 20 reflection, question card, subtitle drawer, build script and debug scripts from the Ep69 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep70')
from data70 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, a new warp table (the Ep70 narration: h1 61.8, h2 67.6, h3 72.4, h4 78.4, i 85.3)
s = open(S + 'src/reflect69.js').read()
L = s.split('\n')
hdr = [
 "// Episode 70, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Before the first command, God said who he is: the one who set Israel free.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"He gave his commands to people he had already set free.\"); the person lifts their head into soft golden light (h3, \"They shape a free life: God first, then each other.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Choose one that feels hard today, and ask his help.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W70) from the Ep31 timings onto the Ep70 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep69 time -> Ep31 set time (h1 61.8->61.4, h2 68.2->66.9, h3 72.4->72.4, h4 78.4->79.0, question 85.3->86.1); IW69 is the inverse", "// Ep70 time -> Ep31 set time (h1 61.8->61.4, h2 67.6->66.9, h3 72.4->72.4, h4 78.4->79.0, question 85.3->86.1); IW70 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [68.2, 66.9], [72.4, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [67.6, 66.9], [72.4, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW69', 'IW70').replace('W69', 'W70')
bad = [l[:90] for l in s.split('\n') if 'W69' in l or 'Ep69' in l]; assert not bad, bad
open(S + 'src/reflect70.js', 'w').write(s)

# ---- question card (five short lines: the whole question stays on screen to the end)
s = open(S + 'src/end69.js').read()
s = rep(s, "// Episode 69 final card (question: What has God already carried you through?)", "// Episode 70 final card (question: Which commandment is hardest for you right now?)")
old = """  cineTitle(cx, t, ['WHAT HAS GOD'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ALREADY'], 85.95, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['CARRIED YOU'], 86.3, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['THROUGH?'], 86.82, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHICH'], 85.4, 89.9, { ...q, size: 88, y: 340, color: P.cream });
  cineTitle(cx, t, ['COMMANDMENT'], 85.75, 89.9, { ...q, size: 88, y: 450, color: P.cream });
  cineTitle(cx, t, ['IS HARDEST'], 86.3, 89.9, { ...q, size: 96, y: 560, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['FOR YOU'], 86.85, 89.9, { ...q, size: 96, y: 670, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 87.15, 89.9, { ...q, size: 96, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 69' not in s
open(S + 'src/end70.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs69.js').read()
s = s.replace("subs69.json", "subs70.json").replace("Episode 69", "Episode 70")
open(S + 'src/subs70.js', 'w').write(s)
if not os.path.exists(S + 'src/subs70.json'):
    open(S + 'src/subs70.json', 'w').write('[]')

# ---- build script
s = open(S + 'build69.sh').read()
s = s.replace('main69.js', 'main70.js').replace('bundle69.js', 'bundle70.js').replace('ep69.html', 'ep70.html').replace('Episode 69 - Exodus 19', 'Episode 70 - Exodus 20').replace('Episode 69', 'Episode 70')
assert '69' not in s.replace('1969', ''), [l for l in s.split('\n') if '69' in l]
open(S + 'build70.sh', 'w').write(s); os.chmod(S + 'build70.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep70_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '69.py').read()
    s = s.replace('ep69', 'ep70').replace('main69', 'main70')
    open(S + n + '70.py', 'w').write(s)
open('/home/claude/g11/tools_ep70/rb.sh', 'w').write("""#!/bin/bash
# regenerate world70/main70, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep70
python3 mk_world70.py
python3 mk_main70.py
cp /home/claude/g11/src/world70.js /tmp/w70.mjs && node --check /tmp/w70.mjs
cd /home/claude/g11 && bash build70.sh 2>&1 | tail -1
""")
os.chmod('/home/claude/g11/tools_ep70/rb.sh', 0o755)
print('ok')
