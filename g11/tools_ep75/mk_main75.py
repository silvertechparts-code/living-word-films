#!/usr/bin/env python3
# Builds g11/src/main75.js from main74.js (shared page machinery copied) plus the Ep75 shots and titles. No camera shake: the pattern is given calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep75')
from data75 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main74.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 74 - Exodus 24.', 'Episode 75 - Exodus 25.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s74.js'" % m, "'./%s75.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the covenant is made calmly: no camera shake", "const SHAKE = t => [0, 0];   // the pattern is given calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep75/cams75.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-8.0 the LORD tells Moses to ask the Israelites for gifts from everyone whose heart prompts them to give (25:1-2) | 8.0-16.4 the gifts: gold, silver, bronze, colored yarns, fine linen, acacia wood, oil, spices and precious stones (25:3-7) | 16.4-22.4 a sanctuary, that I may dwell in their midst, by the pattern shown (25:8-9) | 22.4-32.0 the ark of acacia covered with gold, rings and poles, the covenant inside (25:10-16) | 32.0-38.4 the gold cover and the two cherubim, wings spread over it (25:17-20) | 38.4-45.4 there I will meet you, from above the cover I will speak (25:21-22) | 45.4-52.2 the table and the bread of the Presence always before me (25:23-30) | 52.2-62.9 the lampstand of beaten gold with six branches and seven lamps, all by the pattern shown on the mountain (25:31-40)\n"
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
# (lines, from, to); windows follow the word times of out_ep74 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 25'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.55, 1.9), (['ASK FOR', 'GIFTS'], 2.3, 4.1), (['FROM EVERYONE'], 4.5, 5.2), (['WHOSE HEART', 'PROMPTS THEM'], 5.3, 7.0),
 (['GOLD, SILVER', 'AND BRONZE'], 8.25, 9.8), (['COLORED', 'YARNS'], 9.95, 10.8), (['FINE LINEN'], 10.9, 11.55), (['ACACIA WOOD'], 11.65, 12.6), (['LAMP OIL'], 12.7, 13.3), (['SPICES'], 13.4, 14.05), (['PRECIOUS', 'STONES'], 14.2, 15.5),
 (['LET THEM MAKE', 'A SANCTUARY'], 16.7, 18.2), (['THE LORD SAID'], 18.4, 19.15), (['THAT I MAY DWELL', 'IN THEIR MIDST'], 19.3, 21.5),
 (['AN ARK OF', 'ACACIA WOOD'], 22.7, 24.2), (['COVERED', 'IN GOLD'], 24.55, 25.5), (['INSIDE', 'AND OUT'], 25.6, 26.6), (['RINGS AND', 'POLES'], 26.95, 28.1), (['TO CARRY IT'], 28.15, 28.9), (['PLACE THE', 'COVENANT INSIDE'], 29.2, 30.9),
 (['A COVER OF', 'PURE GOLD'], 32.35, 33.7), (['TWO GOLDEN', 'CHERUBIM'], 34.05, 35.45), (['FACING EACH', 'OTHER'], 35.55, 36.45), (['WINGS SPREAD', 'OVER IT'], 36.8, 38.3),
 (['THERE I WILL', 'MEET YOU'], 39.65, 41.0), (['FROM ABOVE', 'THE COVER'], 41.9, 43.0), (['I WILL SPEAK', 'TO YOU'], 43.1, 44.5),
 (['A TABLE OF', 'ACACIA AND GOLD'], 45.7, 48.3), (['BREAD ON IT', 'ALWAYS'], 48.85, 50.2), (['BEFORE ME'], 50.3, 51.3),
 (['A LAMPSTAND OF', 'BEATEN GOLD'], 52.45, 54.4), (['SIX', 'BRANCHES'], 54.75, 55.8), (['SEVEN', 'LAMPS'], 55.9, 57.1), (['BUILD IT BY', 'THE PATTERN'], 57.4, 58.95), (['SHOWN ON', 'THE MOUNTAIN'], 59.1, 60.6)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['BEFORE GOD ASKED', 'FOR ANY GOLD'], 63.35, 65.2), (['HE SAID WHY'], 65.3, 66.2), (['THAT I MAY DWELL', 'IN THEIR MIDST'], 66.45, 68.4),
 (['NOT FAR', 'ABOVE THEM'], 70.25, 71.5), (['AMONG THEM'], 71.6, 72.7),
 (['GOD MAY FEEL', 'FAR AWAY'], 74.45, 76.4), (['THE TENT'], 76.95, 77.85), (['SO HE COULD', 'BE NEAR'], 77.95, 79.4),
 (['MAKE ROOM', 'FOR HIM'], 81.0, 82.8)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
allw = sorted([(x[1], x[2]) for x in STORY]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), allw
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 75', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 25', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 74' in l or 'Exodus 24' in l or 'EPISODE 74' in l or 'EXODUS 24' in l or '74.js' in l]
assert not bad, bad
open(SRC + 'main75.js', 'w').write(out)
print('main75.js', len(out), 'shots', NS)
