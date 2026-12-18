#!/usr/bin/env python3
# Builds g11/src/main95.js from main94.js (shared page machinery copied) plus the Ep95 shots and titles. No camera shake: the sin offering is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep95')
from data95 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main94.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 94 - Leviticus 4.', 'Episode 95 - Leviticus 5.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s94.js'" % m, "'./%s95.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep95/cams95.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.5 the LORD spoke (5:1) | 2.5-10.9 a person who hears a public charge, could testify to it and does not, bears the guilt (5:1) | 10.9-19.1 a person who touches something unclean without realizing it, and later learns of it (5:2-3) | 19.1-26.8 a person who swears a rash oath and forgets it, and later learns of it (5:4) | 26.8-31.8 in each case he must confess (5:5) | 31.8-39.0 a female lamb as a sin offering, the priest makes atonement (5:6) | 39.0-46.0 two turtledoves or two pigeons (5:7) | 46.0-53.9 a tenth of an ephah of fine flour (5:11) | 53.9-62.9 in every case the priest makes atonement and he is forgiven (5:10, 5:13)\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .62], [60, .7]], LSC = [[0, .05], [60, .03]], LVG = [[0, .66], [60, .66]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = SHOT_IDS
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
assert 'CURT = t;' in REST2
# (lines, from, to); windows follow the word times of out_ep95 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 5'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'SPOKE'], 0.5, 1.8), (['SINS THAT BURDEN', 'THE CONSCIENCE'], 1.95, 3.9), (['HE HEARS A', 'PUBLIC CHARGE'], 4.5, 5.8), (['HE COULD', 'WITNESS'], 6.05, 7.2), (['BUT STAYS', 'SILENT'], 7.3, 8.5), (['HE BEARS', 'THE GUILT'], 8.75, 10.0),
 (['HE TOUCHES', 'SOMETHING UNCLEAN'], 11.3, 13.2), (['A CARCASS'], 13.9, 15.0), (['WITHOUT', 'REALIZING'], 15.55, 16.9), (['AND LATER', 'LEARNS OF IT'], 17.15, 18.5),
 (['A RASH', 'OATH'], 20.3, 21.85), (['TO DO GOOD', 'OR HARM'], 21.95, 23.5), (['AND FORGETS', 'IT'], 23.6, 24.6), (['LATER HE', 'LEARNS OF IT'], 24.75, 26.1),
 (['IN EACH', 'CASE'], 27.2, 28.2), (['HE MUST', 'CONFESS'], 28.25, 29.6), (['THE SIN HE', 'HAS COMMITTED'], 29.7, 31.2),
 (['A FEMALE LAMB', 'OR GOAT'], 33.6, 35.2), (['A SIN', 'OFFERING'], 35.4, 36.7), (['THE PRIEST MAKES', 'ATONEMENT'], 37.2, 38.9),
 (['HE CANNOT', 'AFFORD A LAMB'], 40.3, 41.7), (['TWO', 'TURTLEDOVES'], 42.9, 44.0), (['OR TWO', 'PIGEONS'], 44.05, 45.2),
 (['EVEN THAT IS', 'BEYOND HIM'], 46.3, 47.9), (['A TENTH OF', 'AN EPHAH'], 48.8, 50.2), (['FINE FLOUR'], 50.25, 51.4), (['NO OIL'], 51.6, 52.5), (['NO', 'FRANKINCENSE'], 52.6, 54.0),
 (['IN EVERY CASE'], 55.4, 56.5), (['THE PRIEST MAKES', 'ATONEMENT'], 56.55, 58.1), (['HE IS', 'FORGIVEN'], 58.3, 60.2)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['GOD ASKED'], 62.55, 63.4), (['SAY WHAT', 'THEY HAD DONE'], 63.9, 65.3), (['FORGIVENESS', 'WITHIN REACH'], 67.3, 69.0), (['A LAMB, TWO BIRDS,', 'A HANDFUL OF FLOUR'], 69.25, 72.5),
 (['SOMETHING', 'STILL UNSAID'], 73.9, 75.9), (['TOO BIG', 'TOO SHAMEFUL'], 76.4, 78.8), (['NAME IT', 'BEFORE GOD'], 80.3, 81.8), (['HE HAS MADE', 'A WAY'], 82.3, 83.9)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
for yy in set(x[5].get('y', 330 if len(x[0]) < 3 else 270) for x in STORY):
    allw = sorted([(x[1], x[2]) for x in STORY if x[5].get('y', 330 if len(x[0]) < 3 else 270) == yy]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), (yy, allw)
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size, o={}):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    y = o.get('y', y)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980%s }," % (str(list(l)), a, b, y, size, (', stag: %s' % o['stag']) if 'stag' in o else '')
tl = [T(x[0], x[1], x[2], x[4], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY if x[5].get('ref', True))
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1930 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 95', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 5', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 67.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 94' in l or 'EPISODE 94' in l or 'LEVITICUS 4\'' in l or '94.js' in l]
assert not bad, bad
open(SRC + 'main95.js', 'w').write(out)
print('main95.js', len(out), 'shots', NS)
