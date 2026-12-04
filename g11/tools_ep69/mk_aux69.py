#!/usr/bin/env python3
# Derives the Exodus 19 reflection, question card, subtitle drawer, build script and debug scripts from the Ep68 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep69')
from data69 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, a new warp table (the Ep69 narration: h1 61.8, h2 68.2, h3 72.4, h4 78.4, i 85.3)
s = open(S + 'src/reflect68.js').read()
L = s.split('\n')
hdr = [
 "// Episode 69, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Before any command, God reminded Israel what he had done: he carried them to himself.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Their yes came after the rescue.\"); the person lifts their head into soft golden light (h3, \"Our yes to God is an answer to what he has already done.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Remember what he carried you through, and let your yes begin there.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W69) from the Ep31 timings onto the Ep69 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep68 time -> Ep31 set time (h1 61.8->61.4, h2 66.9->66.9, h3 71.7->72.4, h4 78.0->79.0, question 85.3->86.1); IW68 is the inverse", "// Ep69 time -> Ep31 set time (h1 61.8->61.4, h2 68.2->66.9, h3 72.4->72.4, h4 78.4->79.0, question 85.3->86.1); IW69 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [66.9, 66.9], [71.7, 72.4], [78.0, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [68.2, 66.9], [72.4, 72.4], [78.4, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW68', 'IW69').replace('W68', 'W69')
bad = [l[:90] for l in s.split('\n') if 'W68' in l or 'Ep68' in l]; assert not bad, bad
open(S + 'src/reflect69.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end68.js').read()
s = rep(s, "// Episode 68 final card (question: Whose advice are you avoiding right now?)", "// Episode 69 final card (question: What has God already carried you through?)")
old = """  cineTitle(cx, t, ['WHOSE ADVICE'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['AVOIDING'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT HAS GOD'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ALREADY'], 85.95, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['CARRIED YOU'], 86.3, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['THROUGH?'], 86.82, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 68' not in s
open(S + 'src/end69.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs68.js').read()
s = s.replace("subs68.json", "subs69.json").replace("Episode 68", "Episode 69")
open(S + 'src/subs69.js', 'w').write(s)
if not os.path.exists(S + 'src/subs69.json'):
    open(S + 'src/subs69.json', 'w').write('[]')

# ---- build script
s = open(S + 'build68.sh').read()
s = s.replace('main68.js', 'main69.js').replace('bundle68.js', 'bundle69.js').replace('ep68.html', 'ep69.html').replace('Episode 68 - Exodus 18', 'Episode 69 - Exodus 19').replace('Episode 68', 'Episode 69')
open(S + 'build69.sh', 'w').write(s); os.chmod(S + 'build69.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep69_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '68.py').read()
    s = s.replace('ep68', 'ep69').replace('main68', 'main69')
    open(S + n + '69.py', 'w').write(s)
open('/home/claude/g11/tools_ep69/rb.sh', 'w').write("""#!/bin/bash
# regenerate world69/main69, syntax-check, build the page
set -e
cd /home/claude/g11/tools_ep69
python3 mk_world69.py
python3 mk_main69.py
cp /home/claude/g11/src/world69.js /tmp/w69.mjs && node --check /tmp/w69.mjs
cd /home/claude/g11 && bash build69.sh 2>&1 | tail -1
""")
os.chmod('/home/claude/g11/tools_ep69/rb.sh', 0o755)
print('ok')
