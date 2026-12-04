#!/usr/bin/env python3
# Derives the Exodus 15 reflection, question card, subtitle drawer, build script and debug scripts from the Ep64 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, the same warp table (the Ep65 narration is placed on the same beats: h1 61.8, h2 66.6, h3 72.4, h4 78.2, i 85.3)
s = open(S + 'src/reflect64.js').read()
L = s.split('\n')
hdr = [
 "// Episode 65, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Israel sang on the shore. Three days later, they grumbled from thirst.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Praise does not make the next test disappear.\"); the person lifts their head into soft golden light (h3, \"Notice what Moses did with the bitter water: he cried out to the LORD.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Bring your bitter things to God, and keep walking. Elim was ahead.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure and not Moses.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W65) from the Ep31 timings onto the Ep65 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep64 time -> Ep31 set time", "// Ep65 time -> Ep31 set time")
s = s.replace('W64', 'W65')
bad = [l[:90] for l in s.split('\n') if 'W64' in l or 'Ep64' in l]; assert not bad, bad
open(S + 'src/reflect65.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end64.js').read()
s = rep(s, "// Episode 64 final card (question: What sea are you afraid to cross?)", "// Episode 65 final card (question: Where do you take your bitter water?)")
old = """  cineTitle(cx, t, ['WHAT SEA'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['AFRAID'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['TO CROSS?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHERE DO YOU'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['TAKE YOUR'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['BITTER'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['WATER?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 64' not in s
open(S + 'src/end65.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs64.js').read()
s = s.replace("subs64.json", "subs65.json").replace("Episode 64", "Episode 65")
open(S + 'src/subs65.js', 'w').write(s)
if not os.path.exists(S + 'src/subs65.json'):
    open(S + 'src/subs65.json', 'w').write('[]')

# ---- build script
s = open(S + 'build64.sh').read()
s = s.replace('main64.js', 'main65.js').replace('bundle64.js', 'bundle65.js').replace('ep64.html', 'ep65.html').replace('Episode 64 - Exodus 14', 'Episode 65 - Exodus 15').replace('Episode 64', 'Episode 65')
open(S + 'build65.sh', 'w').write(s); os.chmod(S + 'build65.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep65_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '64.py').read()
    s = s.replace('ep64', 'ep65').replace('main64', 'main65')
    open(S + n + '65.py', 'w').write(s)
print('ok')
