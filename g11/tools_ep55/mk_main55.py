#!/usr/bin/env python3
# Builds g11/src/main55.js from main54.js (shared page machinery copied) plus the Ep55 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main54.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 54 - Exodus 4.', 'Episode 55 - Exodus 5.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s54.js'" % m, "'./%s55.js'" % m)
exec(open('/home/claude/g11/tools_ep55/cams55.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 8.2, b1 14.4, b2 20.9, c1 28.0, c2 35.0, d1 43.6, d2 51.2, h1 61.8\n"
 "// phases of the world: 0-8.1 Moses and Aaron before Pharaoh, let my people go | 8.1-14.4 who is the LORD, I will not let Israel go | 14.4-20.2 a three days' journey, get back to your work | 20.2-28 no more straw, the same bricks | 28-35 they are lazy, heavier work | 35-43.5 stubble for straw, the foremen are beaten | 43.5-51.2 the foremen cry out to Pharaoh, lazy | 51.2-60.6 the foremen blame Moses and Aaron, Moses asks the LORD at dusk\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'lord', 'who', 'notknow', 'three', 'getback', 'ordered', 'nostraw', 'lazy', 'heavier', 'scatter', 'beaten', 'cried', 'nolazy', 'blamed', 'prayer']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep55 + PLACE55)
STORY = [
 (['MOSES AND AARON', 'BEFORE PHARAOH'], 0.8, 2.5, 'EXODUS 5:1', 92), (['THUS SAYS', 'THE LORD'], 2.65, 3.75, 'EXODUS 5:1', 112), (['LET MY', 'PEOPLE GO'], 3.95, 5.3, 'EXODUS 5:1', 124),
 (['A FEAST IN', 'THE WILDERNESS'], 5.4, 7.3, 'EXODUS 5:1', 100),
 (['WHO IS', 'THE LORD?'], 9.15, 10.3, 'EXODUS 5:2', 120), (['I DO NOT', 'KNOW HIM'], 10.5, 11.4, 'EXODUS 5:2', 116), (['I WILL NOT', 'LET ISRAEL GO'], 11.55, 13.7, 'EXODUS 5:2', 100),
 (["THREE DAYS'", 'JOURNEY'], 14.6, 16.4, 'EXODUS 5:3', 112), (['TO SACRIFICE'], 16.5, 17.35, 'EXODUS 5:3', 108), (['GET BACK TO', 'YOUR WORK'], 18.6, 20.4, 'EXODUS 5:4', 108),
 (['NO MORE', 'STRAW'], 22.6, 24.2, 'EXODUS 5:7', 128), (['THE SAME', 'NUMBER OF BRICKS'], 24.55, 26.7, 'EXODUS 5:8', 96),
 (['THEY ARE', 'LAZY'], 28.7, 29.8, 'EXODUS 5:8', 120), (['CRYING OUT', 'TO SACRIFICE'], 30.0, 32.0, 'EXODUS 5:8', 100), (['HEAVIER', 'WORK'], 32.6, 34.2, 'EXODUS 5:9', 124),
 (['SCATTERED', 'ACROSS EGYPT'], 35.2, 36.85, 'EXODUS 5:12', 104), (['GATHERING', 'STUBBLE'], 37.0, 38.5, 'EXODUS 5:12', 112),
 (['THE FOREMEN', 'WERE BEATEN'], 39.3, 41.2, 'EXODUS 5:14', 104), (['MISSING', 'BRICKS'], 41.3, 42.6, 'EXODUS 5:14', 116),
 (['THE FOREMEN', 'CRIED OUT'], 43.8, 45.6, 'EXODUS 5:15', 108), (['LAZY!'], 46.6, 47.55, 'EXODUS 5:17', 140), (['NO STRAW,', 'SAME BRICKS'], 48.4, 50.0, 'EXODUS 5:18', 112),
 (['THEY BLAMED', 'MOSES AND AARON'], 51.4, 53.1, 'EXODUS 5:21', 92), (['MOSES ASKED', 'THE LORD'], 53.5, 55.1, 'EXODUS 5:22', 108),
 (['WHY HAVE YOU', 'MISTREATED', 'THIS PEOPLE?'], 55.5, 57.1, 'EXODUS 5:22', 96), (['YOU HAVE NOT', 'RESCUED THEM'], 57.5, 59.8, 'EXODUS 5:23', 100)]
REFL = [(['MOSES', 'OBEYED'], 61.9, 63.0, 112), (['THINGS GOT', 'WORSE'], 63.1, 64.3, 112),
 (['HE TOOK IT', 'STRAIGHT TO GOD'], 66.0, 68.1, 96), (['THE CHAPTER', 'RECORDS HIS WORDS'], 68.4, 70.4, 88),
 (['DOING RIGHT', 'MAKES LIFE', 'HARDER'], 71.3, 73.0, 88), (['WE MAY DOUBT'], 73.1, 74.2, 108), (['HONEST PRAYER', 'IS NOT A LACK', 'OF FAITH'], 74.4, 76.8, 84),
 (['BRING GOD', 'WHAT HURTS'], 79.1, 80.7, 104), (['IN YOUR', 'OWN WORDS'], 80.9, 83.6, 108)]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 55', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 5:22–23', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main55.js', 'w').write(out)
print('main55.js', len(out))
