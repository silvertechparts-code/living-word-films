#!/usr/bin/env python3
# Builds g11/src/main77.js from main76.js (shared page machinery copied) plus the Ep77 shots and titles. No camera shake: the court is described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep77')
from data77 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main76.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 76 - Exodus 26.', 'Episode 77 - Exodus 27.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s76.js'" % m, "'./%s77.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the tent is described calmly: no camera shake", "const SHAKE = t => [0, 0];   // the court is described calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep77/cams77.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.3 the LORD told Moses (27:1) | 2.3-9.5 the altar of acacia wood, a horn at each corner, covered in bronze (27:1-2) | 9.5-16.5 the utensils, all of bronze (27:3) | 16.5-22.2 the grating, the rings and the poles (27:4-7) | 22.2-27.2 hollow, of planks, as shown on the mountain (27:8) | 27.2-36.4 the court: hangings of fine linen on columns in bronze bases, with silver hooks (27:9-19) | 36.4-41.2 the curtain of the gate (27:16) | 41.2-44.8 the pegs of bronze (27:19) | 44.8-52.6 the oil of crushed olives for the lamp (27:20) | 52.6-62.9 Aaron and his sons tend the lamp from evening to morning (27:21), night\n"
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
# (lines, from, to); windows follow the word times of out_ep77 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 27'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD TOLD', 'MOSES'], 0.85, 2.25), (['AN ALTAR FOR', 'BURNT OFFERINGS'], 2.5, 4.3), (['OF ACACIA', 'WOOD'], 4.55, 5.65), (['A HORN AT', 'EACH CORNER'], 5.85, 7.3), (['COVERED', 'IN BRONZE'], 7.4, 8.8),
 (['POTS FOR', 'THE ASHES'], 9.85, 11.2), (['SHOVELS,', 'BASINS'], 11.7, 13.05), (['FORKS AND', 'FIRE PANS'], 13.15, 14.55), (['ALL OF', 'BRONZE'], 14.75, 16.0),
 (['A BRONZE', 'GRATING'], 17.1, 18.3), (['RINGS AND', 'POLES'], 18.5, 19.7), (['SO IT CAN', 'BE CARRIED'], 19.9, 21.5),
 (['MAKE IT HOLLOW', 'OUT OF PLANKS'], 22.5, 24.1), (['AS SHOWN ON', 'THE MOUNTAIN'], 24.5, 26.4),
 (['A COURTYARD', 'AROUND THE TENT'], 27.9, 29.5), (['HANGINGS OF', 'FINE LINEN'], 30.0, 31.85), (['COLUMNS IN', 'BRONZE BASES'], 31.95, 33.8), (['SILVER', 'HOOKS'], 34.3, 35.5),
 (['AT THE', 'ENTRANCE'], 36.65, 37.75), (['A CURTAIN'], 37.9, 38.5), (['VIOLET, PURPLE', 'AND SCARLET'], 38.6, 40.9), (['EVEN THE TENT', 'PEGS OF BRONZE'], 41.4, 43.5),
 (['THE ISRAELITES', 'BRING CLEAR OIL'], 45.1, 47.2), (['OF CRUSHED', 'OLIVES'], 47.3, 48.5), (['SO THE LAMPS', 'KEEP BURNING'], 48.8, 51.7),
 (['AARON AND', 'HIS SONS'], 52.95, 54.2), (['FROM EVENING', 'TO MORNING'], 54.4, 56.3), (['BEFORE', 'THE LORD'], 56.4, 57.4), (['A LASTING LAW', 'FOR GENERATIONS'], 57.5, 59.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['AARON AND', 'HIS SONS'], 63.4, 64.9), (['KEEP THE LAMPS', 'BURNING'], 65.0, 67.6), (['MOSTLY', 'UNSEEN'], 69.1, 70.2), (['IN THE QUIET', 'HOURS'], 70.3, 71.6),
 (['YOUR FAITHFUL', 'WORK'], 73.5, 75.6), (['THE EARLY', 'SHIFT'], 75.85, 76.65), (['THE LATE', 'STUDY'], 76.75, 77.75), (['A PRAYER', 'NOBODY KNOWS'], 77.85, 79.8),
 (['KEEP THE', 'LAMP LIT'], 81.45, 82.6), (['IT IS NOT', 'WASTED'], 82.7, 84.0)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 77', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 27', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 76' in l or 'Exodus 26' in l or 'EPISODE 76' in l or 'EXODUS 26' in l or '76.js' in l]
assert not bad, bad
open(SRC + 'main77.js', 'w').write(out)
print('main77.js', len(out), 'shots', NS)
