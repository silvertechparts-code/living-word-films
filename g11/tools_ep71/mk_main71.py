#!/usr/bin/env python3
# Builds g11/src/main71.js from main70.js (shared page machinery copied) plus the Ep71 shots and titles. No camera shake: the laws are given calmly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep71')
from data71 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main70.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 70 - Exodus 20.', 'Episode 71 - Exodus 21.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s70.js'" % m, "'./%s71.js'" % m)
a = head.index('let CURT = 0;'); b = head.index('function setCamera(keys, lt, smoothCam, nearO) {')
head = head[:a] + "let CURT = 0;\nconst SHAKE = t => [0, 0];   // the laws are given calmly: no camera shake\n" + head[b:]
exec(open('/home/claude/g11/tools_ep71/cams71.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-4.6 the LORD gives Moses laws to set before the people (21:1) | 4.6-20.05 the lane of Goshen: the slave goes free in the seventh year, the daughter sold as a slave, the master who withholds food, clothing or marriage rights (21:2-11) | 20.05-29.4 killing on purpose and by accident, the place of refuge, a quarrel and the healing (21:12-19) | 29.4-44.7 the slave and the rod (21:20-21), the pay for the loss of time | 44.7-56.7 the pregnant woman, life for life, eye for eye (21:22-25) | 56.7-62.9 the eye of the slave: he goes free (21:26-27)\n"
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
# (lines, from, to); windows follow the word times of out_ep71 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 21'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['AFTER THE', 'COMMANDMENTS'], 0.9, 2.0), (['THE LORD GAVE', 'MOSES LAWS'], 2.05, 3.6), (['LAWS FOR', 'THE PEOPLE'], 3.65, 4.8),
 (['A HEBREW', 'SLAVE'], 5.7, 6.5), (['SIX YEARS', 'OF SERVICE'], 6.55, 7.95), (['THEN FREE', 'IN THE SEVENTH'], 8.0, 9.3), (['OWING', 'NOTHING'], 9.35, 10.4),
 (['A DAUGHTER', 'SOLD AS A SLAVE'], 11.1, 12.55), (['NOT FREE', 'LIKE THE MEN'], 12.6, 14.1), (['IF HER MASTER', 'WITHHELD'], 14.45, 15.7), (['FOOD'], 15.75, 16.45), (['CLOTHING'], 16.5, 17.1), (['MARRIAGE', 'RIGHTS'], 17.15, 18.3), (['SHE COULD', 'LEAVE'], 18.4, 19.4),
 (['KILLED ON', 'PURPOSE'], 20.15, 21.3), (['HE WAS', 'TO DIE'], 21.35, 22.6), (['KILLED BY', 'ACCIDENT'], 22.95, 24.6), (['FLEE TO A', 'PLACE OF REFUGE'], 24.7, 26.65),
 (['A QUARREL', 'A MAN HURT'], 27.45, 29.2), (['THE ATTACKER', 'PAYS'], 29.55, 30.5), (['FOR HIS', 'LOST TIME'], 30.55, 31.65), (['AND FULL', 'HEALING'], 31.7, 32.6),
 (['A SLAVE DIES', 'UNDER THE ROD'], 33.4, 36.1), (['THE ACT IS', 'AVENGED'], 36.25, 37.95), (['ONE DAY', 'OR TWO'], 38.3, 40.3), (['THE MASTER', 'NOT PUNISHED'], 40.35, 42.0), (['THE SLAVE WAS', 'HIS PROPERTY'], 42.4, 44.0),
 (['MEN FIGHTING'], 44.8, 46.2), (['A PREGNANT', 'WOMAN'], 46.25, 47.2), (['SHE', 'MISCARRIED'], 47.25, 48.2), (['NO FURTHER', 'INJURY'], 48.25, 50.2), (['THE OFFENDER PAYS', 'WHAT HER HUSBAND', 'DEMANDS'], 50.45, 52.8),
 (['IF INJURY', 'FOLLOWED'], 53.1, 54.5), (['LIFE FOR', 'LIFE'], 54.65, 55.8), (['EYE FOR', 'EYE'], 55.85, 56.75),
 (['A MASTER', 'KNOCKS OUT'], 57.6, 59.2), (['EYE OR', 'TOOTH'], 59.25, 60.4), (['THE SLAVE', 'WENT FREE'], 60.45, 62.0)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['THESE LAWS', 'SET LIMITS'], 63.45, 64.8), (['WHERE PEOPLE', 'WERE OWNED'], 64.95, 66.7),
 (['JESUS CALLED FOR', 'DEEPER JUSTICE'], 67.85, 69.9), (['NO PERSON MAY BE', 'BOUGHT OR SOLD'], 70.3, 73.3),
 (['SOMEONE NEAR YOU', 'HAS LITTLE POWER'], 74.65, 76.5), (['A WORKER'], 76.85, 77.55), (['A STRANGER'], 77.65, 78.4), (['A CHILD'], 78.45, 79.2),
 (['NOTICE THEM'], 80.45, 81.3), (['TREAT THEM', 'WITH JUSTICE'], 81.35, 82.8)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 71', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 21', 63.4, 74.4, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 74.9, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
bad = [l[:100] for l in out.split('\n') if '70' in l and 'Episode 70' in l]
assert not bad, bad
open(SRC + 'main71.js', 'w').write(out)
print('main71.js', len(out), 'shots', NS)
