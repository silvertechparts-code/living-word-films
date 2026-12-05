#!/usr/bin/env python3
# Builds g11/src/main74.js from main73.js (shared page machinery copied) plus the Ep74 shots and titles. No camera shake: the covenant is made calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep74')
from data74 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main73.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 73 - Exodus 23.', 'Episode 74 - Exodus 24.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s73.js'" % m, "'./%s74.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
head = rep(head, "const SHAKE = t => [0, 0];   // the laws are given calmly: no camera shake", "const SHAKE = t => [0, 0];   // the covenant is made calmly: no camera shake")
exec(open('/home/claude/g11/tools_ep74/cams74.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-10.0 the LORD summons Moses with Aaron, Nadab, Abihu and seventy elders: worship at a distance, Moses alone comes near (24:1-2) | 10.0-16.4 Moses tells the people the LORD's words; they answer: we will do everything (24:3) | 16.4-23.3 Moses writes it down; at dawn he builds an altar with twelve pillars (24:4) | 23.3-29.0 the book of the covenant is read aloud; we will hear and do (24:7) | 29.0-35.4 the blood is sprinkled: the blood of the covenant (24:8) | 35.4-45.2 Moses, Aaron, Nadab, Abihu and the elders see the God of Israel, sapphire beneath his feet; they eat and drink (24:9-11) | 45.2-53.6 the LORD calls Moses up for the tablets; he goes with Joshua, Aaron and Hur stay (24:12-14) | 53.6-62.9 the cloud covers Sinai, the glory like a consuming fire; forty days and nights (24:15-18)\n"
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
REF = 'EXODUS 24'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.55, 1.75), (['COME UP', 'WITH AARON'], 2.0, 3.0), (['NADAB'], 3.04, 3.6), (['ABIHU'], 3.68, 4.3), (['SEVENTY', 'ELDERS'], 4.45, 5.4),
 (['WORSHIP FROM', 'A DISTANCE'], 5.95, 7.1), (['ONLY MOSES', 'COMES NEAR'], 7.55, 9.2),
 (['MOSES TELLS', 'THE PEOPLE'], 10.15, 11.3), (["THE LORD'S", 'WORDS'], 11.4, 12.45), (['THEY ANSWERED'], 13.05, 13.75), (['WE WILL DO', 'EVERYTHING'], 13.9, 15.7),
 (['MOSES WRITES', 'IT ALL DOWN'], 16.7, 18.0), (['AT DAWN'], 18.5, 19.05), (['HE BUILDS', 'AN ALTAR'], 19.1, 19.95), (['TWELVE', 'PILLARS'], 20.02, 20.95), (['ONE FOR EACH', 'TRIBE'], 21.3, 22.6),
 (['THE BOOK OF', 'THE COVENANT'], 23.6, 24.9), (['READ ALOUD'], 24.95, 25.65), (['THE PEOPLE', 'SAY'], 25.8, 26.8), (['WE WILL', 'HEAR AND DO'], 26.9, 28.4),
 (['MOSES SPRINKLES', 'THE BLOOD'], 29.25, 30.9), (['THE BLOOD OF', 'THE COVENANT'], 32.3, 34.0), (['THE LORD MAKES', 'IT WITH YOU'], 34.1, 35.35),
 (['MOSES', 'AND AARON'], 36.25, 37.2), (['NADAB', 'AND ABIHU'], 37.3, 38.7), (['THEY SAW', 'THE GOD OF ISRAEL'], 39.4, 40.8), (['SAPPHIRE', 'BENEATH HIS FEET'], 40.9, 42.4), (['THEY ATE', 'AND DRANK'], 42.9, 44.2),
 (['THE LORD CALLS', 'MOSES HIGHER'], 45.5, 47.1), (['STONE', 'TABLETS'], 47.5, 48.7), (['UP WITH', 'JOSHUA'], 49.3, 50.4), (['AARON AND HUR', 'STAY BEHIND'], 50.9, 52.5),
 (['THE CLOUD COVERS', 'MOUNT SINAI'], 53.9, 55.3), (['THE GLORY OF', 'THE LORD'], 55.65, 56.95), (['A CONSUMING', 'FIRE'], 57.1, 58.3), (['FORTY DAYS', 'AND NIGHTS'], 59.55, 61.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['MORE THAN', 'RULES'], 63.4, 65.4), (['A COVENANT'], 65.95, 66.85), (['SEALED', 'WITH BLOOD'], 67.1, 68.1), (['AND A', 'SHARED MEAL'], 68.2, 69.5),
 (['ISRAEL', 'ANSWERED'], 70.45, 71.5), (['WE WILL DO', 'EVERYTHING'], 71.65, 73.3),
 (['PROMISES ARE', 'EASY TO SAY'], 74.65, 76.2), (['HARD TO KEEP'], 76.3, 77.4), (['IN FRIENDSHIPS'], 77.6, 78.4), (['AND IN FAITH'], 78.5, 79.5),
 (["KEEP TODAY'S", 'PROMISE'], 80.85, 82.1), (['ASK', 'HIS HELP'], 82.2, 83.7)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 74', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 24', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 73' in l or 'Exodus 23' in l or 'EPISODE 73' in l or 'EXODUS 23' in l or '73.js' in l]
assert not bad, bad
open(SRC + 'main74.js', 'w').write(out)
print('main74.js', len(out), 'shots', NS)
