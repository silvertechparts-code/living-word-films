#!/usr/bin/env python3
# Builds g11/src/main76.js from main75.js (shared page machinery copied) plus the Ep76 shots and titles. No camera shake: the tent is described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep76')
from data76 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main75.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 75 - Exodus 25.', 'Episode 76 - Exodus 26.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s75.js'" % m, "'./%s76.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the pattern is given calmly: no camera shake", "const SHAKE = t => [0, 0];   // the tent is described calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep76/cams76.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.9 the LORD described the tent itself (26:1) | 2.9-10.2 ten sheets of fine linen with violet, purple and scarlet yarn and cherubim woven in (26:1-6) | 10.2-17.7 eleven sheets of goat hair and coverings of red-dyed rams' skins (26:7-14) | 17.7-25.6 upright frames of acacia wood overlaid with gold on silver bases, held by bars (26:15-29) | 25.6-31.3 set up the tent as shown on the mountain (26:30) | 31.3-45.2 the veil on four gold-covered columns divides the holy place from the holy of holies (26:31-33) | 45.2-54.1 the ark with its cover, the table on the north side and the lampstand on the south (26:34-35) | 54.1-62.9 the screen for the entrance on five gold-covered columns (26:36-37)\n"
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
REF = 'EXODUS 26'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE TENT', 'ITSELF'], 0.55, 2.55), (['TEN SHEETS', 'OF FINE LINEN'], 3.15, 4.7), (['VIOLET, PURPLE', 'AND SCARLET'], 5.1, 7.3), (['CHERUBIM', 'WOVEN IN'], 7.95, 9.5),
 (['ELEVEN SHEETS', 'OF GOAT HAIR'], 10.5, 13.0), (['AND OVER', 'THAT'], 13.45, 14.2), (['RED-DYED', "RAMS' SKINS"], 14.6, 16.7),
 (['FRAMES OF', 'ACACIA WOOD'], 18.1, 19.9), (['OVERLAID', 'WITH GOLD'], 20.15, 21.3), (['SILVER', 'BASES'], 21.7, 23.1), (['HELD TOGETHER', 'BY BARS'], 23.5, 25.0),
 (['SET UP', 'THE TENT'], 26.05, 27.5), (['AS SHOWN ON', 'THE MOUNTAIN'], 27.6, 29.2), (['THE LORD SAID'], 29.65, 30.6),
 (['INSIDE,', 'A VEIL'], 31.45, 32.7), (['VIOLET, PURPLE', 'AND SCARLET'], 32.8, 34.9), (['CHERUBIM', 'WOVEN IN'], 35.05, 36.5), (['FOUR GOLD', 'COLUMNS'], 36.8, 39.0),
 (['THE VEIL', 'WILL DIVIDE'], 39.85, 41.0), (['THE HOLY', 'PLACE'], 41.05, 41.95), (['FROM THE', 'HOLY OF HOLIES'], 42.0, 43.4), (['THE INNERMOST', 'ROOM'], 43.55, 44.9),
 (['BEHIND IT,', 'THE ARK'], 45.55, 47.0), (['WITH ITS', 'COVER'], 47.6, 48.45), (['OUTSIDE IT'], 48.95, 49.75), (['THE TABLE', 'ON THE NORTH'], 50.1, 51.6), (['THE LAMPSTAND', 'ON THE SOUTH'], 51.7, 53.4),
 (['AT THE', 'ENTRANCE'], 54.35, 55.2), (['A SCREEN'], 55.3, 56.05), (['VIOLET, PURPLE,', 'SCARLET, LINEN'], 56.1, 58.85), (['FIVE GOLD', 'COLUMNS'], 59.1, 61.3)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['THE TENT HAD', 'TWO ROOMS'], 63.4, 64.7), (['A VEIL', 'BETWEEN THEM'], 64.9, 66.5), (['CLOSE ENOUGH', 'TO DWELL'], 68.35, 70.2), (['AMONG HIS', 'PEOPLE'], 70.25, 71.1), (['HOLY ENOUGH', 'FOR REVERENCE'], 71.3, 73.9),
 (['WE FORGET', 'HOW NEAR'], 75.85, 77.3), (['OR HOW', 'HOLY'], 77.75, 79.2), (['COME NEAR', 'WITH TRUST'], 81.05, 82.2), (['AND WITH', 'WONDER'], 82.3, 83.7)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 76', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 26', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 75' in l or 'Exodus 25' in l or 'EPISODE 75' in l or 'EXODUS 25' in l or '75.js' in l]
assert not bad, bad
open(SRC + 'main76.js', 'w').write(out)
print('main76.js', len(out), 'shots', NS)
