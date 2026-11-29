#!/usr/bin/env python3
# Builds g11/src/main52.js from main51.js (shared page machinery copied) plus the Ep52 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main51.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 51 - Exodus 1.', 'Episode 52 - Exodus 2.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s51.js'" % m, "'./%s52.js'" % m)
exec(open('/home/claude/g11/tools_ep52/cams52.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 4.6, b1 12.7, b2 20.2, c1 26.9, c2 35.3, d1 41.4, d2 49.0, h1 61.8\n"
 "// phases of the world: 0-9.0 the hidden baby, the sealed basket | 9.0-20.0 the reeds, the sister, the princess finds the basket | 20.0-26.7 pity, the nurse, the mother | 26.7-35.2 the boy grows, adopted, named Moses | 35.2-41.3 the beating, the killing | 41.3-48.9 the next day, Pharaoh hears, Moses flees | 48.9-60.6 the groaning, the cry, God heard and remembered\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hide', 'seal', 'reeds', 'sister', 'found', 'pity', 'mother', 'grew', 'adopt', 'water', 'beating', 'killed', 'ruler', 'heard', 'fled', 'groan', 'cry', 'godheard']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2 or None, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep52 + PLACE52)
STORY = [
 ('THREE MONTHS', 'IN HIDING', 0.9, 3.5, 'EXODUS 2:2', 104),
 ('NO LONGER', 'HIDDEN', 4.9, 6.1, 'EXODUS 2:3', 108), ('PAPYRUS AND', 'PITCH', 6.5, 9.0, 'EXODUS 2:3', 108), ('AMONG THE', 'NILE REEDS', 9.45, 11.7, 'EXODUS 2:3', 108),
 ('HIS SISTER', 'WATCHED', 12.9, 14.3, 'EXODUS 2:4', 108), ("PHARAOH'S", 'DAUGHTER', 14.85, 16.55, 'EXODUS 2:5', 108), ('A CRYING', 'BABY', 17.0, 19.2, 'EXODUS 2:6', 112),
 ('SHE PITIED', 'HIM', 20.3, 21.55, 'EXODUS 2:6', 112), ('A HEBREW', 'NURSE', 21.65, 23.6, 'EXODUS 2:7', 112), ('HIS OWN', 'MOTHER', 23.8, 25.85, 'EXODUS 2:8', 112),
 ('WHEN HE', 'GREW', 27.0, 28.8, 'EXODUS 2:10', 112), ('ADOPTED AS', 'HER SON', 29.0, 30.75, 'EXODUS 2:10', 108), ('SHE NAMED HIM', 'MOSES', 31.2, 32.75, 'EXODUS 2:10', 100), ('I DREW HIM OUT', 'OF THE WATER', 33.05, 34.35, 'EXODUS 2:10', 84),
 ('AN EGYPTIAN', 'BEATING A HEBREW', 35.4, 38.25, 'EXODUS 2:11', 88), ('LOOKED AROUND', 'AND KILLED HIM', 38.75, 40.4, 'EXODUS 2:12', 92),
 ('THE NEXT DAY', 'A HEBREW ASKED', 41.5, 42.95, 'EXODUS 2:13', 96), ('WHO MADE YOU', 'OUR JUDGE?', 43.35, 45.25, 'EXODUS 2:14', 104), ('PHARAOH', 'HEARD', 45.6, 46.75, 'EXODUS 2:15', 112), ('MOSES FLED', 'TO MIDIAN', 46.85, 48.1, 'EXODUS 2:15', 108),
 ('THEY GROANED', 'UNDER SLAVERY', 49.1, 51.15, 'EXODUS 2:23', 92), ('THEIR CRY', 'ROSE TO GOD', 51.3, 53.35, 'EXODUS 2:23', 108), ('GOD HEARD', None, 53.95, 55.0, 'EXODUS 2:24', 120),
 ('HE REMEMBERED', 'HIS COVENANT', 55.0, 57.15, 'EXODUS 2:24', 100), ('ABRAHAM, ISAAC', 'AND JACOB', 57.4, 60.0, 'EXODUS 2:24', 100)]
REFL = [(['A MOTHER DID', 'WHAT SHE COULD'], 61.9, 63.5, 96), (['MOSES TOOK MATTERS', 'INTO HIS OWN HANDS'], 63.7, 66.6, 78), (['GOD HEARD', 'THE GROANING'], 67.4, 69.6, 108),
 (['AND REMEMBERED', 'HIS PROMISE'], 70.0, 71.45, 100), (['WHEN YOU FEEL', 'UNHEARD'], 72.7, 74.25, 104), (['GOD HEARS THE CRY', 'OF THE AFFLICTED'], 74.35, 77.25, 84),
 (['BRING YOUR', 'CRY TO HIM'], 79.1, 84.4, 108)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]] if x[1] else [x[0]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 52', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 2:24', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main52.js', 'w').write(out)
print('main52.js', len(out))
