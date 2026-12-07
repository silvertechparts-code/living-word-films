#!/usr/bin/env python3
# Builds g11/src/main84.js from main81.js (shared page machinery copied) plus the Ep84 shots and titles. No camera shake: the scene is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep84')
from data84 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main81.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 81 - Exodus 31.', 'Episode 84 - Exodus 34.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s81.js'" % m, "'./%s84.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep84/cams84.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.1 the LORD tells Moses (34:1) | 2.1-4.9 Moses cuts two stone tablets like the first ones (34:1-4) | 4.9-8.0 he climbs Mount Sinai alone with them (34:2-4) | 8.0-13.8 the LORD comes down in a cloud, stands with him and passes before him (34:5-6) | 13.8-23.0 he proclaims his name: merciful and gracious, slow to anger, abounding in love and fidelity (34:6-7) | 23.0-29.7 forgiving wickedness, rebellion and sin, yet not declaring the guilty guiltless (34:7) | 29.7-38.3 Moses bows to the ground: go with us, forgive us, take us as your own (34:8-9) | 38.3-45.5 the LORD: I will make a covenant, wonders in all the earth (34:10) | 45.5-53.0 forty days and forty nights; the words of the covenant on the tablets (34:28) | 53.0-62.9 Moses comes down, his face radiant, he does not know it, the people are afraid to come near (34:29-30)\n"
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
# (lines, from, to); windows follow the word times of out_ep84 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 34'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 2.0), (['CUT TWO', 'STONE TABLETS'], 2.4, 4.0), (['LIKE THE', 'FIRST ONES'], 4.0, 4.85), (['COME UP', 'MOUNT SINAI'], 5.15, 6.4), (['ALONE'], 6.45, 7.0),
 (['THE LORD CAME', 'DOWN IN A CLOUD'], 8.15, 9.95), (['HE STOOD', 'WITH MOSES'], 10.3, 11.5), (['AND PASSED', 'BEFORE HIM'], 11.6, 12.8),
 (['HE PROCLAIMED'], 14.0, 14.75), (['THE LORD,', 'THE LORD'], 15.2, 16.35), (['GRACIOUS', 'AND MERCIFUL'], 16.85, 18.2), (['SLOW TO ANGER'], 18.4, 19.5), (['ABOUNDING IN LOVE', 'AND FIDELITY'], 19.9, 21.95),
 (['HE FORGIVES', 'WICKEDNESS'], 23.1, 24.3), (['REBELLION', 'AND SIN'], 24.6, 25.8), (['DOES NOT DECLARE', 'THE GUILTY', 'GUILTLESS'], 26.3, 28.65),
 (['MOSES BOWED', 'TO THE GROUND'], 29.85, 31.4), (['GO WITH US'], 31.85, 32.9), (['A STIFF-NECKED', 'PEOPLE'], 33.1, 34.7), (['FORGIVE US'], 35.15, 35.9), (['TAKE US', 'AS YOURS'], 36.05, 37.3),
 (['I WILL MAKE', 'A COVENANT'], 39.75, 41.0), (['WONDERS', 'IN ALL THE EARTH'], 41.4, 44.4),
 (['FORTY DAYS'], 46.65, 47.55), (['FORTY NIGHTS'], 47.65, 48.55), (['THE WORDS OF', 'THE COVENANT'], 49.15, 50.4), (['WRITTEN ON', 'THE TABLETS'], 50.45, 52.0),
 (['HIS FACE', 'WAS RADIANT'], 54.1, 55.6), (['HE DID NOT', 'KNOW IT'], 55.85, 57.1), (['THE PEOPLE', 'WERE AFRAID'], 57.65, 58.7), (['TO COME NEAR'], 58.75, 59.5)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['AFTER THE', 'GOLDEN CALF'], 62.45, 64.2), (['WHEN GOD', 'SPOKE HIS NAME'], 64.3, 65.8), (['IT WAS', 'NOT ANGER'], 65.85, 67.0),
 (['GRACIOUS', 'AND MERCIFUL'], 67.85, 69.45), (['SLOW TO ANGER'], 69.75, 70.9), (['ABOUNDING', 'IN LOVE'], 70.9, 72.1),
 (['YOU CARRY', 'A FAILURE'], 73.1, 74.6), (['YOU THINK GOD', 'IS ANGRY'], 74.8, 76.7),
 (['COME BACK', 'TO THE GOD'], 78.05, 79.6), (['WHO DESCRIBES', 'HIMSELF THIS WAY'], 79.7, 81.2)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 84', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 34', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
OLDM = 'const MIST = [[0, 0], [58.8, 0], [60.4, .5], [61.6, 0], [90, 0]];'
assert out.count(OLDM) == 1
out = out.replace(OLDM, 'const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];')   # the mist covers the story -> reflection cross-fade (61.2-62.8)
bad = [l[:100] for l in out.split('\n') if 'Episode 81' in l or 'Exodus 31' in l or 'EPISODE 81' in l or 'EXODUS 31' in l or '81.js' in l]
assert not bad, bad
open(SRC + 'main84.js', 'w').write(out)
print('main84.js', len(out), 'shots', NS)
