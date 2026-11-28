#!/usr/bin/env python3
# Builds g11/src/main48.js from main47.js (shared page machinery copied) plus the Ep48 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main47.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 47 - Genesis 47.', 'Episode 48 - Genesis 48.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s47.js'" % m, "'./%s48.js'" % m)
exec(open('/home/claude/g11/tools_ep48/cams48.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 7.6, b1 12.8, b2 19.6, c1 26.4, c2 36.6, d1 42.2, d2 51.8\n"
 "// phases of the world: 0-6 Joseph and his sons come to the bed, Jacob sits up | 7-26 who are these, I never thought to see your face | 26-42 the firstborn at the right hand, the hands cross, the prayer | 42-60 Joseph objects, I know my son, I am dying, God will be with you; golden hour to dusk with the lamps\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'rise', 'sons', 'face', 'over', 'embrace', 'bowed', 'place', 'cross', 'pray', 'objects', 'reply', 'dying', 'hold', 'camp']
assert len(IDS) == NS
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2, from, to, Scripture reference, size); windows follow the real clip phrases (a1 0.6, a2 7.6, b1 12.8, b2 19.6, c1 26.4, c2 36.6, d1 42.2, d2 51.8)
STORY = [
 ('JOSEPH BROUGHT', 'HIS TWO SONS', 1.0, 3.2, 'GENESIS 48:1', 100), ('JACOB SAT UP', 'IN HIS BED', 3.7, 6.2, 'GENESIS 48:2', 108),
 ('YOUR TWO SONS', 'ARE MINE', 8.0, 10.8, 'GENESIS 48:5', 104),
 ('WHO ARE', 'THESE?', 14.2, 16.4, 'GENESIS 48:8', 124), ('MY SONS, GIVEN', 'BY GOD', 17.0, 19.2, 'GENESIS 48:9', 104),
 ('I NEVER THOUGHT TO', 'SEE YOUR FACE', 19.9, 22.7, 'GENESIS 48:11', 84), ('GOD SHOWED ME', 'YOUR CHILDREN TOO', 22.9, 25.4, 'GENESIS 48:11', 84),
 ('THE FIRSTBORN AT', 'HIS RIGHT HAND', 26.7, 30.3, 'GENESIS 48:13', 92), ('HANDS CROSSED,', 'THE YOUNGER BLESSED', 31.4, 35.5, 'GENESIS 48:14', 80),
 ('GOD, MY', 'SHEPHERD', 37.2, 40.8, 'GENESIS 48:15', 124),
 ('THIS IS THE', 'FIRSTBORN', 42.5, 45.3, 'GENESIS 48:18', 112), ('I KNOW,', 'MY SON', 45.9, 48.2, 'GENESIS 48:19', 124), ('HIS BROTHER WILL', 'BE GREATER', 48.6, 51.2, 'GENESIS 48:19', 100),
 ('I AM DYING', 'BUT GOD IS WITH YOU', 52.0, 55.2, 'GENESIS 48:21', 88), ('BACK TO THE LAND', 'OF YOUR FATHERS', 55.5, 58.6, 'GENESIS 48:21', 92)]
REFL = [(['SONS SET', 'BY RANK'], 62.0, 64.0, 112), (['HANDS', 'CROSSED'], 64.1, 66.0, 124), (['THE CHAPTER', 'DOES NOT SAY WHY'], 66.9, 69.0, 92), (['A BLESSING GIVEN,', 'NOT EARNED'], 69.1, 71.0, 88),
 (['WE RANK PEOPLE', 'BY AGE AND RESULTS'], 72.7, 75.0, 76), (['THE ONE NOBODY', 'RANKS FIRST'], 75.1, 78.6, 100), (['TODAY, BLESS', 'SOMEONE'], 79.1, 81.0, 104), (['OFTEN', 'OVERLOOKED'], 81.1, 84.0, 120)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 48', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'GENESIS 48:13-14', 61.9, 66.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'GENESIS 48:19', 66.6, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main48.js', 'w').write(out)
print('main48.js', len(out))
