#!/usr/bin/env python3
# Builds g11/src/main89.js from main88.js (shared page machinery copied) plus the Ep89 shots and titles. No camera shake: the work is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep89')
from data89 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main88.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 88 - Exodus 38.', 'Episode 89 - Exodus 39.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s88.js'" % m, "'./%s89.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep89/cams89.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-7.45 the skilled workers and Aaron, Moses (39:1) | 7.45-25.15 the ephod of gold thread, colored yarns and fine linen, the two onyx stones, the breastpiece with twelve gems (39:2-21) | 25.15-37.75 the robe with pomegranates and golden bells, the tunics, turbans and sashes, the gold plate Sacred to the LORD (39:22-31) | 37.75-53.7 the work is finished and all is brought to Moses: the tent, the ark, the table, the lampstand, the altars, the basin, the garments (39:32-41) | 53.7-62.9 Moses inspects the work and blesses them (39:42-43)\n"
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
# (lines, from, to); windows follow the word times of out_ep89 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 39'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
# (lines, from, to[, options]); windows follow the word times of out_ep89 (forced alignment, vo/align/align_ep.py) + PLACE. In the list of the finished work (d1) the groups alternate between two heights so that neighbours can overlap in time; those have no reference line (ref False)
S_ = [(['SKILLED', 'WORKERS'], 0.95, 2.3), (['SACRED', 'GARMENTS'], 2.35, 3.65), (['FOR AARON'], 3.7, 4.55), (['JUST AS THE LORD', 'COMMANDED MOSES'], 4.6, 7.4),
 (['THE EPHOD'], 7.55, 8.65), (['WOVEN OF', 'GOLD THREAD'], 8.7, 10.0), (['COLORED YARNS'], 10.05, 11.1), (['FINE LINEN'], 11.15, 12.4), (['ON ITS SHOULDERS'], 12.6, 13.85), (['ONYX STONES'], 13.9, 14.9),
 (['ENGRAVED WITH', 'THE NAMES'], 14.95, 16.45), (["OF ISRAEL'S SONS"], 16.5, 18.2),
 (['THE BREASTPIECE'], 18.45, 19.25), (['TWELVE GEMS'], 19.3, 20.2), (['IN FOUR ROWS'], 20.25, 21.55), (['ONE FOR EACH', 'TRIBE'], 21.65, 23.1), (['EACH ENGRAVED', 'WITH A NAME'], 23.3, 25.0),
 (['THE ROBE'], 25.3, 26.45), (['OF VIOLET'], 26.5, 27.35), (['POMEGRANATES'], 27.55, 28.55), (['GOLDEN BELLS'], 28.65, 29.55), (['AROUND ITS HEM'], 29.6, 30.9),
 (['TUNICS'], 31.4, 32.1), (['TURBANS'], 32.15, 32.75), (['SASHES'], 32.8, 33.45), (['A PURE GOLD', 'PLATE'], 33.55, 34.7), (['ENGRAVED'], 34.75, 35.8), (['SACRED TO', 'THE LORD'], 35.9, 37.7),
 (['ALL THE WORK'], 38.0, 38.95), (['ON THE TENT', 'OF MEETING'], 39.0, 40.35), (['FINISHED'], 40.4, 41.35), (['THE ISRAELITES'], 41.45, 42.75), (['JUST AS THE LORD', 'COMMANDED MOSES'], 42.8, 45.3),
 (['THEY BROUGHT', 'EVERYTHING'], 46.2, 47.05), (['TO MOSES'], 47.1, 48.2),
 (['THE TENT', 'THE ARK'], 48.3, 50.05, {'y': 300, 'stag': .72, 'ref': False}), (['THE TABLE', 'THE LAMPSTAND'], 49.5, 51.45, {'y': 540, 'stag': .66, 'ref': False}),
 (['THE ALTARS', 'THE BASIN'], 50.95, 52.85, {'y': 300, 'stag': .78, 'ref': False}), (['THE GARMENTS'], 52.35, 53.7, {'y': 540, 'ref': False}),
 (['MOSES INSPECTED', 'THE WORK'], 53.8, 55.75, {'stag': .55}), (['IT WAS DONE', 'JUST AS COMMANDED'], 55.9, 58.4, {'stag': .6}), (['AND MOSES', 'BLESSED THEM'], 58.55, 60.45, {'stag': .6})]
STORY = [(x[0], x[1], x[2], REF, sz(x[0]), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['AGAIN AND', 'AGAIN'], 62.55, 63.75), (['THE CHAPTER', 'SAYS IT'], 63.85, 65.25), (['JUST AS THE LORD', 'COMMANDED MOSES'], 65.35, 68.1),
 (['THEY DID', 'THE WORK'], 69.25, 70.15), (['AS IT WAS GIVEN'], 70.2, 71.7),
 (['MOSES LOOKED', 'OVER IT ALL'], 72.7, 74.9), (['HE BLESSED', 'THEM'], 75.0, 76.9),
 (['FINISH WELL'], 77.45, 78.5), (['BLESS THE', 'GOOD WORK'], 78.6, 80.1), (['YOU SEE IN', 'OTHER PEOPLE'], 80.15, 82.2)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 89', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 39', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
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
bad = [l[:100] for l in out.split('\n') if 'Episode 88' in l or 'Exodus 38' in l or 'EPISODE 88' in l or 'EXODUS 38' in l or '88.js' in l]
assert not bad, bad
open(SRC + 'main89.js', 'w').write(out)
print('main89.js', len(out), 'shots', NS)
