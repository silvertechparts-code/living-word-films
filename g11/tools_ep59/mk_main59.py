#!/usr/bin/env python3
# Builds g11/src/main59.js from main58.js (shared page machinery copied) plus the Ep59 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main58.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 58 - Exodus 8.', 'Episode 59 - Exodus 9.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s58.js'" % m, "'./%s59.js'" % m)
exec(open('/home/claude/g11/tools_ep59/cams59.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.5, b1 16.3, b2 24.2, c1 30.5, c2 38.4, d1 46.1, d2 53.9, h1 61.8, h2 69.8, h3 74.0, h4 79.2, i 85.3\n"
 "// phases of the world: 0-7.5 the livestock lies still in the fields, Israel's flock is alive | 7.5-13.4 the kiln, the soot, the boils | 13.4-24.2 Pharaoh hardens, Moses warns, the sky darkens | 24.2-30.5 some bring their animals in, others do not | 30.5-38.4 the staff, the hail and the lightning | 38.4-46.1 Goshen is spared, Pharaoh confesses | 46.1-60.6 the request, Moses' hands, the hail stops, Pharaoh sins again\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'flock', 'soot', 'boils', 'hard', 'warn', 'sky', 'yard', 'barn', 'ignore', 'staff', 'storm', 'struck', 'goshen', 'sinned', 'pray', 'ask', 'fear', 'hands', 'left']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep59 + PLACE59); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently here
REF = 'EXODUS 9'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['EGYPT\'S', 'LIVESTOCK'], 0.7, 2.1), (['A DEADLY', 'SICKNESS'], 2.2, 3.7), (['NOT ONE OF', 'ISRAEL\'S DIED'], 4.4, 6.7),
 (['MOSES', 'SCATTERED SOOT'], 7.7, 9.0), (['TOWARD', 'THE SKY'], 9.1, 10.1), (['BOILS', 'BROKE OUT'], 10.4, 11.8), (['ON PEOPLE', 'AND ANIMALS'], 11.9, 13.1), (['HARDENED', 'PHARAOH\'S HEART'], 13.6, 15.4),
 (['MOSES', 'WARNED'], 16.4, 17.4), (['TOMORROW:', 'HAIL'], 17.7, 18.9), (['WORSE THAN', 'EGYPT HAS SEEN'], 19.0, 20.6), (['BRING YOUR', 'ANIMALS IN'], 21.1, 22.3), (['OR THEY', 'WILL DIE'], 22.4, 23.4),
 (['SOME FEARED', 'THE LORD\'S WORD'], 24.6, 26.4), (['AND HURRIED', 'THEIR ANIMALS IN'], 26.5, 28.1), (['OTHERS', 'IGNORED IT'], 28.7, 30.0),
 (['MOSES STRETCHED', 'OUT HIS STAFF'], 30.6, 32.2), (['THUNDER,', 'HAIL'], 32.7, 33.9), (['LIGHTNING', 'STRUCK EGYPT'], 34.0, 35.3), (['STRUCK DOWN', 'IN THE OPEN'], 35.8, 37.6),
 (['GOSHEN', 'WAS SPARED'], 38.5, 39.9), (['PHARAOH CALLED', 'MOSES'], 40.0, 41.2), (['I HAVE', 'SINNED'], 41.3, 42.2), (['THE LORD', 'IS RIGHT'], 42.6, 43.6), (['WE ARE', 'WRONG'], 43.7, 45.3),
 (['PRAY THAT', 'THE HAIL STOPS'], 46.2, 48.0), (['AND I WILL', 'LET YOU GO'], 48.1, 49.4), (['MOSES', 'SAID'], 49.8, 50.9), (['YOU DO NOT YET', 'FEAR THE LORD'], 51.1, 53.2),
 (['MOSES SPREAD', 'OUT HIS HANDS'], 54.0, 55.5), (['THE HAIL', 'STOPPED'], 55.7, 56.9), (['PHARAOH', 'SINNED AGAIN'], 57.2, 58.3), (['HE HARDENED', 'HIS HEART'], 58.4, 59.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['ONE WARNING', 'HEARD BY ALL'], 61.9, 63.7), (['SOME FEARED', 'THE WORD'], 64.2, 65.8), (['AND ACTED'], 65.9, 67.2), (['OTHERS', 'IGNORED IT'], 67.6, 68.9),
 (['A WARNING', 'GIVES US TIME'], 69.9, 71.6), (['IF WE TAKE IT'], 71.7, 72.6), (['A FRIEND OR', 'YOUR CONSCIENCE'], 74.1, 76.0), (['IS TELLING', 'YOU SOMETHING'], 76.2, 77.8),
 (['LISTEN', 'WHILE THERE'], 79.3, 80.4), (['IS STILL TIME'], 80.5, 82.3)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 59', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 9', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main59.js', 'w').write(out)
print('main59.js', len(out), 'shots', NS)
