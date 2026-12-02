#!/usr/bin/env python3
# Builds g11/src/main58.js from main57.js (shared page machinery copied) plus the Ep58 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main57.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 57 - Exodus 7.', 'Episode 58 - Exodus 8.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s57.js'" % m, "'./%s58.js'" % m)
exec(open('/home/claude/g11/tools_ep58/cams58.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.67, b1 14.8, b2 22.4, c1 27.8, c2 35.7, d1 43.0, d2 51.7, h1 61.8, h2 68.2, h3 73.6, h4 78.6, i 85.3\n"
 "// phases of the world: 0-2.9 the LORD's word over the Nile (shaft of light, a lone frog) | 2.9-9.3 Pharaoh's court: the warning | 9.3-14.8 the bank of the Nile: Aaron stretches out his hand, the frogs, the magicians | 14.8-22.3 the court: the prayer, 'when', 'tomorrow' | 22.3-27.7 the dead frogs, the stench, the hard heart | 27.7-35.6 the dust, the gnats, the finger of God | 35.6-43 Pharaoh will not listen, the flies, Goshen | 43-56.1 the court: sacrifice here, three days, the promise | 56.1-60.6 the flies leave, the heart is hard again\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['hook', 'warn', 'refuse', 'stretch', 'cover', 'magi', 'ask', 'when', 'tomorrow', 'stink', 'hard', 'dust', 'finger', 'nolisten', 'flies', 'goshen', 'sacrifice', 'agreed', 'promise', 'left']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep58 + PLACE58); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently here
REF = 'EXODUS 8'
STORY = [
 (['THE LORD', 'WARNS PHARAOH'], 0.7, 2.7, REF, 100), (['LET MY', 'PEOPLE GO'], 3.1, 4.7, REF, 124), (['FROGS WILL', 'FILL YOUR BED'], 4.9, 7.0, REF, 100),
 (['PHARAOH', 'REFUSED'], 7.8, 9.1, REF, 112), (['AARON STRETCHED', 'OUT HIS HAND'], 9.35, 11.0, REF, 96), (['FROGS COVERED', 'EGYPT'], 11.1, 12.6, REF, 104), (['THE MAGICIANS', 'DID THE SAME'], 12.8, 14.4, REF, 100),
 (['PHARAOH ASKS', 'FOR PRAYER'], 14.9, 17.0, REF, 100), (['I WILL FREE', 'YOUR PEOPLE'], 17.1, 18.7, REF, 100), (['MOSES:', 'WHEN?'], 19.0, 20.5, REF, 124), (['TOMORROW'], 20.8, 22.0, REF, 128),
 (['THE FROGS', 'DIED'], 22.5, 23.8, REF, 112), (['EGYPT', 'STANK'], 23.9, 24.8, REF, 124), (['PHARAOH SAW', 'RELIEF'], 25.0, 26.2, REF, 104), (['HE HARDENED', 'HIS HEART'], 26.3, 27.8, REF, 104),
 (['AARON STRUCK', 'THE DUST'], 27.9, 29.2, REF, 104), (['IT BECAME', 'GNATS'], 29.3, 30.3, REF, 116), (['THE MAGICIANS', 'COULD NOT'], 30.5, 32.4, REF, 100), (['THE FINGER', 'OF GOD'], 33.6, 35.4, REF, 112),
 (['PHARAOH WOULD', 'NOT LISTEN'], 35.8, 37.3, REF, 100), (['FLIES SWARMED', 'HIS HOUSE'], 37.5, 39.6, REF, 100), (['BUT NOT', 'GOSHEN'], 39.9, 41.3, REF, 124), (['WHERE ISRAEL', 'LIVED'], 41.4, 42.9, REF, 104),
 (['SACRIFICE', 'HERE'], 43.4, 44.9, REF, 112), (['THREE DAYS', 'INTO THE', 'WILDERNESS'], 46.2, 48.1, REF, 96), (['PHARAOH', 'AGREED'], 48.4, 49.6, REF, 112), (['NOT TOO FAR'], 49.7, 51.0, REF, 120),
 (['MOSES WILL', 'PRAY'], 51.9, 53.5, REF, 112), (['DO NOT DECEIVE', 'US AGAIN'], 54.2, 55.9, REF, 96), (['THE FLIES', 'LEFT'], 56.2, 57.4, REF, 116), (['HARDENED', 'AGAIN'], 57.7, 59.7, REF, 124)]
REFL = [(['HE PROMISED', 'TO FREE THEM'], 61.9, 64.7, 96), (['THEN TOOK', 'IT BACK'], 65.2, 67.0, 112),
 (['EASY TO PROMISE', 'WHILE IT HURTS'], 68.3, 71.0, 92),
 (['A PROMISE', 'IN A HARD WEEK'], 73.7, 76.2, 96),
 (['KEEP IT', 'TODAY'], 78.7, 80.0, 124), (['THE PRESSURE', 'IS OFF'], 80.1, 82.0, 112)]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 58', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 8', 61.9, 72.6, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.6, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main58.js', 'w').write(out)
print('main58.js', len(out), 'shots', NS)
