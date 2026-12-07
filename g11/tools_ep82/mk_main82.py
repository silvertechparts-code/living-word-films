#!/usr/bin/env python3
# Builds g11/src/main82.js from main81.js (shared page machinery copied) plus the Ep82 shots and titles. No camera shake: the scene is told plainly.
import json, os, sys
sys.path.insert(0, '/home/claude/g11/tools_ep82')
from data82 import PLACE, B, SHOT_IDS
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main81.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 81 - Exodus 31.', 'Episode 82 - Exodus 32.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s81.js'" % m, "'./%s82.js'" % m)
assert "const SHAKE = t => [0, 0];" in head
exec(open('/home/claude/g11/tools_ep82/cams82.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
PL = ', '.join('%s %s' % (k, v) for k, v in PLACE.items())
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): " + PL + "\n"
 "// phases of the world: 0-2.9 Moses is long on the mountain, in the cloud (32:1) | 2.9-7.3 the people gather round Aaron: make us a god (32:1) | 7.3-9.3 the gold earrings are collected (32:2-3) | 9.3-10.35 Aaron shapes a calf (32:4) | 10.35-13.15 these are your gods, Israel (32:4) | 13.15-15.3 they rise up to revel (32:6) | 15.3-26.45 on the mountain: the LORD says they have acted corruptly, let me alone (32:7-10); Moses pleads, remember Abraham, Isaac and Israel (32:11-13) | 26.45-30.7 the LORD changes his mind (32:14) | 30.7-35.4 Moses comes down with the tablets and sees the calf and the dancing (32:15-19) | 35.4-37.75 he throws the tablets down and breaks them (32:19) | 37.75-40.5 he burns the calf and grinds it to powder (32:20) | 40.5-44.45 whoever is for the LORD, come to me (32:26) | 44.45-50.55 the Levites gather to him; about three thousand died that day (32:26-28) | 50.55-58.7 the next day Moses goes back up and pleads: forgive them, or blot me out of your book; my angel will go before you (32:30-34) | 58.7-62.9 the people go on behind the light\n"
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
# (lines, from, to); windows follow the word times of out_ep82 (forced alignment, vo/align/align_ep.py) + PLACE; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 32'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['MOSES'], 0.5, 1.05), (['SO LONG ON', 'THE MOUNTAIN'], 1.1, 2.85), (['THE PEOPLE'], 2.95, 3.65), (['AARON'], 3.8, 4.6), (['MAKE US', 'A GOD'], 4.9, 6.45),
 (['GOLD EARRINGS'], 8.2, 9.2), (['A CALF'], 9.35, 10.3), (['THEY CRIED'], 10.35, 11.4), (['THESE ARE', 'YOUR GODS'], 11.5, 13.1), (['THEY ROSE UP', 'TO REVEL'], 13.2, 15.1),
 (['THE LORD'], 15.45, 16.15), (['THEY HAVE', 'ACTED CORRUPTLY'], 16.2, 17.9), (['LET ME ALONE'], 18.25, 19.4), (['MY ANGER', 'MAY BURN'], 19.45, 21.2),
 (['MOSES', 'PLEADED'], 22.1, 23.1), (['REMEMBER'], 23.15, 23.9), (['ABRAHAM'], 23.95, 24.8), (['ISAAC'], 24.9, 25.55), (['ISRAEL'], 25.65, 26.4),
 (['THE LORD', 'CHANGED HIS MIND'], 26.9, 28.55), (['THE THREATENED', 'PUNISHMENT'], 28.65, 29.95),
 (['MOSES COMES', 'DOWN'], 30.85, 32.1), (['THE TABLETS'], 32.15, 33.0), (['THE CALF', 'AND DANCING'], 33.4, 35.1), (['HE THREW', 'THEM DOWN'], 35.4, 36.4), (['BROKE THEM'], 36.45, 37.5),
 (['HE BURNED', 'THE CALF'], 37.95, 38.95), (['GROUND TO', 'POWDER'], 39.0, 40.35), (['HE CALLED'], 40.7, 41.4), (['WHOEVER IS', 'FOR THE LORD'], 41.65, 42.95), (['COME TO ME'], 43.0, 44.4),
 (['THE LEVITES'], 44.65, 46.2), (["AT MOSES'", 'COMMAND'], 46.65, 48.0), (['ABOUT THREE', 'THOUSAND DIED'], 48.05, 50.5),
 (['BACK UP', 'THE MOUNTAIN'], 51.45, 52.85), (['FORGIVE THEM'], 52.95, 53.65), (['OR BLOT ME OUT', 'OF YOUR BOOK'], 53.7, 55.25), (['THE LORD'], 55.65, 56.45), (['MY ANGEL'], 56.8, 57.5), (['WILL GO', 'BEFORE YOU'], 57.55, 58.65)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['GONE', 'FORTY DAYS'], 62.45, 64.5), (['THE PEOPLE', 'COULD NOT WAIT'], 64.85, 66.45),
 (['WHEN GOD', 'FEELS SILENT'], 67.05, 68.8), (['WE MAKE', 'SOMETHING'], 68.85, 69.75), (['WE CAN SEE'], 69.78, 70.5),
 (['MONEY'], 72.1, 72.8), (['ATTENTION'], 72.82, 73.5), (['A PERSON', 'TO SAVE US'], 73.85, 75.8),
 (['BRING THE', 'WAITING TO GOD'], 78.05, 79.85), (['MOSES DID'], 80.3, 81.4), (['GOD LISTENED'], 81.55, 82.7)]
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
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 82', .5, 1.55, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 32', 62.5, 71.9, 520, { size: 30, track: 12, color: P.cream });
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
open(SRC + 'main82.js', 'w').write(out)
print('main82.js', len(out), 'shots', NS)
