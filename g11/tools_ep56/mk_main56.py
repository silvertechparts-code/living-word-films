#!/usr/bin/env python3
# Builds g11/src/main56.js from main55.js (shared page machinery copied) plus the Ep56 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main55.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 55 - Exodus 5.', 'Episode 56 - Exodus 6.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s55.js'" % m, "'./%s56.js'" % m)
exec(open('/home/claude/g11/tools_ep56/cams56.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 6.3, b1 16.3, b2 22.4, c1 31.0, c2 37.7, d1 47.2, d2 55.0, h1 61.8\n"
 "// phases of the world: 0-3 the LORD speaks to Moses at the shaft of light | 3-6 Pharaoh | 6-16.1 the altars of the fathers, the LORD's name | 16.1-22.2 the covenant, Israel groaning in the brick yard | 22.2-37.5 Moses tells the people the promises, loads put down, hands raised | 37.5-47 the land, the people who do not listen | 47-54.8 go to Pharaoh, how will Pharaoh listen | 54.8-60.6 Aaron and Moses side by side at dusk\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'pharaoh', 'altars', 'name', 'covenant', 'groan', 'burdens', 'arm', 'people', 'faces', 'land', 'told', 'worn', 'go', 'howwill', 'pharaoh2', 'family']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep56 + PLACE56)
STORY = [
 (['THE LORD', 'SPEAKS'], 0.7, 1.9, 'EXODUS 6:1', 96), (['YOU WILL SEE'], 2.0, 3.3, 'EXODUS 6:1', 96), (['HE WILL LET', 'THEM GO'], 3.85, 5.3, 'EXODUS 6:1', 96),
 (['I AM', 'THE LORD'], 6.4, 7.6, 'EXODUS 6:2', 124), (['ABRAHAM, ISAAC,', 'AND JACOB'], 7.8, 10.65, 'EXODUS 6:3', 100), (['GOD ALMIGHTY'], 10.8, 11.95, 'EXODUS 6:3', 112),
 (['BY MY NAME,', 'THE LORD'], 12.35, 14.2, 'EXODUS 6:3', 112),
 (['MY COVENANT'], 16.4, 18.0, 'EXODUS 6:4', 112), (['I REMEMBER IT'], 18.1, 19.2, 'EXODUS 6:5', 112), (['I HAVE HEARD', 'ISRAEL GROANING'], 19.5, 21.3, 'EXODUS 6:5', 96),
 (['TELL THEM'], 22.5, 23.1, 'EXODUS 6:6', 124), (['I WILL', 'FREE YOU'], 23.25, 24.2, 'EXODUS 6:6', 124), (['FROM EGYPT\'S', 'BURDENS'], 24.4, 25.5, 'EXODUS 6:6', 104), (['DELIVER YOU', 'FROM SLAVERY'], 25.75, 27.1, 'EXODUS 6:6', 104), (['REDEEM YOU'], 27.4, 28.4, 'EXODUS 6:6', 124), (['AN OUTSTRETCHED', 'ARM'], 28.6, 29.9, 'EXODUS 6:6', 100),
 (['MY PEOPLE'], 31.0, 32.6, 'EXODUS 6:7', 124), (['YOUR GOD'], 32.8, 33.9, 'EXODUS 6:7', 124), (['YOU WILL KNOW', 'I AM THE LORD'], 34.3, 36.5, 'EXODUS 6:7', 100),
 (['THE LAND', 'I SWORE'], 37.8, 40.9, 'EXODUS 6:8', 116), (['MOSES TOLD', 'THEM'], 41.4, 42.6, 'EXODUS 6:9', 116), (['THEY DID NOT', 'LISTEN'], 42.8, 44.0, 'EXODUS 6:9', 108), (['WORN DOWN', 'BY SLAVERY'], 44.3, 46.0, 'EXODUS 6:9', 108),
 (['GO TO', 'PHARAOH'], 47.3, 49.1, 'EXODUS 6:11', 124), (['ISRAEL DID NOT', 'LISTEN'], 50.3, 51.7, 'EXODUS 6:12', 104), (['HOW WILL', 'PHARAOH?'], 51.8, 53.4, 'EXODUS 6:12', 116),
 (['THE FAMILY OF', 'AARON AND MOSES'], 55.1, 57.9, 'EXODUS 6:14', 92), (['I WILL', 'FREE YOU'], 58.4, 60.4, 'EXODUS 6:6', 124)]
REFL = [(['GOD ANSWERED A', 'CRUSHED PEOPLE'], 61.9, 64.4, 92), (['I WILL FREE YOU'], 64.7, 65.7, 108), (['I WILL BE', 'YOUR GOD'], 65.95, 67.2, 112),
 (['THEY COULD', 'NOT LISTEN'], 69.1, 70.3, 108), (['THE PROMISE', 'DID NOT WAIT'], 70.45, 72.2, 108),
 (['TOO TIRED', 'TO HEAR'], 74.3, 75.7, 112), (["GOD'S WORD", 'STILL STANDS'], 75.9, 77.7, 108),
 (['REST ON', 'A PROMISE'], 80.2, 81.5, 112), (['YOU CANNOT', 'FEEL YET'], 81.6, 83.8, 112)]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 56', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 6:6–9', 61.9, 72.6, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main56.js', 'w').write(out)
print('main56.js', len(out))
