#!/usr/bin/env python3
# Builds g11/src/main111.js from main110.js (shared page machinery copied) plus the Ep111 shots and titles. No camera shake: the priests, the family, the high priest at the door and the families behind the rope are told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep112')
from data112 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main111.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 111 - Leviticus 21.', 'Episode 112 - Leviticus 22.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s111.js'" % m, "'./%s112.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep112/cams112.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: Leviticus 22, see data112.py\n"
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
# (lines, from, to); windows follow the word times of out_ep96 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 22'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 12 else 92 if m <= 13 else 88 if m <= 15 else 84 if m <= 17 else 78
S_ = [(['THE LORD', 'TOLD MOSES'], 0.5, 1.95), (['AARON AND', 'HIS SONS'], 2.4, 3.6), (['TREAT THE', 'SACRED OFFERINGS', 'WITH CARE'], 3.8, 6.0), (['DO NOT PROFANE', 'MY HOLY', 'NAME'], 6.9, 9.7),
 (['AN UNCLEAN', 'PRIEST'], 10.0, 11.0), (['MAY NOT EAT', 'THE SACRED FOOD'], 11.1, 13.0), (['HE BATHES'], 13.4, 14.5), (['AT SUNSET', 'HE IS CLEAN'], 14.75, 16.15), (['AND MAY EAT:', 'IT IS HIS FOOD'], 16.4, 18.8),
 (['NO OUTSIDER', 'MAY EAT IT'], 19.25, 21.1), (["A PRIEST'S", 'DAUGHTER'], 21.45, 22.65), (['WIDOWED OR', 'DIVORCED,', 'CHILDLESS'], 22.8, 25.4), (['BACK IN HER', "FATHER'S HOUSE"], 25.65, 27.4), (['MAY EAT', 'AGAIN'], 27.6, 28.8),
 (['EVERY ANIMAL', 'OFFERED'], 29.25, 30.7), (['WITHOUT', 'BLEMISH'], 30.85, 32.2), (['NOTHING BLIND,', 'LAME OR', 'MAIMED'], 32.35, 35.9),
 (['A NEWBORN', 'CALF, LAMB', 'OR KID'], 36.75, 39.2), (['SEVEN DAYS', 'WITH ITS', 'MOTHER'], 39.5, 41.25), (['FROM THE', 'EIGHTH DAY'], 41.45, 44.0),
 (['NOT THE', 'SAME DAY'], 44.35, 46.8), (['AN OX OR SHEEP', 'AND ITS YOUNG'], 46.95, 49.2),
 (['KEEP MY', 'COMMANDMENTS'], 49.65, 50.95), (['DO NOT PROFANE', 'MY HOLY NAME'], 51.15, 53.9), (['I AM THE LORD', 'WHO MAKES', 'YOU HOLY'], 54.45, 56.7), (['WHO BROUGHT YOU', 'FROM EGYPT', 'TO BE YOUR GOD'], 56.9, 60.3)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['WITHOUT', 'BLEMISH'], 62.1, 64.6), (['NOT THE ONE', 'NOBODY WANTED'], 65.0, 66.9),
 (['WHAT WE GIVE', 'SHOWS WHAT', 'THEY ARE WORTH'], 68.05, 71.0),
 (['MAYBE GOD', 'GETS YOUR', 'LEFTOVERS'], 73.45, 75.4), (['THE TIRED MINUTE,', 'THE SPARE COIN'], 75.7, 79.3),
 (['GIVE HIM', 'YOUR BEST'], 80.65, 81.9), (['NOT WHAT', 'IS LEFT'], 82.0, 83.9)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
for yy in set(x[5].get('y', 330 if len(x[0]) < 3 else 270) for x in STORY):
    allw = sorted([(x[1], x[2]) for x in STORY if x[5].get('y', 330 if len(x[0]) < 3 else 270) == yy]); assert all(allw[k][1] <= allw[k + 1][0] + 1e-9 for k in range(len(allw) - 1)), (yy, allw)
allr = sorted([(x[1], x[2]) for x in REFL]); assert all(allr[k][1] <= allr[k + 1][0] + 1e-9 for k in range(len(allr) - 1)), allr
def T(l, a, b, size, o={}):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    y = o.get('y', y)
    size = o.get('size', size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980%s }," % (str(list(l)), a, b, y, size, (', stag: %s' % o['stag']) if 'stag' in o else '')
tl = [T(x[0], x[1], x[2], x[4], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY if x[5].get('ref', True))
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1930 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 112', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 22', 62.5, 69.0, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 69.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
while out.count('window.__land = land;') > 1:
    k = out.rindex('window.__land = land;'); out = out[:k] + out[k + len('window.__land = land;'):]
if 'window.__land = land;' not in out: out += '\nwindow.__land = land;\n'
assert out.count('const MIST = [[0, 0], [60.0, 0], [61.6, .5], [62.8, 0], [90, 0]];') == 1   # (the mist covers the story -> reflection cross-fade, as in Ep84)
bad = [l[:100] for l in out.split('\n') if 'Episode 111' in l or 'EPISODE 111' in l or 'LEVITICUS 21\'' in l or '111.js' in l]
assert not bad, bad
open(SRC + 'main112.js', 'w').write(out)
print('main112.js', len(out), 'shots', NS)
