#!/usr/bin/env python3
# Builds g11/src/main91.js from main90.js (shared page machinery copied) plus the Ep91 shots and titles. No camera shake: the offerings are told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep91')
from data91 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main90.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 90 - Exodus 40.', 'Episode 91 - Leviticus 1.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s90.js'" % m, "'./%s91.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep91/cams91.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-6.2 the LORD calls Moses and speaks to him from the tent of meeting (1:1) | 6.2-14.4 Moses tells the Israelites; the herd and the flock (1:2) | 14.4-28.2 the male without blemish is led to the entrance, the hand laid on its head, accepted as atonement (1:3-4) | 28.2-37.2 the priests, Aaron's sons, present the blood, lay the wood and put fire on the altar (1:5-9) | 37.2-47.0 the gift from the flock, the turtledove and the young pigeon (1:10-17) | 47.0-62.9 everything is burned on the altar, a pleasing aroma to the LORD, every gift brought by one of the people (1:9, 1:13, 1:17)\n"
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
# (lines, from, to); windows follow the word times of out_ep91 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 1'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'CALLED MOSES'], 0.6, 2.3), (['FROM THE', 'TENT OF MEETING'], 3.25, 4.9), (['TELL THE', 'ISRAELITES'], 6.25, 7.6),
 (['AN OFFERING', 'TO THE LORD'], 8.6, 10.4), (['THE HERD'], 11.1, 11.9), (['OR THE FLOCK'], 12.0, 13.0),
 (['A MALE', 'WITHOUT BLEMISH'], 15.55, 17.1), (['THE ENTRANCE', 'OF THE TENT'], 17.3, 18.55), (['ACCEPTED'], 19.7, 20.9),
 (['HIS HAND', 'ON ITS HEAD'], 22.4, 23.75), (['ACCEPTED', 'FOR HIM'], 24.5, 25.55), (['ATONEMENT'], 25.7, 27.0),
 (['THE ANIMAL', 'IS SLAIN'], 28.3, 29.5), (['THE PRIESTS'], 29.9, 30.75), (["AARON'S SONS"], 30.85, 31.95), (['THE RITES'], 32.05, 33.0), (['AT THE ALTAR'], 33.1, 33.75),
 (['BLOOD'], 33.85, 34.38), (['WOOD'], 34.42, 34.95), (['AND FIRE'], 35.0, 36.3),
 (['A GIFT FROM', 'THE FLOCK'], 37.3, 38.3), (['A MALE', 'WITHOUT BLEMISH'], 39.1, 40.65), (['A BIRD', 'MAY BE OFFERED'], 41.25, 42.9), (['A TURTLEDOVE'], 43.3, 44.2), (['A YOUNG', 'PIGEON'], 44.5, 45.8),
 (['EACH OFFERING', 'IS BURNED'], 47.05, 48.35), (['ON THE ALTAR'], 48.4, 49.2), (['A PLEASING', 'AROMA'], 49.55, 50.75), (['TO THE LORD'], 50.8, 51.75),
 (['HERD, FLOCK', 'OR BIRDS'], 53.05, 54.85), (['EVERY GIFT', 'WAS BROUGHT'], 55.3, 56.45), (['BY ONE OF', 'THE PEOPLE'], 56.5, 57.65), (['EVERY GIFT WAS', 'FOR THE LORD'], 57.98, 59.95)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['THE WHOLE', 'OFFERING'], 62.6, 63.45), (['WENT UP', 'IN SMOKE'], 63.5, 64.6), (['ALL FOR GOD'], 64.75, 66.0),
 (['A HAND LAID', 'ON ITS HEAD'], 67.7, 69.3), (['HIS OWN GIFT'], 69.75, 71.1), (['AND IT WAS', 'ACCEPTED'], 71.2, 72.6),
 (['MAYBE WE', 'GIVE GOD'], 74.0, 75.5), (['WHAT IS LEFT', 'OF OUR DAY'], 75.55, 77.2),
 (['THE FIRST', 'AND THE BEST'], 78.55, 80.3), (['WITH AN', 'OPEN HAND'], 80.5, 82.0)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 91', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 1', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 67.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 90' in l or 'EPISODE 90' in l or 'EXODUS 40' in l or '90.js' in l]
assert not bad, bad
open(SRC + 'main91.js', 'w').write(out)
print('main91.js', len(out), 'shots', NS)
