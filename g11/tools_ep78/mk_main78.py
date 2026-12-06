#!/usr/bin/env python3
# Builds g11/src/main78.js from main77.js (shared page machinery copied) plus the Ep78 shots and titles. No camera shake: the garments are described calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep78')
from data78 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main77.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 77 - Exodus 27.', 'Episode 78 - Exodus 28.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s77.js'" % m, "'./%s78.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the court is described calmly: no camera shake", "const SHAKE = t => [0, 0];   // the garments are described calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep78/cams78.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.3 the LORD told Moses (28:1) | 2.3-8.9 Aaron and his sons Nadab, Abihu, Eleazar and Ithamar are brought near (28:1) | 8.9-16.5 the workshop: skilled workers, the yarns of gold, violet, purple and scarlet and the fine linen (28:2-5) | 16.5-23.75 the ephod and the two onyx stones with six names on each (28:6-14) | 23.75-30.4 the breastpiece, twelve stones in four rows, each engraved with the name of a tribe (28:15-21) | 30.4-38.3 Aaron enters the holy place with the names over his heart (28:29-30) | 38.3-46.4 the hem of the robe, golden bells and pomegranates, the sound when he enters and leaves (28:31-35) | 46.4-51.5 the turban and the plate of pure gold: Sacred to the LORD (28:36-38) | 51.5-56.7 tunics, sashes and caps for his sons, for glory and splendor (28:39-41) | 56.7-62.9 the anointing and installing as priests (28:41-43), the court at night\n"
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
# (lines, from, to); windows follow the word times of out_ep78 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 28'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD TOLD', 'MOSES'], 0.5, 1.95), (['AARON AND', 'HIS SONS'], 2.3, 3.85), (['NADAB AND', 'ABIHU'], 3.9, 5.2), (['ELEAZAR AND', 'ITHAMAR'], 5.25, 6.85), (['TO SERVE AS', 'PRIESTS'], 6.95, 8.55),
 (['SKILLED', 'WORKERS'], 8.95, 10.1), (['SACRED GARMENTS', 'FOR AARON'], 10.2, 11.85), (['GOLD AND', 'VIOLET'], 12.05, 13.85), (['PURPLE AND', 'SCARLET'], 13.9, 15.15), (['FINE LINEN'], 15.2, 16.4),
 (['THE EPHOD'], 17.3, 18.3), (['TWO ONYX', 'STONES'], 18.45, 19.95), (['SIX NAMES', 'ON EACH'], 20.1, 21.95), (['THE SONS', 'OF ISRAEL'], 22.05, 23.5),
 (['THE BREASTPIECE'], 23.8, 24.7), (['TWELVE GEMS', 'IN FOUR ROWS'], 24.75, 26.9), (['ONE FOR', 'EACH TRIBE'], 27.0, 28.25), (['EACH NAME', 'ENGRAVED'], 28.3, 30.2),
 (['AARON ENTERS', 'THE SANCTUARY'], 30.55, 32.5), (['THE NAMES OVER', 'HIS HEART'], 32.9, 35.3), (['A CONSTANT', 'REMINDER'], 35.4, 37.15), (['BEFORE', 'THE LORD'], 37.25, 38.2),
 (['ON THE HEM', 'OF HIS ROBE'], 38.35, 39.7), (['GOLDEN BELLS'], 39.75, 41.25), (['ALTERNATE WITH', 'POMEGRANATES'], 41.3, 42.7), (['THE SOUND', 'IS HEARD'], 42.9, 44.1), (['WHEN HE ENTERS', 'AND LEAVES'], 44.15, 46.2),
 (['ON HIS TURBAN'], 46.45, 47.3), (['A PLATE OF', 'PURE GOLD'], 47.35, 49.0), (['SACRED TO', 'THE LORD'], 49.8, 51.3),
 (['HIS SONS', 'RECEIVE'], 51.6, 52.45), (['TUNICS'], 52.5, 53.2), (['SASHES AND', 'CAPS'], 53.25, 54.5), (['FOR GLORY', 'AND SPLENDOR'], 54.65, 56.15), (['ANOINTED AND', 'INSTALLED'], 57.2, 58.7), (['AS PRIESTS'], 58.75, 59.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['AARON CARRIED', 'ISRAEL'], 63.25, 64.4), (['ON HIS', 'SHOULDERS'], 64.5, 65.55), (['AND OVER', 'HIS HEART'], 65.65, 67.3), (['EACH NAME', 'ENGRAVED IN STONE'], 67.95, 70.0), (['CARRIED INTO', "GOD'S PRESENCE"], 70.45, 72.8),
 (['WHO DO YOU', 'CARRY TODAY?'], 73.75, 75.1), (['A STRUGGLING', 'FRIEND'], 75.25, 76.3), (['A SICK', 'RELATIVE'], 76.4, 77.3), (['FAMILY', 'FAR AWAY'], 77.4, 79.0),
 (['CARRY THEM', 'TO GOD'], 80.65, 81.65), (['BY NAME'], 81.7, 82.6), (['DO NOT PUT', 'THEM DOWN'], 82.7, 84.4)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 78', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 28', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 77' in l or 'Exodus 27' in l or 'EPISODE 77' in l or 'EXODUS 27' in l or '77.js' in l]
assert not bad, bad
open(SRC + 'main78.js', 'w').write(out)
print('main78.js', len(out), 'shots', NS)
