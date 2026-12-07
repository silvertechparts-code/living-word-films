#!/usr/bin/env python3
# Builds g11/src/main85.js from main84.js (shared page machinery copied) plus the Ep85 shots and titles. No camera shake: the scene is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep85')
from data85 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main84.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 84 - Exodus 34.', 'Episode 85 - Exodus 35.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s84.js'" % m, "'./%s85.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep85/cams85.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-4.4 Moses gathers the whole Israelite community (35:1) | 4.4-8.0 these are the things the LORD has commanded (35:1) | 8.0-14.2 six days you shall work, the seventh is a holy day, a sabbath of complete rest (35:2-3) | 14.2-19.8 take up a contribution for the LORD from everyone whose heart prompts them (35:4-5) | 19.8-27.2 gold, silver and bronze, yarns, linen, goat hair, skins, acacia wood, oil, spices and gems (35:5-9) | 27.2-33.0 every skilled person among you is to come and make what the LORD has commanded (35:10-19) | 33.0-41.0 the people leave Moses; everyone whose heart and spirit moved them comes and brings a contribution (35:20-22) | 41.0-50.8 brooches, earrings, rings and necklaces of gold; the skilled women spin yarn, linen and goat hair (35:22-26) | 50.8-62.9 the LORD has singled out Bezalel and Oholiab, filled them with skill and given them the gift to teach (35:30-35)\n"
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
# (lines, from, to); windows follow the word times of out_ep85 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 35'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['MOSES', 'GATHERED'], 0.55, 1.55), (['THE WHOLE', 'COMMUNITY'], 1.6, 3.4), (['THE THINGS', 'THE LORD HAS', 'COMMANDED'], 5.0, 7.1),
 (['SIX DAYS', 'YOU SHALL WORK'], 8.15, 9.6), (['THE SEVENTH', 'IS A HOLY DAY'], 9.75, 11.6), (['A SABBATH OF', 'COMPLETE REST'], 11.85, 13.9),
 (['TAKE UP A', 'CONTRIBUTION'], 14.35, 15.85), (['FOR THE LORD'], 15.9, 16.75), (['EVERYONE WHOSE', 'HEART PROMPTS THEM'], 17.15, 19.4),
 (['GOLD, SILVER', 'AND BRONZE'], 20.1, 21.8), (['YARNS, LINEN,', 'GOAT HAIR, SKINS'], 21.85, 23.9), (['ACACIA WOOD'], 23.95, 25.0), (['OIL, SPICES', 'AND GEMS'], 25.05, 26.9),
 (['EVERY SKILLED', 'PERSON'], 27.6, 29.5), (['COME AND', 'MAKE WHAT THE', 'LORD COMMANDED'], 29.55, 32.3),
 (['THE PEOPLE', 'LEFT MOSES'], 33.15, 34.7), (['EVERYONE WHOSE', 'HEART AND SPIRIT', 'MOVED THEM'], 35.3, 37.85), (['CAME AND BROUGHT', 'A CONTRIBUTION'], 37.9, 40.3),
 (['MEN AND WOMEN', 'BROUGHT'], 41.0, 41.85), (['BROOCHES,', 'EARRINGS'], 41.9, 43.7), (['RINGS, NECKLACES', 'OF GOLD'], 43.75, 45.75),
 (['SKILLED WOMEN', 'SPUN YARN'], 46.25, 47.9), (['AND LINEN', 'BY HAND'], 47.95, 49.3), (['AND SPUN', 'GOAT HAIR'], 49.35, 50.55),
 (['THE LORD HAD', 'SINGLED OUT'], 52.5, 53.9), (['BEZALEL'], 53.97, 54.7), (['AND OHOLIAB'], 54.75, 55.8), (['FILLED THEM', 'WITH SKILL'], 56.15, 57.7), (['THE GIFT', 'TO TEACH'], 58.1, 59.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['EVERYONE BROUGHT', 'SOMETHING'], 62.45, 63.75), (['GOLD. YARN.', 'GEMS.'], 64.05, 65.95), (['SKILL.', 'HANDS.'], 66.0, 67.0),
 (['NO ONE', 'WAS FORCED'], 67.65, 69.1), (['THEY EACH GAVE'], 69.3, 70.3), (['AS THEIR HEARTS', 'MOVED THEM'], 70.4, 71.85),
 (['YOU THINK YOU', 'HAVE NOTHING'], 72.9, 74.35), (['THE WORK OF GOD', 'NEEDS'], 74.4, 75.95), (['BUT THE TENT', 'NEEDED SPINNERS'], 76.4, 78.4), (['AS MUCH AS', 'GOLDSMITHS'], 78.45, 80.0),
 (['GIVE WHAT', 'YOU HAVE'], 81.0, 81.95), (['WILLINGLY'], 82.0, 84.2)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 85', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 35', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 84' in l or 'Exodus 34' in l or 'EPISODE 84' in l or 'EXODUS 34' in l or '84.js' in l]
assert not bad, bad
open(SRC + 'main85.js', 'w').write(out)
print('main85.js', len(out), 'shots', NS)
