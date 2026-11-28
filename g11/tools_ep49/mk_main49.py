#!/usr/bin/env python3
# Builds g11/src/main49.js from main48.js (shared page machinery copied) plus the Ep49 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main48.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 48 - Genesis 48.', 'Episode 49 - Genesis 49.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s48.js'" % m, "'./%s49.js'" % m)
exec(open('/home/claude/g11/tools_ep49/cams49.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 6.8, b1 13.4, b2 21.4, c1 28.6, c2 35.0, d1 41.8, d2 48.0, e1 54.6\n"
 "// phases of the world: 0-8 the twelve sons come to the bed | 7-21 Reuben, Simeon and Levi | 21-41 Judah, the prayer, Joseph | 41-54 the twelve tribes, the charge, the cave | 54-60 Jacob lies back and dies; golden hour to dusk with the lamps dimming\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'call', 'reuben', 'eyes', 'apart', 'scatter', 'staff', 'praise', 'pray', 'joseph', 'archer', 'tribes', 'charge', 'cave', 'death', 'camp']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2, from, to, Scripture reference, size); windows follow the real clip phrases (a1 0.6, a2 6.8, b1 13.4, b2 21.4, c1 28.6, c2 35.0, d1 41.8, d2 48.0, e1 54.6)
STORY = [
 ('JACOB CALLED', 'HIS SONS', 1.0, 3.2, 'GENESIS 49:1', 112), ('GATHER ROUND:', 'WHAT LIES AHEAD', 3.5, 6.0, 'GENESIS 49:1', 92),
 ('TO REUBEN:', 'FIRST IN STRENGTH', 7.2, 9.6, 'GENESIS 49:3', 96), ('UNSTABLE', 'AS WATER', 9.9, 12.6, 'GENESIS 49:4', 112),
 ('SIMEON AND', 'LEVI', 13.8, 16.4, 'GENESIS 49:5', 112), ('SCATTERED', 'IN ISRAEL', 17.4, 20.4, 'GENESIS 49:7', 108),
 ('YOUR BROTHERS', 'WILL PRAISE YOU', 21.8, 24.4, 'GENESIS 49:8', 92), ("THE RULER'S STAFF", 'WILL NOT LEAVE', 24.8, 27.8, 'GENESIS 49:10', 88),
 ('HE SPOKE TO', 'MORE OF HIS SONS', 28.8, 31.0, 'GENESIS 49:13-21', 84), ('I WAIT FOR', 'YOUR SALVATION', 31.3, 34.0, 'GENESIS 49:18', 104),
 ('ARCHERS', 'ATTACKED HIM', 35.4, 37.6, 'GENESIS 49:23', 112), ('HIS BOW STAYED', 'FIRM', 37.9, 40.6, 'GENESIS 49:24', 100),
 ('THE TWELVE', 'TRIBES OF ISRAEL', 42.1, 44.8, 'GENESIS 49:28', 96), ('EACH WITH A', 'FITTING BLESSING', 44.9, 47.2, 'GENESIS 49:28', 92),
 ('BURY ME WITH', 'MY FATHERS', 48.3, 50.7, 'GENESIS 49:29', 100), ('THE CAVE AT', 'MACHPELAH', 51.0, 53.8, 'GENESIS 49:30', 104),
 ('HE DREW HIS FEET', 'INTO THE BED', 55.0, 57.2, 'GENESIS 49:33', 88), ('GATHERED TO', 'HIS PEOPLE', 57.5, 59.6, 'GENESIS 49:33', 104)]
REFL = [(['TOLD EACH SON', 'THE TRUTH'], 62.0, 64.0, 100), (['SOME HARD,', 'SOME HOPEFUL'], 64.1, 66.3, 100), (['HE PRAYED IN', 'THE MIDDLE'], 66.9, 69.0, 100), (['I WAIT FOR', 'YOUR SALVATION'], 69.1, 71.2, 96),
 (['HONESTY AND', 'HOPE TOGETHER'], 72.7, 75.0, 92), (['TELL THE TRUTH,', 'WAIT ON GOD'], 75.1, 78.6, 92), (['TODAY, SAY', 'ONE HONEST,'], 79.1, 81.0, 100), (['KIND WORD', 'TO SOMEONE'], 81.1, 84.2, 104)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 49', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'GENESIS 49:28', 61.9, 66.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'GENESIS 49:18', 66.6, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main49.js', 'w').write(out)
print('main49.js', len(out))
