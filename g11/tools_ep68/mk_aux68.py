#!/usr/bin/env python3
# Derives the Exodus 18 reflection, question card, subtitle drawer, build script and debug scripts from the Ep67 files.
import os
S = '/home/claude/g11/'
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:70]); return s.replace(a, b)

# ---- reflection (1:00-1:25): the same set, a new warp table (the Ep68 narration: h1 61.8, h2 66.9, h3 71.7, h4 78.0, i 85.3)
s = open(S + 'src/reflect67.js').read()
L = s.split('\n')
hdr = [
 "// Episode 68, 1:00-1:25: the terrace over the cloud sea, today. One person stands alone on the threshold in the blue half-light, head lowered, hands together (h1, \"Moses spoke with God, and he still listened to Jethro.\");",
 "// the road quietly begins to glow while the person stays still (h2, \"Jethro said the work was too heavy for one, and Moses heard him.\"); the person lifts their head into soft golden light (h3, \"Maybe you are running everything yourself, and someone has told you to slow down.\");",
 "// they open their hands and take one step out along the lit road (h4, \"Listen. Wisdom can come from an unexpected person.\"). Cinematic interpretation: the person, the house and the road are a picture for today and are not in Scripture; they are not a biblical figure, not Moses and not Jethro.",
 "// The terrace, house and road are the series' reflection set, re-timed for this episode by a time-warp (W68) from the Ep31 timings onto the Ep68 narration; there is no second person."]
assert L[4].startswith('import * as THREE'), L[:6]
s = '\n'.join(hdr + L[4:])
s = rep(s, "// Ep67 time -> Ep31 set time (h1 61.8->61.4, h2 66.9->66.9, h3 71.3->72.4, h4 77.7->79.0, question 85.3->86.1); IW67 is the inverse", "// Ep68 time -> Ep31 set time (h1 61.8->61.4, h2 66.9->66.9, h3 71.7->72.4, h4 78.0->79.0, question 85.3->86.1); IW68 is the inverse")
s = rep(s, "const WP = [[60, 60], [61.8, 61.4], [66.9, 66.9], [71.3, 72.4], [77.7, 79.0], [85.3, 86.1], [90, 90.8]];", "const WP = [[60, 60], [61.8, 61.4], [66.9, 66.9], [71.7, 72.4], [78.0, 79.0], [85.3, 86.1], [90, 90.8]];")
s = s.replace('IW67', 'IW68').replace('W67', 'W68')
bad = [l[:90] for l in s.split('\n') if 'W67' in l or 'Ep67' in l]; assert not bad, bad
open(S + 'src/reflect68.js', 'w').write(s)

# ---- question card
s = open(S + 'src/end67.js').read()
s = rep(s, "// Episode 67 final card (question: Who is holding up your hands right now?)", "// Episode 68 final card (question: Whose advice are you avoiding right now?)")
old = """  cineTitle(cx, t, ['WHO IS'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['HOLDING UP'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['YOUR HANDS'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
new = """  cineTitle(cx, t, ['WHOSE ADVICE'], 85.4, 89.9, { ...q, size: 92, y: 400, color: P.cream });
  cineTitle(cx, t, ['ARE YOU'], 85.8, 89.9, { ...q, size: 92, y: 520, color: P.cream });
  cineTitle(cx, t, ['AVOIDING'], 86.4, 89.9, { ...q, size: 100, y: 640, color: P.goldHi, glow: 1 });
  cineTitle(cx, t, ['RIGHT NOW?'], 86.9, 89.9, { ...q, size: 100, y: 760, color: P.goldHi, glow: 1 });"""
s = rep(s, old, new)
assert 'Episode 67' not in s
open(S + 'src/end68.js', 'w').write(s)

# ---- subtitles
s = open(S + 'src/subs67.js').read()
s = s.replace("subs67.json", "subs68.json").replace("Episode 67", "Episode 68")
open(S + 'src/subs68.js', 'w').write(s)
if not os.path.exists(S + 'src/subs68.json'):
    open(S + 'src/subs68.json', 'w').write('[]')

# ---- build script
s = open(S + 'build67.sh').read()
s = s.replace('main67.js', 'main68.js').replace('bundle67.js', 'bundle68.js').replace('ep67.html', 'ep68.html').replace('Episode 67 - Exodus 17', 'Episode 68 - Exodus 18').replace('Episode 67', 'Episode 68')
open(S + 'build68.sh', 'w').write(s); os.chmod(S + 'build68.sh', 0o755)

# ---- debug scripts
os.makedirs('/home/claude/ep68_qc', exist_ok=True)
for n in ('dbg', 'dbgcam', 'camtry', 'sheet'):
    s = open(S + n + '67.py').read()
    s = s.replace('ep67', 'ep68').replace('main67', 'main68')
    open(S + n + '68.py', 'w').write(s)
print('ok')
