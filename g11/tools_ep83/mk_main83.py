#!/usr/bin/env python3
# Builds g11/src/main83.js from main81.js (shared page machinery copied) plus the Ep83 shots and titles. No camera shake: the scene is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep83')
from data83 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main81.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 81 - Exodus 31.', 'Episode 83 - Exodus 33.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s81.js'" % m, "'./%s83.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep83/cams83.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.9 the LORD tells Moses: go on (33:1) | 2.9-5.5 to the promised land (33:1-3) | 5.5-9.1 but I will not go with you, a stiff-necked people (33:3) | 9.1-15.4 the people mourn; no one wears ornaments (33:4-6) | 15.4-18.1 Moses pitches the tent outside the camp (33:7) | 18.1-20.9 the people stand at their tent doors and watch (33:8) | 20.9-24.6 the pillar of cloud comes down at the entrance (33:9) | 24.6-30.7 the LORD speaks with Moses face to face, as to a friend (33:9-11) | 30.7-38.6 Moses prays: show me your ways; this people is yours (33:12-13) | 38.6-44.8 the LORD answers: my presence will go with you, rest (33:14) | 44.8-52.4 Moses: if your presence does not go with us, do not make us go up from here (33:15-16) | 52.4-58.0 show me your glory; you cannot see my face; the cleft of the rock and the hand (33:18-22) | 58.0-62.9 you will see my back: the light passes by (33:23)\n"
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
# (lines, from, to); windows follow the word times of out_ep83 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 33'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 2.1), (['GO ON TO', 'THE PROMISED LAND'], 2.35, 3.95), (['I WILL NOT', 'GO WITH YOU'], 4.3, 5.6), (['A STIFF-NECKED', 'PEOPLE'], 5.75, 7.7),
 (['BAD NEWS'], 10.15, 11.2), (['THEY MOURNED'], 11.4, 12.4), (['NO ONE WORE', 'ORNAMENTS'], 12.5, 14.0),
 (['A TENT', 'OUTSIDE THE CAMP'], 16.3, 18.1), (['THE TENT', 'OF MEETING'], 18.1, 19.5),
 (['THE CLOUD', 'CAME DOWN'], 20.95, 22.4), (['AT ITS ENTRANCE'], 22.4, 23.3), (['THE LORD', 'SPOKE TO MOSES'], 24.75, 26.15), (['FACE TO FACE'], 26.2, 27.3), (['AS TO', 'A FRIEND'], 27.5, 29.1),
 (['MOSES PRAYED'], 30.85, 31.95), (['IF I HAVE', 'FOUND FAVOR'], 32.4, 34.0), (['SHOW ME', 'YOUR WAYS'], 34.05, 35.3), (['THIS PEOPLE', 'IS YOURS'], 36.0, 37.5),
 (['THE LORD', 'ANSWERED'], 39.05, 40.2), (['MY PRESENCE', 'WILL GO WITH YOU'], 40.6, 42.2), (['I WILL GIVE', 'YOU REST'], 42.25, 43.6),
 (['YOUR PRESENCE'], 46.75, 47.55), (['DOES NOT GO', 'WITH US'], 47.6, 48.8), (['DO NOT MAKE US', 'GO UP FROM HERE'], 48.85, 50.8),
 (['SHOW ME', 'YOUR GLORY'], 53.9, 55.1), (['YOU CANNOT', 'SEE MY FACE'], 56.4, 57.8), (['YOU WILL', 'SEE MY BACK'], 57.85, 59.2)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['MOSES DID NOT', 'ASK FOR THE LAND'], 62.45, 64.6), (['HE ASKED THAT', 'GOD GO WITH THEM'], 64.95, 67.0),
 (['WITHOUT', "GOD'S PRESENCE"], 67.25, 68.8), (['EVEN THE', 'PROMISED LAND'], 69.15, 70.6), (['NOT WORTH', 'ENTERING'], 70.7, 71.95),
 (['WE PRAY FOR', 'OUTCOMES'], 72.45, 74.3), (['MOSES PRAYED', 'FOR GOD HIMSELF'], 74.65, 76.8),
 (['ASK FOR HIS', 'PRESENCE FIRST'], 78.05, 79.75), (['HE HAS', 'PROMISED REST'], 80.0, 81.5)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 83', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 33', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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
open(SRC + 'main83.js', 'w').write(out)
print('main83.js', len(out), 'shots', NS)
