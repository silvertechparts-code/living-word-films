#!/usr/bin/env python3
# Builds g11/src/main50.js from main49.js (shared page machinery copied) plus the Ep50 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main49.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 49 - Genesis 49.', 'Episode 50 - Genesis 50.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s49.js'" % m, "'./%s50.js'" % m)
exec(open('/home/claude/g11/tools_ep50/cams50.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 6.9, b1 13.7, b2 19.4, c1 24.25, c2 32.5, d1 37.55, d2 46.1, e1 50.25\n"
 "// phases of the world: 0-7 Jacob's bed, Joseph weeps, Egypt mourns | 7-13.6 Pharaoh's court | 13.6-24.3 the procession, the halt, the cave, the return | 24.3-50.2 the brothers' fear, Joseph weeps, they fall, the answer, the kindness | 50.2-60 Joseph at 110, the land, the bones\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'mourn', 'ask', 'go', 'train', 'atad', 'cave', 'return', 'fear', 'word', 'fall', 'afraid', 'meant', 'lives', 'kindly', 'years', 'land', 'bones']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2, from, to, Scripture reference, size); windows follow the real clip phrases (a1 0.6, a2 6.9, b1 13.7, b2 19.4, c1 24.25, c2 32.5, d1 37.55, d2 46.1, e1 50.25)
STORY = [
 ('JOSEPH WEPT', 'OVER HIS FATHER', 1.0, 3.2, 'GENESIS 50:1', 96), ('EGYPT MOURNED', 'SEVENTY DAYS', 3.7, 6.3, 'GENESIS 50:3', 100),
 ('JOSEPH ASKED', "PHARAOH'S LEAVE", 7.3, 10.2, 'GENESIS 50:4-5', 96), ('PHARAOH SAID:', 'GO UP', 10.9, 13.3, 'GENESIS 50:6', 108),
 ('WITH CHARIOTS', 'AND HORSEMEN', 14.0, 16.6, 'GENESIS 50:7-9', 100), ('THEY MOURNED', 'SEVEN DAYS', 17.2, 19.2, 'GENESIS 50:10', 104),
 ('THE CAVE OF', 'MACHPELAH', 19.7, 22.0, 'GENESIS 50:13', 104), ('BACK TO', 'EGYPT', 22.3, 24.2, 'GENESIS 50:14', 112),
 ('THE BROTHERS', 'WERE AFRAID', 24.6, 27.5, 'GENESIS 50:15', 100), ('THEY SENT WORD', 'TO JOSEPH', 28.4, 31.3, 'GENESIS 50:16-17', 96),
 ('JOSEPH WEPT', 'WHEN THEY SPOKE', 32.8, 35.0, 'GENESIS 50:17', 92), ('THEY FELL', 'BEFORE HIM', 35.4, 37.4, 'GENESIS 50:18', 108),
 ('DO NOT BE', 'AFRAID', 37.9, 39.9, 'GENESIS 50:19', 112), ('AM I IN', "GOD'S PLACE?", 40.0, 41.7, 'GENESIS 50:19', 100),
 ('GOD MEANT', 'IT FOR GOOD', 42.0, 44.4, 'GENESIS 50:20', 108), ('TO SAVE', 'MANY LIVES', 44.6, 46.0, 'GENESIS 50:20', 108),
 ('I WILL PROVIDE', 'FOR YOU', 46.5, 48.4, 'GENESIS 50:21', 100), ('HE SPOKE', 'KINDLY', 48.6, 50.1, 'GENESIS 50:21', 112),
 ('JOSEPH LIVED', 'TO 110', 50.6, 52.4, 'GENESIS 50:22', 108), ('GOD WILL BRING', 'YOU TO THE LAND', 52.8, 55.4, 'GENESIS 50:24', 88),
 ('ABRAHAM, ISAAC', 'AND JACOB', 55.7, 57.7, 'GENESIS 50:24', 96), ('CARRY MY', 'BONES', 58.2, 60.0, 'GENESIS 50:25', 112)]
REFL = [(['EXPECTED', 'PAYBACK'], 62.0, 64.0, 108), (['RECEIVED', 'KINDNESS'], 64.1, 66.3, 108), (['HE DID NOT CALL', 'EVIL GOOD'], 66.9, 69.0, 92), (['GOD MEANT', 'IT FOR GOOD'], 69.1, 71.2, 100),
 (['THE HARM', 'IS NOT SMALL'], 72.7, 75.0, 96), (['THE WRONG DID NOT', 'GET THE LAST WORD'], 75.1, 78.6, 84), (['LEAVE JUDGMENT', 'TO GOD'], 79.1, 81.0, 100), (['SHOW SOMEONE', 'MERCY'], 81.1, 84.2, 108)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 50', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'GENESIS 50:21', 61.9, 66.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'GENESIS 50:20', 66.6, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main50.js', 'w').write(out)
print('main50.js', len(out))
