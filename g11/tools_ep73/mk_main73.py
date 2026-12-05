#!/usr/bin/env python3
# Builds g11/src/main73.js from main72.js (shared page machinery copied) plus the Ep73 shots and titles. No camera shake: the laws are given calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep73')
from data73 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main72.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 72 - Exodus 22.', 'Episode 73 - Exodus 23.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s72.js'" % m, "'./%s73.js'" % m)
a = head.index('let CURT = 0;'); b = head.index('function setCamera(keys, lt, smoothCam, nearO) {')
head = head[:a] + "let CURT = 0;\nconst SHAKE = t => [0, 0];   // the laws are given calmly: no camera shake\n" + head[b:]
exec(open('/home/claude/g11/tools_ep73/cams73.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-7.6 the laws go on: do not repeat a false report, do not follow the crowd in doing wrong (23:1-2) | 7.6-14.0 justice for the poor in court, no bribe (23:3,6,8) | 14.0-23.6 the enemy's ox or donkey that wanders is brought back, the one collapsed under its load is helped (23:4-5) | 23.6-31.2 the foreigner is not oppressed, for Israel was a foreigner in Egypt (23:9) | 31.2-39.8 six years sow and harvest, the seventh the land lies fallow for the poor (23:10-11) | 39.8-46.3 six days work, the seventh rest for animals, servants and foreigners (23:12) | 46.3-55.4 three pilgrim feasts a year: Unleavened Bread, the harvest, the Ingathering (23:14-16) | 55.4-62.9 the LORD sends an angel before Israel to guard them on the way; listen to him (23:20-21): the same light on all of them\n"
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
# (lines, from, to); windows follow the word times of out_ep73 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 23'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LAWS GO ON'], 0.45, 1.5), (['A FALSE', 'REPORT'], 2.35, 3.62), (['NOT WITH', 'THE CROWD'], 4.1, 5.25), (['IN DOING', 'WRONG'], 5.4, 6.45),
 (['DO NOT', 'TWIST JUSTICE'], 8.35, 9.5), (['AGAINST', 'THE POOR'], 9.55, 10.4), (['IN COURT'], 10.45, 11.2), (['NEVER TAKE', 'A BRIBE'], 11.4, 12.9),
 (["YOUR ENEMY'S", 'OX OR DONKEY'], 15.25, 16.9), (['WANDERING'], 17.0, 17.7), (['BRING IT', 'BACK'], 17.95, 18.7), (['COLLAPSED', 'UNDER ITS LOAD'], 19.55, 20.95), (['HELP', 'LIFT IT'], 21.1, 22.4),
 (['DO NOT OPPRESS', 'A FOREIGNER'], 24.35, 25.5), (['YOU KNOW', 'WHAT IT IS'], 25.95, 27.4), (['YOU WERE', 'FOREIGNERS'], 27.55, 28.65), (['IN EGYPT'], 28.7, 29.8),
 (['SOW AND', 'HARVEST'], 31.55, 32.5), (['SIX YEARS'], 32.6, 33.45), (['THE SEVENTH', 'YEAR'], 34.0, 34.8), (['LET THE LAND', 'LIE FALLOW'], 34.9, 36.35), (['SO THE POOR', 'MAY EAT'], 36.5, 38.0),
 (['WORK', 'SIX DAYS'], 40.05, 40.95), (['REST ON', 'THE SEVENTH'], 41.15, 42.3), (['ANIMALS'], 42.95, 43.7), (['SERVANTS'], 43.78, 44.3), (['FOREIGNERS'], 44.45, 45.0), (['REFRESHED'], 45.35, 46.15),
 (['THREE TIMES', 'A YEAR'], 48.25, 49.15), (['A PILGRIM', 'FEAST'], 49.5, 50.5), (['UNLEAVENED', 'BREAD'], 51.0, 51.95), (['THE HARVEST'], 52.1, 52.8), (['THE', 'INGATHERING'], 53.1, 54.6),
 (['THE LORD', 'SAYS'], 55.95, 56.6), (['AN ANGEL', 'BEFORE YOU'], 57.25, 58.75), (['TO GUARD YOU', 'ON THE WAY'], 59.0, 60.2), (['LISTEN', 'TO HIM'], 60.65, 62.35)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(["GOD'S LAW"], 63.35, 64.45), (['HONESTY', 'WHEN IT COSTS YOU'], 64.55, 65.9), (['AND KINDNESS'], 66.35, 67.05), (['EVEN TO', 'AN ENEMY'], 67.1, 68.8),
 (['DO NOT FOLLOW', 'THE CROWD'], 70.3, 71.5), (['IN DOING', 'WRONG'], 71.6, 73.0),
 (['THE CROWD', 'TODAY'], 74.5, 75.5), (['A GROUP CHAT'], 75.7, 76.4), (['A TEAM'], 76.8, 77.5), (['A WORKPLACE'], 77.65, 78.8),
 (['STAY HONEST'], 80.65, 81.35), (['STAY KIND'], 81.4, 82.35), (['TAKE YOUR', 'DAY OF REST'], 82.55, 84.5)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 73', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 23', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if 'Episode 72' in l or 'Exodus 22' in l or 'EPISODE 72' in l or 'EXODUS 22' in l]
assert not bad, bad
open(SRC + 'main73.js', 'w').write(out)
print('main73.js', len(out), 'shots', NS)
