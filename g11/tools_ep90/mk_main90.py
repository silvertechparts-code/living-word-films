#!/usr/bin/env python3
# Builds g11/src/main90.js from main89.js (shared page machinery copied) plus the Ep90 shots and titles. No camera shake: the work is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep90')
from data90 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main89.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 89 - Exodus 39.', 'Episode 90 - Exodus 40.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s89.js'" % m, "'./%s90.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep90/cams90.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-7.9 first light on the camp, the LORD speaks to Moses, the plan of the dwelling is set out (40:1-2) | 7.9-17.8 the ark behind the veil, the table and the lampstand, the incense altar, the altar of burnt offering and the basin with water (40:3-8) | 17.8-26.8 the anointing, Aaron and his sons washed, dressed and anointed (40:9-15), Moses did just as the LORD had commanded (40:16) | 26.8-36.4 the tablets in the ark, the veil hung, the bread, the lamps and the incense (40:20-27) | 36.4-50.0 Moses finishes the work (40:33), the cloud covers the tent, the glory of the LORD fills the dwelling and Moses cannot enter (40:34-35) | 50.0-62.9 the cloud lifts and Israel sets out, cloud by day and fire by night in the sight of all Israel (40:36-38)\n"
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
# (lines, from, to); windows follow the word times of out_ep90 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 40'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.6, 2.3), (['THE FIRST DAY', 'OF THE', 'FIRST MONTH'], 2.4, 4.3), (['SET UP THE', 'DWELLING'], 4.5, 5.75), (['THE TENT', 'OF MEETING'], 5.8, 7.5),
 (['THE ARK'], 8.15, 9.2), (['BEHIND', 'THE VEIL'], 9.3, 10.2), (['THE TABLE'], 10.25, 10.9), (['THE LAMPSTAND'], 10.95, 12.7),
 (['THE ALTAR OF', 'OFFERING'], 12.85, 14.3), (['AT THE', 'ENTRANCE'], 14.35, 15.25), (['THE BASIN'], 15.4, 16.2), (['WITH WATER'], 16.25, 17.7),
 (['ANOINT IT ALL'], 17.95, 18.8), (['WASH'], 18.85, 19.7), (['DRESS AND', 'ANOINT AARON'], 19.75, 21.1), (['AND HIS SONS'], 21.15, 21.85), (['AS PRIESTS'], 21.9, 23.4),
 (['JUST AS THE LORD', 'COMMANDED HIM'], 23.85, 26.8),
 (['THE TABLETS', 'IN THE ARK'], 27.3, 29.0), (['HUNG', 'THE VEIL'], 29.05, 30.6),
 (['BREAD ON', 'THE TABLE'], 31.55, 33.0), (['LIT THE LAMPS'], 33.35, 34.3), (['BURNED', 'INCENSE'], 34.35, 36.0),
 (['MOSES FINISHED', 'THE WORK'], 36.75, 38.7), (['THE CLOUD'], 39.15, 40.0), (['COVERED', 'THE TENT'], 40.05, 41.6),
 (['THE GLORY', 'FILLS THE TENT'], 42.05, 44.6),
 (['MOSES COULD', 'NOT ENTER'], 45.25, 47.2), (['THE CLOUD', 'RESTED ON IT'], 47.5, 50.0),
 (['THE CLOUD', 'LIFTED'], 50.85, 52.4), (['ISRAEL', 'SET OUT'], 52.6, 54.0), (['BY DAY', 'THE CLOUD'], 54.1, 55.35), (['BY NIGHT', 'FIRE'], 55.45, 57.0),
 (['IN THE SIGHT', 'OF ALL ISRAEL'], 57.1, 59.6)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['EVERYTHING', 'IN PLACE'], 62.6, 64.4), (['AS COMMANDED'], 64.5, 65.6), (['THEN THE', 'GLORY CAME'], 65.85, 67.7),
 (['THEY DID NOT', 'MAKE THE GLORY'], 68.25, 70.3), (['THEY MADE A', 'PLACE FOR IT'], 70.45, 72.3),
 (['ALL YOU CAN DO', 'IS PREPARE'], 72.7, 74.8), (['SHOW UP'], 74.95, 75.8), (['SET THINGS', 'IN ORDER'], 75.85, 77.4),
 (['WAIT FOR', 'THE CLOUD'], 77.95, 79.5), (['MOVE WHEN', 'IT MOVES'], 79.55, 81.5)]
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
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 90', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 40', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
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
bad = [l[:100] for l in out.split('\n') if 'Episode 89' in l or 'Exodus 39' in l or 'EPISODE 89' in l or 'EXODUS 39' in l or '89.js' in l]
assert not bad, bad
open(SRC + 'main90.js', 'w').write(out)
print('main90.js', len(out), 'shots', NS)
