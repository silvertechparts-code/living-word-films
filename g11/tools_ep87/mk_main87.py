#!/usr/bin/env python3
# Builds g11/src/main87.js from main86.js (shared page machinery copied) plus the Ep87 shots and titles. No camera shake: the work is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep87')
from data87 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main86.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 86 - Exodus 36.', 'Episode 87 - Exodus 37.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s86.js'" % m, "'./%s87.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep87/cams87.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-8.8 Bezalel makes the ark of acacia wood and covers it with pure gold, inside and out, with a molding of gold (37:1-2) | 8.8-15.8 four gold rings are cast and poles of acacia covered in gold are made to carry it (37:3-5) | 15.8-23.2 the cover of pure gold and the two cherubim of beaten gold at its ends, of the same piece (37:6-8) | 23.2-30.1 the cherubim face each other, wings spread upward, shielding the cover, faces toward it (37:9) | 30.1-38.1 the table of acacia and pure gold with its dishes, cups, pitchers and bowls for drink offerings (37:10-16) | 38.1-46.1 the lampstand of beaten gold, one piece, six branches, almond blossoms, seven lamps (37:17-24) | 46.1-54.4 the altar of incense of acacia covered in gold, horns, rings and poles (37:25-28) | 54.4-62.9 a perfumer prepares the holy anointing oil and the pure fragrant incense (37:29); the ark in its pool of light\n"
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
# (lines, from, to); windows follow the word times of out_ep87 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 37'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['BEZALEL MADE', 'THE ARK'], 0.55, 1.8), (['OF ACACIA', 'WOOD'], 1.9, 2.9), (['COVERED WITH', 'PURE GOLD'], 3.1, 4.9), (['INSIDE', 'AND OUT'], 5.1, 6.6), (['A MOLDING', 'OF GOLD'], 6.95, 8.5),
 (['FOUR GOLD RINGS', 'CAST FOR IT'], 9.05, 11.3), (['POLES OF', 'ACACIA WOOD'], 11.65, 12.95), (['COVERED', 'IN GOLD'], 13.05, 14.25), (['MADE TO', 'CARRY IT'], 14.4, 15.8),
 (['A COVER OF', 'PURE GOLD'], 15.95, 18.0), (['TWO CHERUBIM'], 18.3, 19.4), (['OF BEATEN GOLD'], 19.5, 20.4), (['AT ITS ENDS'], 20.45, 21.4), (['FROM THE', 'SAME PIECE'], 21.5, 23.0),
 (['THE CHERUBIM', 'FACED EACH OTHER'], 23.5, 25.1), (['WINGS SPREAD', 'UPWARD'], 25.3, 26.7), (['SHIELDING', 'THE COVER'], 26.85, 28.05), (['THEIR FACES', 'TOWARD IT'], 28.3, 29.9),
 (['THE TABLE'], 30.3, 31.2), (['OF ACACIA', 'AND PURE GOLD'], 31.3, 33.2), (['DISHES AND', 'CUPS'], 33.75, 35.2), (['PITCHERS AND', 'BOWLS'], 35.25, 36.5), (['FOR DRINK', 'OFFERINGS'], 36.55, 38.0),
 (['THE LAMPSTAND'], 38.4, 39.5), (['FROM ONE PIECE', 'OF BEATEN GOLD'], 39.5, 41.4), (['SIX BRANCHES'], 41.8, 43.1), (['ALMOND', 'BLOSSOMS'], 43.2, 44.45), (['SEVEN LAMPS'], 44.65, 46.0),
 (['THE ALTAR', 'OF INCENSE'], 46.25, 47.6), (['MADE OF ACACIA'], 47.7, 49.15), (['COVERED IN GOLD'], 49.2, 50.7), (['HORNS AT', 'ITS CORNERS'], 50.85, 52.4), (['RINGS FOR', 'POLES'], 52.6, 54.0),
 (['A PERFUMER', 'PREPARED'], 54.6, 56.1), (['THE HOLY', 'ANOINTING OIL'], 56.15, 57.3), (['PURE, FRAGRANT', 'INCENSE'], 57.4, 59.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['GOLD. WOOD.', 'RINGS. POLES.'], 62.45, 64.9), (['EVERY PIECE', 'MADE BY HAND'], 65.0, 67.1),
 (['THE ARK', 'PIECE BY PIECE'], 67.45, 69.9), (['NOT IN ONE', 'FLASH OF', 'INSPIRATION'], 70.0, 72.7),
 (['MOST GOOD THINGS', 'ARE MADE THAT WAY'], 72.95, 75.2), (['ONE CAREFUL TASK', 'AFTER ANOTHER'], 75.4, 77.9),
 (["DO TODAY'S SMALL", 'PIECE WELL'], 78.15, 80.35), (['IT MAY BELONG', 'TO SOMETHING HOLY'], 80.5, 83.4)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 87', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 37', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 68.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 86' in l or 'Exodus 36' in l or 'EPISODE 86' in l or 'EXODUS 36' in l or '86.js' in l]
assert not bad, bad
open(SRC + 'main87.js', 'w').write(out)
print('main87.js', len(out), 'shots', NS)
