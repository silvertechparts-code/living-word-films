#!/usr/bin/env python3
# Builds g11/src/main57.js from main56.js (shared page machinery copied) plus the Ep57 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main56.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 56 - Exodus 6.', 'Episode 57 - Exodus 7.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s56.js'" % m, "'./%s57.js'" % m)
exec(open('/home/claude/g11/tools_ep57/cams57.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.6, a2 6.7, b1 15.4, b2 23.3, c1 29.2, c2 35.8, d1 42.5, d2 50.0, h1 61.8, h2 67.2, h3 72.4, h4 79.0, i 85.3\n"
 "// phases of the world: 0-1.9 the LORD's word over the Nile (shaft of light) | 1.9-29 Pharaoh's court: the brothers, the staff, the magicians, the swallowing, the hard heart | 29-52.6 the bank of the Nile in the morning: the LORD says, the strike, the blood | 52.6-55.4 the magicians and Pharaoh going into his house | 55.4-60.6 the Egyptians dig, seven notches at dusk\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'pharaoh', 'know', 'ages', 'staff', 'magi', 'swallow', 'hard', 'nolisten', 'bank', 'lord', 'letgo', 'know2', 'strike', 'blood', 'magicians', 'house', 'dig', 'seven']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep57 + PLACE57)
STORY = [
 (['THE LORD', 'SPEAKS'], 0.7, 1.75, 'EXODUS 7:1', 96), (['PHARAOH WILL', 'NOT LISTEN'], 1.95, 3.6, 'EXODUS 7:4', 100), (['EGYPT WILL KNOW', 'I AM THE LORD'], 3.9, 5.9, 'EXODUS 7:5', 92),
 (['MOSES, 80', 'AARON, 83'], 6.9, 10.2, 'EXODUS 7:7', 112), (['AARON THREW', 'DOWN HIS STAFF'], 11.15, 12.75, 'EXODUS 7:10', 104), (['IT BECAME', 'A SNAKE'], 12.95, 14.5, 'EXODUS 7:10', 124),
 (['WISE MEN', 'AND MAGICIANS'], 15.6, 17.9, 'EXODUS 7:11', 100), (['STAFFS BECAME', 'SNAKES'], 18.0, 19.8, 'EXODUS 7:12', 108), (["AARON'S STAFF", 'SWALLOWED THEIRS'], 20.3, 22.4, 'EXODUS 7:12', 92),
 (["PHARAOH'S HEART", 'WAS HARD'], 23.4, 25.2, 'EXODUS 7:13', 96), (['HE WOULD NOT', 'LISTEN'], 25.6, 27.8, 'EXODUS 7:13', 112),
 (['THE BANK', 'OF THE NILE'], 29.3, 31.7, 'EXODUS 7:15', 112), (['THE LORD', 'SAYS'], 32.0, 33.0, 'EXODUS 7:16', 120), (['LET MY', 'PEOPLE GO'], 33.25, 35.0, 'EXODUS 7:16', 124),
 (['YOU WILL KNOW', 'I AM THE LORD'], 35.9, 38.0, 'EXODUS 7:17', 100), (['I WILL STRIKE', 'THE NILE'], 38.25, 39.7, 'EXODUS 7:17', 108), (['IT WILL TURN', 'TO BLOOD'], 39.8, 41.6, 'EXODUS 7:17', 112),
 (['AARON STRUCK', 'THE NILE'], 42.6, 44.2, 'EXODUS 7:20', 112), (['THE WATER', 'TURNED TO BLOOD'], 44.4, 46.6, 'EXODUS 7:20', 96), (['THE FISH DIED'], 46.85, 48.0, 'EXODUS 7:21', 112), (['THE RIVER', 'STANK'], 48.1, 49.6, 'EXODUS 7:21', 120),
 (['THE MAGICIANS', 'DID THE SAME'], 50.1, 52.5, 'EXODUS 7:22', 100), (['PHARAOH WENT', 'INTO HIS HOUSE'], 52.8, 55.1, 'EXODUS 7:23', 100), (['THE EGYPTIANS', 'DUG FOR WATER'], 55.55, 57.5, 'EXODUS 7:24', 100), (['SEVEN DAYS', 'PASSED'], 57.7, 60.2, 'EXODUS 7:25', 124)]
REFL = [(['A STAFF', 'SWALLOWED STAFFS'], 61.9, 63.6, 92), (['A RIVER TURNED', 'TO BLOOD'], 63.7, 65.7, 96),
 (['HE TURNED', 'AWAY'], 67.3, 69.0, 124), (['UNMOVED'], 69.1, 70.4, 128),
 (['A CLOSED HEART'], 72.5, 74.0, 100), (['CAN SEE A SIGN', 'AND LOOK AWAY'], 74.0, 75.6, 96), (['WE DO IT TOO'], 75.7, 77.6, 112),
 (['SOFTEN', 'ONE THING'], 79.1, 80.7, 124), (['YOU KNOW', 'TO CHANGE'], 80.8, 82.0, 116)]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 57', .6, 4.6, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 7:10–23', 61.9, 72.6, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main57.js', 'w').write(out)
print('main57.js', len(out), 'shots', NS)
