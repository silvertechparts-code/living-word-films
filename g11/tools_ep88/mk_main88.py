#!/usr/bin/env python3
# Builds g11/src/main88.js from main87.js (shared page machinery copied) plus the Ep88 shots and titles. No camera shake: the work is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep88')
from data88 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main87.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 87 - Exodus 37.', 'Episode 88 - Exodus 38.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s87.js'" % m, "'./%s88.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep88/cams88.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-8.9 the altar of acacia wood is covered in bronze, a horn at each corner (38:1-7) | 8.9-16.2 the basin and its stand of bronze, made from the mirrors of the women who served at the entrance of the tent of meeting (38:8) | 16.2-25.55 the court of fine linen hangings on columns with bronze bases and silver hooks (38:9-20) | 25.55-32.3 the accounts of the tent, at Moses' command, under Ithamar (38:21) | 32.3-43.9 Bezalel of Judah made all that the Lord commanded Moses; Oholiab of Dan, engraver and embroiderer (38:22-23) | 43.9-53.2 the gold of the offering, the silver of the census, a half-shekel from each man of twenty or older (38:24-28) | 53.2-60.0 the bronze of the offering: the altar, the pegs and the bases of the court (38:29-31) | 60.0-62.9 the finished work in a pool of light\n"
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
# (lines, from, to); windows follow the word times of out_ep88 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 38'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE ALTAR OF', 'BURNT OFFERINGS'], 0.55, 2.9), (['ACACIA WOOD'], 3.0, 4.3), (['COVERED', 'IN BRONZE'], 4.45, 5.95), (['A HORN AT EACH', 'OF FOUR CORNERS'], 6.25, 8.85),
 (['THE BRONZE', 'BASIN'], 9.6, 10.95), (['AND ITS STAND'], 11.0, 11.85), (['MADE FROM', 'MIRRORS'], 12.3, 13.5), (['OF THE WOMEN', 'WHO SERVED'], 13.55, 14.85), (['AT THE ENTRANCE', 'OF THE TENT'], 14.9, 16.7),
 (['A COURTYARD'], 18.7, 19.5), (['OF FINE LINEN', 'HANGINGS'], 19.55, 21.05), (['ON COLUMNS'], 21.6, 22.35), (['BRONZE BASES'], 22.4, 23.7), (['SILVER HOOKS'], 23.75, 24.7),
 (['THE ACCOUNTS', 'OF THE TENT'], 25.65, 27.2), (["AT MOSES'", 'COMMAND'], 27.3, 28.55), (['UNDER ITHAMAR'], 29.1, 29.85), (['SON OF AARON', 'THE PRIEST'], 30.0, 31.65),
 (['BEZALEL', 'OF JUDAH'], 32.55, 34.6), (['MADE ALL THAT', 'THE LORD COMMANDED'], 34.9, 36.85), (['MOSES'], 36.9, 37.75), (['OHOLIAB', 'OF DAN'], 38.2, 40.1), (['WORKED WITH HIM'], 40.45, 41.3), (['ENGRAVER'], 41.35, 42.15), (['EMBROIDERER'], 42.2, 43.05),
 (['THE GOLD'], 44.0, 44.95), (["THE PEOPLE'S", 'OFFERINGS'], 45.05, 46.3), (['THE SILVER', 'FROM THE CENSUS'], 47.25, 49.1), (['A HALF-SHEKEL'], 49.5, 50.4), (['FROM EACH MAN', 'TWENTY OR OLDER'], 50.7, 52.3),
 (['THE BRONZE', 'WAS GIVEN TOO'], 53.35, 55.0), (['IT ALL WENT', 'INTO THE ALTAR'], 55.4, 56.95), (['THE PEGS'], 57.15, 57.95), (['THE BASES', 'OF THE COURT'], 58.05, 59.4)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['THE BASIN', 'FROM MIRRORS'], 62.55, 64.95), (['OF WOMEN WHO', 'SERVED AT THE TENT'], 65.05, 67.05),
 (['A PERSONAL', 'THING'], 68.05, 69.65), (['NOW PART OF WHERE', 'THE PRIESTS WASHED'], 69.75, 71.4),
 (['YOUR TIME'], 73.0, 73.95), (['YOUR TALENT'], 74.05, 75.3), (['YOUR FAVORITE', 'THING'], 75.4, 76.8), (['COULD BECOME PART', 'OF SOMETHING BIGGER'], 76.9, 78.7),
 (['GIVE IT'], 79.8, 80.85), (['SEE WHAT', 'GOD MAKES'], 80.9, 82.1)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 88', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 38', 62.5, 68.3, 520, { size: 30, track: 12, color: P.cream });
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
bad = [l[:100] for l in out.split('\n') if 'Episode 87' in l or 'Exodus 37' in l or 'EPISODE 87' in l or 'EXODUS 37' in l or '87.js' in l]
assert not bad, bad
open(SRC + 'main88.js', 'w').write(out)
print('main88.js', len(out), 'shots', NS)
