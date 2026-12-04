#!/usr/bin/env python3
# Builds g11/src/main65.js from main64.js (shared page machinery copied) plus the Ep65 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main64.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 64 - Exodus 14.', 'Episode 65 - Exodus 15.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s64.js'" % m, "'./%s65.js'" % m)
exec(open('/home/claude/g11/tools_ep65/cams65.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 9.6, b1 16.2, b2 24.0, c1 30.6, c2 37.0, d1 45.0, d2 54.6, h1 61.8, h2 66.6, h3 72.4, h4 78.2, i 85.3\n"
 "// phases of the world: 0-9.6 the song at the sea | 9.6-16 my strength and my refuge, who is like you | 16-24 Miriam and the dance | 24-30.4 into the wilderness of Shur, three days | 30.4-37 Marah, bitter water | 37-44.8 the wood, the water becomes sweet | 44.8-54.4 the LORD who heals, they drink | 54.4-60.6 Elim\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [24, .45], [24.6, .5], [37, .5], [37.6, .56], [54, .56], [54.8, .5], [60, .5]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [24, .5], [24.6, .56], [37, .56], [37.6, .6], [54, .6], [54.8, .5], [60, .5]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['sea', 'moses', 'timbers', 'sing', 'gods', 'miriam', 'dance', 'shur', 'three', 'marah', 'grumble', 'cry', 'throw', 'fresh', 'lord', 'drink', 'healer', 'elim', 'camp']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses of out_ep65 + PLACE65); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 15'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['THE SONG', 'AT THE SEA'], 1.6, 3.7), (['HE HAS', 'TRIUMPHED'], 4.2, 5.8), (['THE ARMY', 'IN THE SEA'], 6.0, 8.2),
 (['MY STRENGTH', 'AND MY REFUGE'], 9.9, 11.9), (['WHO IS', 'LIKE HIM?'], 13.3, 15.0),
 (['MIRIAM', 'THE PROPHET'], 16.3, 18.1), (['THE WOMEN', 'FOLLOWED HER'], 19.9, 21.8),
 (['INTO THE', 'WILDERNESS'], 24.2, 26.5), (['THREE DAYS,', 'NO WATER'], 27.1, 29.2),
 (['MARAH'], 30.7, 31.7), (['TOO BITTER', 'TO DRINK'], 31.8, 33.0), (['THE PEOPLE', 'GRUMBLED'], 33.2, 34.4), (['WHAT ARE WE', 'TO DRINK?'], 34.7, 36.4),
 (['MOSES', 'CRIED OUT'], 37.1, 38.7), (['A PIECE', 'OF WOOD'], 38.9, 40.2), (['HE THREW', 'IT IN'], 40.4, 41.7), (['THE WATER', 'BECAME FRESH'], 41.9, 43.9),
 (['THE LORD', 'SAID'], 45.1, 46.1), (['IF YOU LISTEN'], 46.4, 48.4), (['KEEP MY', 'COMMANDMENTS'], 48.5, 50.5), (['NO DISEASES', 'OF EGYPT'], 50.6, 52.0), (['I AM YOUR', 'HEALER'], 52.3, 54.2),
 (['ELIM'], 54.7, 55.6), (['TWELVE', 'SPRINGS'], 55.7, 57.0), (['SEVENTY', 'PALM TREES'], 57.0, 58.2), (['CAMPED BY', 'THE WATER'], 58.5, 60.3)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['ISRAEL SANG', 'ON THE SHORE'], 62.0, 63.2), (['THREE DAYS LATER', 'THEY GRUMBLED'], 63.7, 65.9), (['PRAISE DOES NOT', 'MAKE THE NEXT', 'TEST DISAPPEAR'], 66.8, 69.0),
 (['WHAT MOSES DID', 'WITH BITTER WATER'], 72.6, 75.1), (['HE CRIED OUT', 'TO THE LORD'], 75.3, 77.0), (['BRING YOUR BITTER', 'THINGS TO GOD'], 78.4, 80.0), (['KEEP WALKING'], 80.1, 81.2), (['ELIM WAS', 'AHEAD'], 81.3, 82.4)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 65', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 15', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main65.js', 'w').write(out)
print('main65.js', len(out), 'shots', NS)
