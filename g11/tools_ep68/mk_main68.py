#!/usr/bin/env python3
# Builds g11/src/main68.js from main67.js (shared page machinery copied) plus the Ep68 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main67.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 67 - Exodus 17.', 'Episode 68 - Exodus 18.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s67.js'" % m, "'./%s68.js'" % m)
exec(open('/home/claude/g11/tools_ep68/cams68.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 6.95, b1 12.1, b2 17.5, c1 27.4, c2 34.6, d1 44.0, d2 52.9, h1 61.8, h2 66.9, h3 71.7, h4 78.0, i 85.3\n"
 "// phases of the world: 0-6.85 Jethro on the hill hears of it, comes down | 6.85-14.2 he comes with Moses' wife and sons; Moses meets him, bows, kisses him | 14.2-22.36 Moses tells him all; Jethro rejoices | 22.36-27.35 the offering at the altar; Aaron and the elders eat with him before God | 27.35-34.45 next day Moses judges the people from morning until evening; Jethro asks | 34.45-43.9 Moses answers; this is not wise, it is too heavy for you alone | 43.9-52.85 teach them God's laws; choose able, God-fearing, trustworthy leaders of thousands, hundreds, fifties and tens | 52.85-60.6 they judge the small cases, the hard ones come to Moses; Moses listened and did all that Jethro said\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [6.8, .45], [7.4, .55], [27.3, .55], [27.9, .5], [60, .5]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [6.8, .5], [7.4, .58], [27.3, .58], [27.9, .56], [60, .56]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hill', 'heard', 'come', 'meet', 'tell', 'rejoice', 'altar', 'meal', 'morning', 'evening', 'ask', 'reply', 'wise', 'advise', 'leaders', 'cases', 'listen']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to); windows follow the word times of out_ep68 (forced alignment, vo/align/align_ep.py) + PLACE68; the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 18'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['JETHRO,', 'PRIEST OF MIDIAN'], .6, 3.6), (['HE HEARD WHAT', 'GOD HAD DONE'], 4.2, 6.15),
 (['HE CAME', 'TO MOSES'], 7.0, 8.4), (['THE MOUNTAIN', 'OF GOD'], 8.55, 9.85), (["MOSES' WIFE", 'AND SONS'], 10.05, 11.75),
 (['MOSES BOWED', 'AND KISSED HIM'], 12.2, 13.95), (['ALL THE LORD', 'HAD DONE'], 14.55, 16.7),
 (['JETHRO', 'REJOICED'], 17.6, 18.9), (['THE LORD IS', 'GREATER THAN', 'ALL GODS'], 19.25, 22.0),
 (['HE OFFERED', 'SACRIFICE'], 22.45, 23.75), (['AARON AND THE', 'ELDERS ATE'], 24.1, 26.6),
 (['MOSES JUDGED', 'THE PEOPLE'], 27.8, 29.4), (['FROM MORNING', 'UNTIL EVENING'], 29.5, 30.9), (['JETHRO', 'ASKED'], 31.3, 32.5), (['WHY DO YOU', 'SIT ALONE?'], 32.7, 34.2),
 (['THEY SEEK', "GOD'S WILL"], 35.7, 37.3), (['I SETTLE', 'THEIR DISPUTES'], 37.4, 38.9), (['THIS IS', 'NOT WISE'], 40.15, 41.7), (['TOO HEAVY', 'FOR YOU ALONE'], 41.9, 43.4),
 (['TEACH THEM', "GOD'S LAWS"], 44.1, 45.5), (['ABLE, GOD-FEARING,', 'TRUSTWORTHY MEN'], 46.2, 48.9), (['LEADERS OF', 'THOUSANDS'], 48.95, 50.3), (['HUNDREDS,', 'FIFTIES, TENS'], 50.4, 52.3),
 (['THEY JUDGE', 'THE SMALL CASES'], 53.0, 54.8), (['THE HARD ONES', 'COME TO MOSES'], 54.95, 56.3), (['MOSES', 'LISTENED'], 56.75, 57.8), (['HE DID ALL', 'JETHRO SAID'], 58.0, 59.7)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['MOSES SPOKE', 'WITH GOD'], 61.95, 63.6), (['HE STILL', 'LISTENED'], 63.8, 65.3), (['TOO HEAVY', 'FOR ONE'], 67.7, 69.3), (['MOSES', 'HEARD HIM'], 69.65, 70.75),
 (['RUNNING', 'EVERYTHING?'], 72.35, 74.1), (['SOMEONE SAYS', 'SLOW DOWN'], 74.5, 76.5), (['LISTEN'], 78.0, 78.6), (['WISDOM FROM', 'AN UNEXPECTED', 'PERSON'], 78.7, 81.1)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 68', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 18', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
out += '\nwindow.__land = land;\n'
open(SRC + 'main68.js', 'w').write(out)
print('main68.js', len(out), 'shots', NS)
