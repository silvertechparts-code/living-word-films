#!/usr/bin/env python3
# Builds g11/src/main61.js from main60.js (shared page machinery copied) plus the Ep61 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main60.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 60 - Exodus 10.', 'Episode 61 - Exodus 11.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s60.js'" % m, "'./%s61.js'" % m)
exec(open('/home/claude/g11/tools_ep61/cams61.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.6, b1 14.6, b2 21.5, c1 31.2, c2 38.6, d1 47.0, d2 55.7, h1 61.8, h2 67.6, h3 72.9, h4 78.4, i 85.3\n"
 "// phases of the world: 0-7.5 the LORD speaks, Pharaoh will drive you out | 7.5-14 the Egyptians are kind, Moses is held in high regard | 14-17.5 Moses: thus says the LORD | 17.5-31 the picture of the night: the town, the hall, the handmill, the animals | 31-38.4 the wailing, never before | 38.4-46.6 the dog, the distinction | 46.6-55.7 the officials will bow, Moses leaves in anger | 55.7-60.6 the heart hardened, the people wait\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [13.8, .5], [17.4, .58], [46.5, .58], [47.0, .55], [57.8, .55], [58.2, .6], [60, .6]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['lord', 'pharaoh', 'kind', 'regard', 'said', 'lordsays', 'midnight', 'night', 'throne', 'mill', 'animals', 'wail', 'never', 'dog', 'distinct', 'officials', 'go', 'anger', 'leaving', 'hard', 'notgo']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep61 + PLACE61); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently here
REF = 'EXODUS 11'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['ONE MORE', 'BLOW'], 1.8, 3.2), (['LET YOU', 'GO'], 3.6, 4.9), (['HE WILL', 'DRIVE YOU OUT'], 5.3, 6.6),
 (['EGYPTIANS', 'GREW KIND'], 8.2, 10.2), (['MOSES HELD', 'IN HIGH REGARD'], 11.0, 13.2),
 (['THUS SAYS', 'THE LORD'], 15.9, 17.3), (['ABOUT', 'MIDNIGHT'], 17.7, 20.0),
 (['EVERY', 'FIRSTBORN'], 21.6, 23.6), (['FROM PHARAOH\'S', 'THRONE'], 24.1, 25.8), (['TO THE', 'HANDMILL'], 26.0, 27.5), (['AND THE', 'ANIMALS'], 27.9, 29.0),
 (['A LOUD', 'WAILING'], 31.4, 33.8), (['NEVER BEFORE,', 'NEVER AGAIN'], 34.6, 37.2),
 (['NOT EVEN', 'A DOG'], 38.7, 40.0), (['WILL GROWL', 'AT ISRAEL'], 40.2, 41.4), (['A DISTINCTION'], 42.6, 44.0), (['EGYPT AND', 'ISRAEL'], 44.1, 45.5),
 (['YOUR OFFICIALS', 'WILL BOW'], 47.1, 48.9), (['GO, YOU AND', 'ALL YOUR PEOPLE'], 49.5, 51.3), (['MOSES LEFT', 'IN ANGER'], 52.0, 54.3),
 (['THE LORD HARDENED', 'PHARAOH\'S HEART'], 55.8, 57.6), (['HE WOULD NOT', 'LET THEM GO'], 58.1, 59.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['MOSES LEFT', 'IN HOT ANGER'], 62.0, 63.9), (['THE TEXT DOES', 'NOT HIDE IT'], 64.3, 65.7),
 (['HE WAS ANGRY'], 67.7, 68.6), (['STILL ON', 'GOD\'S ROAD'], 68.9, 70.5),
 (['WE GET', 'ANGRY TOO'], 73.0, 74.0), (['AT UNFAIRNESS'], 74.3, 75.3), (['AT PEOPLE WHO', 'WILL NOT LISTEN'], 75.4, 76.8),
 (['LET IT PUSH YOU', 'TO WHAT IS RIGHT'], 78.5, 80.0), (['NOT AWAY', 'FROM GOD'], 80.1, 81.6)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 61', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 11', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main61.js', 'w').write(out)
print('main61.js', len(out), 'shots', NS)
