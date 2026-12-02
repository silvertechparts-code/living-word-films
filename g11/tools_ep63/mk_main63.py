#!/usr/bin/env python3
# Builds g11/src/main63.js from main62.js (shared page machinery copied) plus the Ep63 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main62.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 62 - Exodus 12.', 'Episode 63 - Exodus 13.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s62.js'" % m, "'./%s63.js'" % m)
exec(open('/home/claude/g11/tools_ep63/cams63.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.9, b1 15.2, b2 22.4, c1 28.0, c2 36.0, d1 44.6, d2 52.8, h1 61.8, h2 66.8, h3 72.9, h4 78.4, i 85.3\n"
 "// phases of the world: 0-7.6 the LORD speaks to Moses, the people gather | 7.6-14.6 Moses tells them to remember | 14.6-27 the family at its table, the bread, the child who asks, the sign | 27-34.4 the fork, the short road not taken | 34.4-44.6 the wilderness road, the bones of Joseph | 44.6-51.8 Etham, the pillar of cloud | 51.8-60.6 night, the pillar of fire\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [51.5, .5], [52.5, .62], [60, .62]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [14.4, .5], [14.7, .58], [26.9, .58], [27.2, .5], [51.6, .5], [51.9, .62], [60, .62]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['lord', 'firstborn', 'speaks', 'hand', 'bread', 'son', 'father', 'sign', 'family', 'fork', 'behind', 'column', 'chest', 'front', 'etham', 'cloud', 'night', 'face', 'never', 'wide']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep63 + PLACE63); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 13'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['SET APART', 'EVERY FIRSTBORN'], 2.5, 4.9), (['PEOPLE AND', 'ANIMALS'], 5.3, 6.8),
 (['REMEMBER', 'THIS DAY'], 9.6, 10.7), (['OUT OF', 'SLAVERY'], 11.2, 12.6), (['A STRONG', 'HAND'], 12.9, 14.1),
 (['UNLEAVENED', 'BREAD'], 15.5, 17.2), (['WHEN YOUR SON', 'ASKS WHY'], 17.8, 19.1), (['TELL HIM WHAT', 'THE LORD DID'], 19.5, 21.1),
 (['A SIGN ON', 'YOUR HAND'], 22.5, 23.9), (['A REMINDER ON', 'YOUR FOREHEAD'], 24.4, 25.9),
 (['NOT BY THE', 'SHORT ROAD'], 29.0, 31.4), (['IN CASE OF WAR'], 32.1, 33.4), (['TURN BACK'], 33.5, 34.3),
 (['THE WILDERNESS', 'ROAD'], 36.1, 37.6), (['TOWARD THE', 'RED SEA'], 37.8, 39.0), (['THE BONES', 'OF JOSEPH'], 39.7, 42.0),
 (['CAMPED AT', 'ETHAM'], 45.0, 46.4), (['A PILLAR OF', 'CLOUD BY DAY'], 49.0, 51.2),
 (['A PILLAR', 'OF FIRE'], 53.0, 55.2), (['TO GIVE', 'THEM LIGHT'], 55.55, 56.3), (['IT NEVER LEFT', 'ITS PLACE'], 57.0, 58.3)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['NOT THE', 'SHORT WAY'], 62.6, 64.0), (['THE LONGER', 'ROAD'], 64.55, 65.6), (['WAR MIGHT', 'TURN THEM BACK'], 67.6, 69.2),
 (['YOUR ROAD', 'IS LONGER'], 73.3, 74.4), (['THAN YOU', 'PLANNED'], 74.5, 75.4),
 (['A LONGER ROAD', 'IS NOT LOST'], 78.7, 80.5), (['THE LORD WENT', 'BEFORE THEM'], 81.1, 82.5), (['DAY AND', 'NIGHT'], 82.6, 83.6)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 63', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 13', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main63.js', 'w').write(out)
print('main63.js', len(out), 'shots', NS)
