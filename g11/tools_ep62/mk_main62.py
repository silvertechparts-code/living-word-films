#!/usr/bin/env python3
# Builds g11/src/main62.js from main61.js (shared page machinery copied) plus the Ep62 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main61.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 61 - Exodus 11.', 'Episode 62 - Exodus 12.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s61.js'" % m, "'./%s62.js'" % m)
exec(open('/home/claude/g11/tools_ep62/cams62.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.9, b1 14.15, b2 22.2, c1 28.25, c2 36.1, d1 45.1, d2 52.5, h1 61.8, h2 66.8, h3 72.9, h4 78.4, i 85.3\n"
 "// phases of the world: 0-7.5 the month begins, the lamb | 7.5-14 twilight, the blood on the doorposts | 14-27 the meal and the LORD passing through | 28-35 Moses tells the elders, they bow, they stay in | 36-44 midnight, the wailing | 44-52 Pharaoh calls Moses and Aaron | 52-60.6 the departure from Rameses\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [7.4, .5], [7.6, .54], [13.9, .54], [14.1, .6], [60, .6]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['lord', 'lamb', 'lane', 'bowl', 'mark', 'table', 'dressed', 'faces', 'through', 'passover', 'elders', 'bowed', 'stayed', 'midnight', 'struck', 'wail', 'pharaoh', 'leave', 'flocks', 'left', 'six', 'children', 'east']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep62 + PLACE62); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 12'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THIS MONTH', 'BEGINS YOUR YEAR'], 1.8, 3.5), (['A SPOTLESS', 'LAMB'], 4.6, 6.9),
 (['AT', 'TWILIGHT'], 9.9, 10.9), (['THE BLOOD ON', 'THE DOORPOSTS'], 11.7, 13.4),
 (['UNLEAVENED', 'BREAD'], 16.9, 18.0), (['DRESSED', 'FOR TRAVEL'], 18.3, 19.4), (['THE LORD\'S', 'PASSOVER'], 19.8, 21.3),
 (['I WILL PASS', 'THROUGH EGYPT'], 22.3, 24.2), (['I WILL PASS', 'OVER YOU'], 26.1, 27.4),
 (['MOSES TOLD', 'THE ELDERS'], 28.4, 29.8), (['THEY BOWED LOW'], 30.3, 31.5), (['STAYED IN', 'UNTIL MORNING'], 33.6, 35.0),
 (['AT MIDNIGHT'], 36.2, 37.5), (['EVERY FIRSTBORN', 'IN EGYPT'], 38.7, 39.7), (['A LOUD', 'WAILING'], 40.1, 41.8), (['NO HOUSE', 'WITHOUT ITS DEAD'], 42.2, 43.9),
 (['PHARAOH CALLED', 'MOSES AND AARON'], 45.2, 47.3), (['LEAVE'], 47.9, 48.5), (['TAKE YOUR', 'FLOCKS TOO'], 49.8, 51.3),
 (['THEY LEFT', 'RAMESES'], 52.6, 54.2), (['SIX HUNDRED', 'THOUSAND MEN'], 54.8, 56.7), (['BESIDES CHILDREN'], 57.1, 58.4), (['A MIXED CROWD'], 58.5, 59.7)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['ISRAEL COULD NOT', 'SEE THE MORNING'], 62.0, 63.9), (['THEY MARKED', 'THEIR DOORS'], 67.0, 68.1), (['DRESSED FOR', 'THE ROAD'], 68.3, 69.4),
 (['TRUSTED A WORD', 'THEY COULD NOT TEST'], 69.6, 71.5),
 (['YOU MAY BE', 'WAITING TOO'], 73.0, 74.1), (['AN ANSWER,', 'A RESULT'], 74.35, 75.8), (['A WAY FORWARD'], 76.0, 77.0),
 (['DO WHAT IS', 'YOURS TO DO'], 78.5, 79.7), (['STAY READY'], 79.85, 81.0)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (390 if l == ['AT MIDNIGHT'] else 330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 62', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 12', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main62.js', 'w').write(out)
print('main62.js', len(out), 'shots', NS)
