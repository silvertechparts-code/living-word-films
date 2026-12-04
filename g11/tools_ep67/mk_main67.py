#!/usr/bin/env python3
# Builds g11/src/main67.js from main66.js (shared page machinery copied) plus the Ep67 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main66.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 66 - Exodus 16.', 'Episode 67 - Exodus 17.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s66.js'" % m, "'./%s67.js'" % m)
exec(open('/home/claude/g11/tools_ep67/cams67.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 7.4, b1 12.4, b2 17.8, c1 26.2, c2 34.0, d1 44.2, d2 53.0, h1 61.8, h2 66.9, h3 71.3, h4 77.7, i 85.3\n"
 "// phases of the world: 0-12.3 no water, the people quarrel with Moses, Moses cries out | 12.3-17.8 the LORD sends him to the rock; the staff strikes | 17.8-26.1 the water, the pool, Massah and Meribah | 26.1-33.9 Amalek attacks, Joshua is told to choose men | 33.9-44.2 the battle: hands up, hands down | 44.2-52.4 the arms grow tired, the stone, Aaron and Hur | 52.4-60.6 Amalek defeated, the altar\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [12.3, .45], [13.0, .58], [17.4, .6], [19.0, .52], [24, .5], [48, .5], [48.8, .56], [55, .56], [57.0, .62], [60, .56]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [12.3, .5], [13.0, .58], [17.4, .58], [19.0, .56], [24, .56], [48, .56], [48.8, .6], [55, .6], [60, .54]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['dry', 'assembly', 'cry', 'stone', 'take', 'strike', 'water', 'massah', 'tested', 'amalek', 'joshua', 'fight', 'hands', 'down', 'tired', 'held', 'victory', 'altar']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to); windows follow the measured clip phrases (pauses of out_ep67 + PLACE67); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 17'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['REPHIDIM:', 'NO WATER'], .6, 2.4), (['TO DIE', 'OF THIRST?'], 4.7, 6.3),
 (['MOSES CRIED', 'TO THE LORD'], 7.6, 9.1), (['READY TO', 'STONE ME'], 9.6, 11.2),
 (['TAKE YOUR STAFF', 'AND ELDERS'], 13.7, 15.3), (['STRIKE THE ROCK'], 15.5, 16.9),
 (['WATER', 'CAME OUT'], 17.9, 19.0), (['MASSAH AND', 'MERIBAH'], 19.4, 21.7), (['ISRAEL TESTED', 'THE LORD'], 21.9, 23.3), (['IS HE AMONG', 'US OR NOT?'], 23.8, 25.6),
 (['AMALEK', 'ATTACKED'], 26.3, 27.7), (['CHOOSE MEN', 'AND FIGHT'], 27.9, 30.0), (['I WILL STAND', 'ON THE HILL'], 30.7, 32.9),
 (['JOSHUA', 'FOUGHT'], 34.1, 35.2), (['MOSES CLIMBED', 'THE HILL'], 35.5, 37.5), (['HANDS RAISED,', 'ISRAEL PREVAILED'], 38.1, 40.8), (['HANDS LOWERED,', 'AMALEK PREVAILED'], 41.4, 43.2),
 (['MOSES GREW', 'TIRED'], 44.4, 45.9), (['A ROCK', 'UNDER HIM'], 46.6, 47.8), (['AARON AND HUR', 'HELD HIS HANDS'], 48.1, 51.9),
 (['AMALEK', 'DEFEATED'], 53.1, 55.1), (['MOSES BUILT', 'AN ALTAR'], 55.7, 57.1), (['THE LORD', 'IS MY BANNER'], 57.5, 59.7)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['TIRED', 'HANDS'], 62.0, 63.5), (['NOT ALONE'], 64.2, 65.5), (['HE DID NOT', 'HAVE TO'], 67.0, 67.9), (['AARON AND HUR', 'HELD THEM UP'], 68.3, 69.8),
 (['TIRED OF HOLDING', 'SOMETHING UP?'], 71.5, 73.4), (['A FAMILY'], 73.9, 74.5), (['A JOB,', 'A PRAYER'], 74.8, 76.0), (['LET SOMEONE', 'HOLD YOUR HANDS'], 77.9, 79.4), (['HOLD UP', "ANOTHER'S"], 79.8, 81.0)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 67', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 17', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
out += '\nwindow.__land = land;\n'
open(SRC + 'main67.js', 'w').write(out)
print('main67.js', len(out), 'shots', NS)
