#!/usr/bin/env python3
# Builds g11/src/main64.js from main63.js (shared page machinery copied) plus the Ep64 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main63.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 63 - Exodus 13.', 'Episode 64 - Exodus 14.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s63.js'" % m, "'./%s64.js'" % m)
exec(open('/home/claude/g11/tools_ep64/cams64.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: %s })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.4, a2 6.25, b1 14.25, b2 20.4, c1 27.3, c2 33.1, d1 41.65, d2 49.4, h1 61.8, h2 66.6, h3 72.4, h4 78.2, i 85.3\n"
 "// phases of the world: 0-6.2 the LORD speaks to Moses, the camp by the sea | 6.2-14 Pharaoh changes his mind, the chariots | 14-20.2 the people cry out, the graves | 20.2-27.2 do not be afraid, stand firm, keep still | 27.2-33.6 go forward, the hand over the sea | 33.6-41.6 the east wind, the road through the sea | 41.6-49.4 the Egyptians follow, the panic | 49.4-60.6 daybreak, the sea returns, Israel believes\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [20, .45], [20.6, .5], [27, .5], [27.6, .6], [49, .6], [50, .5], [52, .45], [60, .45]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [20, .5], [20.6, .56], [27, .56], [27.6, .62], [49.4, .62], [50.4, .5], [60, .5]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['lord', 'camp', 'pha', 'cha', 'cry', 'graves', 'fear', 'still', 'go', 'hand', 'wind', 'road', 'walls', 'follow', 'panic', 'fights', 'dawn', 'return', 'believe', 'end']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep64 + PLACE64); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently
REF = 'EXODUS 14'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['CAMP BY', 'THE SEA'], 1.7, 3.4), (['PHARAOH THINKS', 'ISRAEL IS LOST'], 3.6, 5.8),
 (['CHANGED', 'HIS MIND'], 6.4, 8.0), (['A HARDENED', 'HEART'], 8.2, 9.9), (['SIX HUNDRED', 'CHARIOTS'], 10.8, 13.2),
 (['THE PEOPLE', 'CRIED OUT'], 14.4, 16.0), (['NO GRAVES', 'IN EGYPT?'], 16.2, 18.0), (['WHY BRING US', 'HERE TO DIE?'], 18.3, 19.9),
 (['DO NOT', 'BE AFRAID'], 21.4, 22.5), (['STAND FIRM'], 22.55, 23.6), (['THE LORD WILL', 'FIGHT FOR YOU'], 23.7, 25.1), (['KEEP STILL'], 25.2, 26.6),
 (['GO FORWARD'], 28.5, 30.2), (['STRETCH OUT', 'YOUR HAND'], 30.5, 32.4),
 (['THE SEA', 'DRIVEN BACK'], 33.4, 36.0), (['DRY GROUND'], 36.7, 38.5), (['WALLS OF WATER'], 39.0, 40.8),
 (['THE EGYPTIANS', 'FOLLOW'], 41.8, 43.1), (['INTO', 'PANIC'], 44.4, 45.8), (['THE LORD', 'FIGHTS FOR ISRAEL'], 46.95, 48.5),
 (['AT DAYBREAK'], 49.7, 51.6), (['THE SEA', 'RETURNED'], 52.3, 54.0), (['NOT ONE', 'SURVIVED'], 54.2, 56.0),
 (['ISRAEL', 'BELIEVED'], 56.6, 58.2), (['IN THE LORD', 'AND IN MOSES'], 58.3, 59.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['THE SEA AHEAD', 'THE ARMY BEHIND'], 62.0, 63.9), (['FEAR EVERYWHERE'], 64.2, 65.2), (['DO NOT FEAR', 'STAND FIRM'], 67.4, 69.2), (['THE LORD SAID', 'GO FORWARD'], 69.4, 70.9),
 (['FEAR CORNERS', 'YOU'], 72.7, 73.9), (['BRING IT TO GOD'], 74.0, 75.0), (['THEN TAKE', 'THE STEP'], 75.2, 76.6),
 (['THE SEA THAT', 'BLOCKED ISRAEL'], 78.4, 79.9), (['BECAME THEIR', 'ROAD'], 79.9, 81.0)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 64', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 14', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main64.js', 'w').write(out)
print('main64.js', len(out), 'shots', NS)
