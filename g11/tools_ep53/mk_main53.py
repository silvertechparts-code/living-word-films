#!/usr/bin/env python3
# Builds g11/src/main53.js from main52.js (shared page machinery copied) plus the Ep53 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main52.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 52 - Exodus 2.', 'Episode 53 - Exodus 3.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s52.js'" % m, "'./%s53.js'" % m)
exec(open('/home/claude/g11/tools_ep53/cams53.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 7.9, b1 14.5, b2 21.3, c1 31.2, c2 37.5, d1 44.3, d2 52.5, h1 61.8\n"
 "// phases of the world: 0-7.9 the flock on the slope of Horeb | 7.9-21.3 the bush burns, Moses turns aside and is called | 21.3-31.2 the sandals, holy ground, the God of Abraham, Moses hides his face | 31.2-34.5 the vision of the brick yard | 34.5-60.6 the commission, the name, the night over the mountain\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['flock', 'horeb', 'fire', 'notconsumed', 'turned', 'called', 'sandals', 'godof', 'hidface', 'seen', 'rescue', 'go', 'whoami', 'name', 'iam', 'tell', 'forever']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (line 1, line 2 or None, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep53 + PLACE53)
STORY = [
 ('TENDING THE', 'FLOCK', 0.9, 3.5, 'EXODUS 3:1', 108),
 ('HOREB', 'MOUNTAIN OF GOD', 5.45, 7.7, 'EXODUS 3:1', 96),
 ('ANGEL OF', 'THE LORD', 8.1, 10.8, 'EXODUS 3:2', 112), ('BURNING,', 'NOT CONSUMED', 11.3, 14.3, 'EXODUS 3:2', 100),
 ('MOSES TURNED', 'ASIDE', 14.7, 16.4, 'EXODUS 3:3', 108), ('MOSES!', 'MOSES!', 17.5, 18.8, 'EXODUS 3:4', 120), ('HERE I AM', None, 19.0, 20.5, 'EXODUS 3:4', 120),
 ('TAKE OFF', 'YOUR SANDALS', 21.4, 23.3, 'EXODUS 3:5', 104), ('HOLY', 'GROUND', 23.5, 25.0, 'EXODUS 3:5', 120), ('GOD OF ABRAHAM,', 'ISAAC AND JACOB', 25.2, 28.3, 'EXODUS 3:6', 88), ('HE HID', 'HIS FACE', 28.6, 30.4, 'EXODUS 3:6', 112),
 ('I HAVE SEEN', 'THEIR MISERY', 31.3, 33.0, 'EXODUS 3:7', 100), ('I HEARD', 'THEIR CRY', 33.1, 34.4, 'EXODUS 3:7', 108), ('I HAVE COME', 'DOWN TO RESCUE', 34.7, 36.5, 'EXODUS 3:8', 100),
 ('NOW GO', None, 37.6, 38.3, 'EXODUS 3:10', 128), ('I AM SENDING', 'YOU TO PHARAOH', 38.4, 40.5, 'EXODUS 3:10', 92), ('WHO AM I?', None, 40.6, 41.4, 'EXODUS 3:11', 120), ('I WILL BE', 'WITH YOU', 41.5, 43.6, 'EXODUS 3:12', 112),
 ('WHAT IS', 'YOUR NAME?', 45.4, 47.6, 'EXODUS 3:13', 108), ('I AM WHO', 'I AM', 48.7, 50.2, 'EXODUS 3:14', 112), ('I AM HAS', 'SENT ME', 50.4, 52.0, 'EXODUS 3:14', 112),
 ('THE LORD, GOD', 'OF YOUR ANCESTORS', 52.9, 56.3, 'EXODUS 3:15', 88), ('MY NAME', 'FOREVER', 56.7, 60.0, 'EXODUS 3:15', 120)]
REFL = [(['MOSES ASKED', 'WHO AM I?'], 61.9, 63.9, 108), (['GOD DID NOT', 'LIST HIS STRENGTHS'], 66.0, 68.0, 84), (['I WILL BE', 'WITH YOU'], 68.2, 69.9, 108),
 (['WE OFTEN FEEL', 'UNQUALIFIED'], 71.3, 73.4, 100), (['NOT THAT WE ARE', 'ENOUGH'], 73.8, 75.9, 84), (['BUT THAT GOD', 'IS WITH US'], 76.1, 77.9, 100),
 (['TAKE THE', 'NEXT STEP'], 79.1, 84.4, 108)]
def T(l, a, b, size): return "  { l: %s, a: %s, b: %s, y: 330, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, size)
tl = [T([x[0], x[1]] if x[1] else [x[0]], x[2], x[3], x[5]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[4], round(x[2] + .2, 2), x[3]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 53', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 3:11–12', 61.9, 71.2, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 72.3, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main53.js', 'w').write(out)
print('main53.js', len(out))
