#!/usr/bin/env python3
# Builds g11/src/main93.js from main92.js (shared page machinery copied) plus the Ep93 shots and titles. No camera shake: the communion sacrifice is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep93')
from data93 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main92.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 92 - Leviticus 2.', 'Episode 93 - Leviticus 3.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s92.js'" % m, "'./%s93.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep93/cams93.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-11.5 the LORD tells Moses about the communion sacrifice: an animal from the herd, male or female, without blemish (3:1) | 11.5-17.9 the giver lays his hand on its head and slaughters it at the entrance of the tent of meeting (3:2) | 17.9-24.7 Aaron's sons splash the blood against the altar on every side (3:2) | 24.7-32.9 the fat and the kidneys are burned on the altar as an offering by fire (3:3-5) | 32.9-42.4 the same for a sheep or a lamb (3:6-11) | 42.4-48.3 and for a goat (3:12-16) | 48.3-62.9 all fat belongs to the LORD, a lasting law; no fat and no blood is eaten (3:16-17)\n"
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
# (lines, from, to); windows follow the word times of out_ep93 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 3'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.6, 1.95), (['THE COMMUNION', 'SACRIFICE'], 2.25, 3.7), (['FROM THE HERD'], 5.3, 6.45), (['MALE OR FEMALE'], 6.6, 8.1), (['WITHOUT', 'BLEMISH'], 9.0, 10.4),
 (['THE GIVER'], 11.85, 12.65), (['A HAND ON', 'ITS HEAD'], 12.7, 14.05), (['AT THE ENTRANCE'], 15.3, 16.35), (['OF THE TENT', 'OF MEETING'], 16.4, 17.6),
 (["AARON'S SONS"], 18.65, 19.7), (['THE PRIESTS'], 19.8, 20.55), (['SPLASH THE BLOOD'], 20.75, 21.8), (['AGAINST', 'THE ALTAR'], 21.85, 22.85), (['ON EVERY SIDE'], 22.95, 24.0),
 (['THE FAT'], 25.55, 26.25), (['THE INNER', 'PARTS'], 26.3, 27.4), (['AND THE', 'KIDNEYS'], 27.6, 28.7), (['BURNED ON', 'THE ALTAR'], 28.95, 30.4), (['AN OFFERING', 'BY FIRE'], 30.5, 31.9), (['TO THE LORD'], 31.95, 32.9),
 (['THE SAME LAW'], 34.3, 35.55), (['SHEEP', 'OR LAMB'], 35.65, 36.95), (['A HAND ON', 'ITS HEAD'], 37.2, 38.45), (['BLOOD ON', 'THE ALTAR'], 38.7, 39.95), (['THE FAT', 'BURNED'], 40.05, 41.3),
 (['A GOAT'], 42.7, 43.35), (['OFFERED TOO'], 43.4, 44.3), (['THE SAME', 'RITES'], 44.35, 45.5), (["THE FAT IS", "THE LORD'S"], 45.85, 47.2),
 (['ALL FAT', 'BELONGS'], 48.65, 49.9), (['TO THE LORD'], 49.95, 50.9), (['A LASTING', 'LAW'], 51.5, 52.75), (['EVERY', 'GENERATION'], 52.8, 54.05), (['WHEREVER', 'YOU LIVE'], 54.1, 55.5),
 (['NEVER EAT', 'ANY FAT'], 56.6, 57.75), (['NEVER EAT', 'ANY BLOOD'], 58.5, 60.0)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['IN THIS', 'OFFERING'], 62.55, 63.9), (['ORDINARY', 'FAMILIES'], 64.0, 65.15), (['CAME CLOSE', 'TO GOD'], 65.2, 66.75), (['EACH WITH THEIR', 'OWN ANIMAL'], 67.05, 68.75), (['A HAND ON', 'ITS HEAD'], 68.8, 70.3),
 (['NOBODY NEEDED'], 71.7, 72.95), (['AN INVITATION', 'FROM A KING'], 73.05, 74.65),
 (['YOU FEEL', 'TOO SMALL'], 76.45, 77.95), (['TOO BUSY'], 78.2, 79.05), (['TOO FAR', 'FROM HIM'], 79.1, 80.25),
 (['COME NEAR', 'ANYWAY'], 81.7, 83.0), (['HE MADE', 'A WAY'], 83.05, 84.15)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 93', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 3', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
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
bad = [l[:100] for l in out.split('\n') if 'Episode 92' in l or 'EPISODE 92' in l or 'LEVITICUS 2\'' in l or '92.js' in l]
assert not bad, bad
open(SRC + 'main93.js', 'w').write(out)
print('main93.js', len(out), 'shots', NS)
