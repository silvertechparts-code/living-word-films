#!/usr/bin/env python3
# Derives the Exodus 34 reflection, question card, subtitle drawer, build script and debug scripts from the Ep83 files.
import os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep84')
from data84 import PLACE
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:01-1:25): the same set, a new warp table (the Ep84 narration: h1 62.4, h2 67.4, h3 73.0, h4 78.0, question 85.4)
s = open(S + 'src/reflect83.js').read()
L = s.split('\n')
hdr = [
 "// Episode 84, 1:01-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"After the golden calf, when God spoke his name, it was not anger.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"He said: gracious and merciful, slow to anger, abounding in love.\"); the person lifts their head into soft golden light (h3, \"Maybe you carry a failure you think God is angry about.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Come back to the God who describes himself this way.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W84) from the Ep31 timings onto the Ep84 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep83 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.2->66.4, h3 72.4->72.4, h4 78.0->80.0, question 85.4->86.1); IW83 is the inverse", "// Ep84 time -> Ep31 set time (start 61.2->60.0, h1 62.4->61.2, h2 67.4->66.4, h3 73.0->72.4, h4 78.0->80.0, question 85.4->86.1); IW84 is the inverse")
s = rep(s, "const WP = [[61.2, 60.0], [62.4, 61.2], [67.2, 66.4], [72.4, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];", "const WP = [[61.2, 60.0], [62.4, 61.2], [67.4, 66.4], [73.0, 72.4], [78.0, 80.0], [85.4, 86.1], [90, 90.8]];")
s = s.replace('IW83', 'IW84').replace('W83', 'W84')
bad = [l[:90] for l in s.split('\n') if 'W83' in l or 'Ep83' in l or 'Episode 83' in l]; assert not bad, bad
open(S + 'src/reflect84.js', 'w').write(s)

# ---- question card (the question: What failure will you bring to his mercy?  words: what 85.40, failure 85.59, will 86.15, you 86.37, bring 86.49, to 86.79, his 86.91, mercy 87.04-87.58)
s = open(S + 'src/end83.js').read()
s = rep(s, "// Episode 83 final card (question: What are you asking God for most?)", "// Episode 84 final card (question: What failure will you bring to his mercy?)")
old = """  cineTitle(cx, t, ['WHAT ARE'], 85.4, 89.9, { ...q, size: 112, y: 400, color: P.cream });
  cineTitle(cx, t, ['YOU ASKING'], 85.58, 89.9, { ...q, size: 112, y: 520, color: P.cream });
  cineTitle(cx, t, ['GOD FOR'], 86.29, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['MOST?'], 86.77, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHAT FAILURE'], 85.4, 89.9, { ...q, size: 100, y: 400, color: P.cream });
  cineTitle(cx, t, ['WILL YOU BRING'], 86.15, 89.9, { ...q, size: 96, y: 520, color: P.cream });
  cineTitle(cx, t, ['TO HIS'], 86.79, 89.9, { ...q, size: 124, y: 650, color: P.cream });
  cineTitle(cx, t, ['MERCY?'], 87.04, 89.9, { ...q, size: 124, y: 780, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 83' not in s
open(S + 'src/end84.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs83.js').read()
s = s.replace("subs83.json", "subs84.json").replace("Episode 83", "Episode 84")
assert not any(x in s for x in ('subs83', 'Episode 83', 'Ep83')), [l for l in s.split('\n') if 'subs83' in l]
open(S + 'src/subs84.js', 'w').write(s)
if not os.path.exists(S + 'src/subs84.json'):
    open(S + 'src/subs84.json', 'w').write('[]')

# ---- build script
s = open(S + 'build83.sh').read()
s = s.replace('main83.js', 'main84.js').replace('bundle83.js', 'bundle84.js').replace('ep83.html', 'ep84.html').replace('Episode 83 - Exodus 33', 'Episode 84 - Exodus 34').replace('Episode 83', 'Episode 84')
assert not any(x in s for x in ('main83', 'bundle83', 'ep83', 'Episode 83', 'Exodus 33')), [l for l in s.split('\n') if '83' in l]
open(S + 'build84.sh', 'w').write(s); os.chmod(S + 'build84.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep84_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '83.py').read()
    s = s.replace('ep83', 'ep84').replace('main83', 'main84')
    assert not any(x in s for x in ('ep83', 'main83')), [l for l in s.split('\n') if '83' in l]
    open(S + n + '84.py', 'w').write(s)
print('ok')
