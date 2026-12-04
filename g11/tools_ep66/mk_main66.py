#!/usr/bin/env python3
# Builds g11/src/main66.js from main65.js (shared page machinery copied) plus the Ep66 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main65.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 65 - Exodus 15.', 'Episode 66 - Exodus 16.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s65.js'" % m, "'./%s66.js'" % m)
exec(open('/home/claude/g11/tools_ep66/cams66.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 6.4, b1 13.0, b2 21.0, c1 26.8, c2 37.4, d1 45.6, d2 53.4, h1 61.8, h2 67.4, h3 72.2, h4 78.3, i 85.3\n"
 "// phases of the world: 0-12.2 the people arrive and grumble | 12.2-19.8 the LORD promises bread from heaven | 19.8-24.3 the evening, the quail | 24.3-32.7 the morning: dew, flakes, what is it | 32.7-41.0 it is the bread the LORD has given you, gather what each needs | 41.0-44.4 what was kept stank | 44.4-51.6 the sixth day and the sabbath | 51.6-57.7 manna, the jar | 57.7-60.6 forty years\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [12, .45], [12.8, .55], [19.6, .55], [20.2, .5], [24, .5], [24.6, .52], [55, .52], [55.6, .5], [60, .5]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [12, .5], [12.8, .58], [19.6, .58], [20.2, .56], [24, .56], [24.6, .58], [55, .58], [55.6, .5], [60, .5]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['sin', 'column', 'moses', 'ifonly', 'promise', 'evening', 'quail', 'dew', 'flakes', 'what', 'breadis', 'gather', 'spoil', 'sixth', 'sabbath', 'manna', 'jar', 'forty']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses of out_ep66 + PLACE66); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 16'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE WILDERNESS', 'OF SIN'], .6, 2.3), (['THE PEOPLE', 'GRUMBLED'], 2.6, 4.9),
 (['IF ONLY WE', 'HAD DIED IN EGYPT'], 6.7, 9.3), (['BROUGHT HERE', 'TO STARVE'], 9.95, 11.6),
 (['BREAD FROM', 'HEAVEN'], 14.2, 15.9), (['EACH DAY,', 'WHAT THEY NEED'], 16.4, 18.1), (['I WILL', 'TEST THEM'], 18.2, 19.6),
 (['QUAIL', 'COVERED THE CAMP'], 21.2, 22.9), (['DEW LAY', 'AROUND IT'], 23.5, 25.2),
 (['FINE FLAKES', 'LIKE FROST'], 28.4, 30.3), (['WHAT IS THIS?'], 30.7, 32.4), (['BREAD FROM', 'THE LORD'], 34.0, 35.7),
 (['GATHER WHAT', 'EACH NEEDS'], 38.7, 40.0), (['KEEP NONE', 'TILL MORNING'], 40.1, 41.4), (['IT BRED WORMS', 'AND STANK'], 41.6, 43.8),
 (['THE SIXTH DAY:', 'TWICE AS MUCH'], 45.8, 48.0), (['THE SABBATH'], 48.3, 49.3), (['NOTHING', 'FOUND'], 49.5, 51.5),
 (['MANNA'], 53.5, 54.6), (['KEPT FOR', 'LATER', 'GENERATIONS'], 54.9, 57.3), (['FORTY YEARS'], 57.9, 59.9)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['ONLY WHAT', 'THEY NEEDED'], 62.0, 64.0), (['IT WAS', 'ENOUGH'], 64.2, 65.9), (['LEARNING TO', 'TRUST HIM'], 67.6, 69.2), (['ONE DAY', 'AT A TIME'], 69.4, 70.4),
 (['WORRYING ABOUT', 'NEXT MONTH'], 72.5, 74.4), (['NEXT YEAR'], 74.7, 75.3), (['EVERYTHING', 'AT ONCE'], 75.55, 76.6), (["TODAY'S BREAD"], 78.5, 79.7), (['TRUST HIM WITH', 'TOMORROW'], 79.95, 81.3)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 66', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 16', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main66.js', 'w').write(out)
print('main66.js', len(out), 'shots', NS)
