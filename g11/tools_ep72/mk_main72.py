#!/usr/bin/env python3
# Builds g11/src/main72.js from main71.js (shared page machinery copied) plus the Ep72 shots and titles. No camera shake: the laws are given calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep72')
from data72 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main71.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 71 - Exodus 21.', 'Episode 72 - Exodus 22.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s71.js'" % m, "'./%s72.js'" % m)
a = head.index('let CURT = 0;'); b = head.index('function setCamera(keys, lt, smoothCam, nearO) {')
head = head[:a] + "let CURT = 0;\nconst SHAKE = t => [0, 0];   // the laws are given calmly: no camera shake\n" + head[b:]
exec(open('/home/claude/g11/tools_ep72/cams72.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-4.4 the LORD gives Moses more laws for his people (22:1) | 4.4-15.8 the thief pays back, the animals that graze and the fire that burns a neighbor's grain, the loss made good (22:1-6) | 15.8-23.4 goods left in care go missing, the oath before God (22:7-11) | 23.4-38.0 the foreigner, the widow and the orphan: the laws turn to those no one protects, the cry that the LORD hears (22:21-23) | 38.0-54.9 the loan without interest, the cloak taken as a pledge and returned before sunset (22:25-27) | 54.9-62.9 the cry of the poor man, the compassion of the LORD (22:27): the same light on all of them\n"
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
# (lines, from, to); windows follow the word times of out_ep72 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 22'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['AT SINAI'], 0.9, 2.0), (['MORE LAWS', 'FOR HIS PEOPLE'], 2.05, 3.9),
 (['A THIEF', 'MUST PAY BACK'], 4.5, 6.55),
 (['ANIMALS', 'GRAZE'], 8.05, 9.25), (['A NEIGHBOR\'S', 'FIELD'], 9.3, 10.45), (['A FIRE', 'SPREADS'], 10.95, 12.1), (['THE GRAIN', 'BURNS'], 12.15, 13.4), (['MAKE IT', 'GOOD'], 13.75, 15.4),
 (['GOODS LEFT', 'IN CARE'], 16.65, 18.3), (['GO MISSING'], 18.35, 19.3), (['HE SWEARS', 'BEFORE GOD'], 19.4, 20.95), (['HE DID NOT', 'TAKE THEM'], 21.0, 22.9),
 (['THE LAWS', 'TURN'], 24.1, 25.2), (['TO THOSE NO', 'ONE PROTECTS'], 25.25, 26.85), (['DO NOT', 'OPPRESS'], 27.4, 28.25), (['A FOREIGNER'], 28.3, 29.0), (['YOU WERE', 'FOREIGNERS'], 29.15, 30.25), (['IN EGYPT'], 30.3, 31.6),
 (['DO NOT', 'WRONG'], 33.05, 33.95), (['THE WIDOW'], 34.05, 34.7), (['THE ORPHAN'], 34.75, 35.55), (['IF THEY', 'CRY OUT'], 35.85, 36.95), (['SAYS', 'THE LORD'], 37.05, 37.95), (['I WILL', 'SURELY LISTEN'], 38.3, 40.0),
 (['LEND MONEY', 'TO THE POOR'], 41.45, 43.15), (['NO', 'INTEREST'], 43.55, 45.15),
 (['A CLOAK', 'AS A PLEDGE'], 47.15, 48.85), (['RETURN IT', 'BEFORE SUNSET'], 49.3, 50.75), (['HIS ONLY', 'COVERING'], 51.3, 52.6), (['FOR SLEEPING'], 52.65, 54.0),
 (['IF HE', 'CRIES OUT'], 55.15, 56.3), (['I WILL', 'LISTEN'], 56.7, 57.9), (['FOR I AM', 'COMPASSIONATE'], 58.35, 60.6)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['IN THE MIDDLE', 'OF THESE LAWS'], 63.45, 64.4), (['GOD STOPS'], 64.45, 65.3), (['A CLOAK'], 65.4, 65.95), (['A WIDOW'], 66.3, 66.85), (['A FOREIGNER'], 66.9, 68.2),
 (['HE LISTENS'], 69.7, 70.3), (['WHEN THE POWERLESS', 'CRY OUT'], 70.35, 72.4),
 (['SOMEONE NEAR YOU', 'IS UNSEEN'], 73.55, 75.4), (['THE NEW STUDENT'], 76.0, 76.75), (['THE LONELY', 'NEIGHBOR'], 76.8, 77.75), (['THE WORKER', 'NOBODY GREETS'], 78.05, 79.9),
 (['BE THE ONE', 'WHO NOTICES'], 81.65, 82.7), (['GOD', 'ALREADY HAS'], 83.0, 84.6)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 72', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 22', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 71' in l or 'Exodus 21' in l]
assert not bad, bad
open(SRC + 'main72.js', 'w').write(out)
print('main72.js', len(out), 'shots', NS)
