#!/usr/bin/env python3
# Builds g11/src/main92.js from main91.js (shared page machinery copied) plus the Ep92 shots and titles. No camera shake: the gift of the harvest is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep92')
from data92 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main91.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 91 - Leviticus 1.', 'Episode 92 - Leviticus 2.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s91.js'" % m, "'./%s92.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep92/cams92.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-9.1 the LORD tells Moses about the grain offering: fine flour, oil, frankincense (2:1) | 9.1-20.2 the giver brings it to Aaron's sons; one burns a handful with all the frankincense as the token portion (2:2) | 20.2-27.6 the rest belongs to Aaron and his sons, most holy (2:3) | 27.6-34.0 baked in an oven, on a griddle or in a pan, unleavened, with oil (2:4-7) | 34.0-39.4 no leaven and no honey (2:11) | 39.4-46.0 the salt of the covenant (2:13) | 46.0-54.0 the firstfruits: new grain roasted, crushed, with oil and frankincense (2:14-15) | 54.0-62.9 the priest burns the token portion; the smoke goes up (2:16)\n"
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
# (lines, from, to); windows follow the word times of out_ep92 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'LEVITICUS 2'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE LORD', 'TOLD MOSES'], 0.6, 1.85), (['THE GRAIN', 'OFFERING'], 2.1, 3.0), (['FINE FLOUR'], 3.7, 4.55), (['AND OIL'], 5.15, 6.1), (['FRANKINCENSE'], 6.55, 7.45),
 (['THE GIVER', 'BRINGS IT'], 9.2, 10.05), (["AARON'S SONS"], 10.3, 11.35), (['THE PRIESTS'], 11.5, 12.0), (['A HANDFUL'], 13.4, 14.3), (['FLOUR', 'AND OIL'], 14.35, 15.4),
 (['ALL THE', 'FRANKINCENSE'], 15.85, 17.4), (['ON THE ALTAR'], 17.5, 18.4), (['A TOKEN'], 18.55, 19.4),
 (['THE REST'], 20.3, 21.1), (['AARON AND', 'HIS SONS'], 21.45, 22.6), (['MOST HOLY'], 23.4, 24.3), (["THE LORD'S", 'OFFERINGS'], 24.8, 25.85), (['BY FIRE'], 25.95, 26.8),
 (['BAKED IN', 'AN OVEN'], 28.15, 29.15), (['ON A GRIDDLE'], 30.2, 31.0), (['IN A PAN'], 31.05, 31.8), (['UNLEAVENED'], 31.85, 32.8), (['WITH OIL'], 32.85, 33.7),
 (['NO GRAIN', 'OFFERING'], 34.2, 35.5), (['TO THE LORD'], 35.6, 36.4), (['NO LEAVEN'], 37.35, 38.0), (['NO HONEY'], 38.02, 38.8),
 (['SEASON EVERY', 'OFFERING'], 39.55, 41.0), (['WITH SALT'], 41.1, 41.95), (['NEVER', 'LEAVE IT OUT'], 42.3, 43.1), (['THE SALT OF', 'THE COVENANT'], 43.15, 44.35), (['WITH YOUR GOD'], 44.45, 45.5),
 (['THE FIRST OF', 'THE HARVEST'], 46.3, 47.55), (['NEW GRAIN'], 48.0, 49.05), (['ROASTED', 'FROM THE EAR'], 49.05, 50.1), (['CRUSHED'], 50.55, 51.3), (['OIL AND', 'FRANKINCENSE'], 51.6, 53.0),
 (['THE PRIEST', 'BURNS IT'], 54.2, 55.15), (['A TOKEN', 'PORTION'], 55.2, 56.2), (['ALL THE', 'FRANKINCENSE'], 56.65, 57.95), (['AN OFFERING', 'TO THE LORD'], 58.5, 59.95)]
STORY = [(x[0], x[1], x[2], REF, (80 if len(x[0]) == 3 else sz(x[0])), (x[3] if len(x) > 3 else {})) for x in S_]
R_ = [(['GOD ASKED'], 62.55, 63.5), (['BREAD AND OIL'], 63.6, 64.6), (['ORDINARY FOOD'], 65.4, 66.5), (['OF A WORKING', 'FAMILY'], 66.6, 67.7),
 (['HE RECEIVES'], 69.4, 70.35), (['WHAT OUR HANDS', 'HAVE MADE'], 70.4, 71.65),
 (['YOUR WORK', 'FEELS SMALL'], 73.55, 75.55), (['THE DISHES'], 76.2, 76.9), (['THE SPREADSHEET'], 77.2, 78.0), (['THE LATE SHIFT'], 78.05, 78.95),
 (['OFFER IT', 'TO HIM TODAY'], 80.55, 81.95), (['AND IT BECOMES', 'A GIFT'], 82.3, 83.7)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 92', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'LEVITICUS 2', 62.5, 67.5, 520, { size: 30, track: 12, color: P.cream });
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
bad = [l[:100] for l in out.split('\n') if 'Episode 91' in l or 'EPISODE 91' in l or 'LEVITICUS 1\'' in l or '91.js' in l]
assert not bad, bad
open(SRC + 'main92.js', 'w').write(out)
print('main92.js', len(out), 'shots', NS)
