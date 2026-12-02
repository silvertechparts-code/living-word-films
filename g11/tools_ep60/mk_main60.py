#!/usr/bin/env python3
# Builds g11/src/main60.js from main59.js (shared page machinery copied) plus the Ep60 shots, titles and Scripture lines.
import json, os
SRC = '/home/claude/g11/src/'
t = open(SRC + 'main59.js').read()
def cut(a, b=None):
    i = t.index(a); j = t.index(b, i) if b else len(t); return i, j
def rep(s, a, b):
    assert s.count(a) == 1, a[:60]; return s.replace(a, b)
i, _ = cut('// windows follow the narration beats')
head = t[:i]
head = rep(head, 'Episode 59 - Exodus 9.', 'Episode 60 - Exodus 10.')
for m in ('world', 'reflect', 'end', 'subs'):
    head = rep(head, "'./%s59.js'" % m, "'./%s60.js'" % m)
exec(open('/home/claude/g11/tools_ep60/cams60.py').read())
NS = len(CAMS)
def kline(n):
    ks = ["K(%s, %s, P3(%s, %s, %s), %s, %s, %s, { dy: 60 })" % k for k in CAMS[n]]
    return "const %s = [%s];" % (n, ', '.join(ks))
SHOTS_BLOCK = ("// windows follow the narration beats (PLACE in the mix and subtitle scripts): a1 0.5, a2 7.5, b1 12.7, b2 21.0, c1 27.9, c2 36.8, d1 44.9, d2 52.8, h1 61.8, h2 67.8, h3 73.6, h4 78.4, i 85.3\n"
 "// phases of the world: 0-6.4 Moses and Aaron warn Pharaoh | 6.4-12.7 the servants speak, Egypt is ruined | 12.7-21.0 who is to go, the young and the old, the flocks, only the men | 21.0-24.7 the east wind, the night, the morning | 24.7-27.9 the land is eaten bare | 27.9-36.8 Pharaoh confesses, the west wind, he will not let them go | 36.8-44.9 the darkness, the light in Goshen | 44.9-52.8 Pharaoh's offer, not a hoof | 52.8-60.6 the heart hardened, never see my face again, as you say\n"
 + '\n'.join(kline('S%d' % n) for n in range(1, NS + 1)) + "\nconst LBL = [[0, .45], [30, .5], [60, .55]], LSC = [[0, .05], [60, .03]], LVG = [[0, .5], [36.4, .5], [38.4, .68], [44.4, .68], [46.0, .55], [60, .58]];\n")
i, j = cut('const landShot = (id, S, extra = {}) =>', 'const SHOTS = [')
LANDSHOT = t[i:j]
IDS = ['warn', 'tomorrow', 'servants', 'ruined', 'asks', 'allofus', 'young', 'onlymen', 'wind', 'morning', 'eaten', 'sinned', 'westwind', 'refuse', 'dark', 'groping', 'goshen', 'go', 'moses', 'hoof', 'hard', 'never', 'asyousay']
assert len(IDS) == NS, (len(IDS), NS)
SHOTS_LIST = "const SHOTS = [\n  " + ', '.join("landShot('%s', S%d, { xin: 0 })" % (n, k + 1) for k, n in enumerate(IDS)) + ",\n"
i, j = cut("  { id: 'reflect', t0: RT.t0", '// ---------- render one shot into a 2D context')
REST1 = t[i:j]
i, j = cut('// ---------- render one shot into a 2D context', '// ---------- titles (one block per beat)')
REST2 = t[i:j]
# (lines, from, to, Scripture reference, size); windows follow the measured clip phrases (pauses.py on out_ep60 + PLACE60); the reference is chapter-only because the NABRE and NRSV-CE number the verses differently here
REF = 'EXODUS 10'
def sz(l):
    m = max(len(x) for x in l)
    return 124 if m <= 7 else 112 if m <= 9 else 104 if m <= 11 else 100 if m <= 13 else 96 if m <= 15 else 88 if m <= 17 else 80
S_ = [(['MOSES AND AARON', 'WARNED PHARAOH'], 0.7, 2.3), (['LET MY', 'PEOPLE GO'], 3.0, 4.0), (['TOMORROW:', 'LOCUSTS'], 4.4, 5.6), (['THEY WILL COVER', 'THE LAND'], 5.7, 6.8),
 (['PHARAOH\'S', 'SERVANTS SPOKE'], 7.7, 8.8), (['LET THEM GO'], 8.9, 9.8), (['DO YOU NOT SEE', 'EGYPT IS RUINED?'], 10.1, 11.8),
 (['PHARAOH ASKED', 'WHO WOULD GO'], 12.9, 14.2), (['MOSES:', 'ALL OF US'], 14.7, 15.7), (['YOUNG AND OLD,', 'WITH OUR FLOCKS'], 15.9, 17.5), (['PHARAOH SAID', 'ONLY THE MEN'], 17.6, 19.9),
 (['AN EAST WIND', 'BLEW ALL NIGHT'], 21.2, 22.7), (['BY MORNING,', 'LOCUSTS'], 23.2, 24.6), (['THEY ATE EVERY', 'GREEN THING'], 24.9, 26.6),
 (['PHARAOH SAID:', 'I HAVE SINNED'], 28.0, 29.6), (['FORGIVE ME', 'THIS ONCE'], 29.8, 31.0), (['A WEST WIND', 'SWEPT THE LOCUSTS'], 31.3, 33.6), (['HE STILL WOULD', 'NOT LET THEM GO'], 34.0, 35.7),
 (['DENSE DARKNESS', 'COVERED EGYPT'], 36.9, 38.6), (['FOR', 'THREE DAYS'], 38.7, 39.8), (['NO ONE COULD', 'SEE ANOTHER'], 40.1, 41.4), (['BUT WHERE', 'ISRAEL LIVED'], 41.6, 42.9), (['THERE WAS', 'LIGHT'], 43.1, 44.7),
 (['PHARAOH', 'SAID: GO'], 45.0, 46.2), (['EVEN YOUR', 'CHILDREN'], 46.3, 47.4), (['BUT LEAVE', 'YOUR FLOCKS'], 47.5, 48.3), (['MOSES SAID:', 'NOT A HOOF'], 48.4, 49.9), (['WILL BE LEFT', 'BEHIND'], 50.0, 51.8),
 (['THE LORD HARDENED', 'PHARAOH\'S HEART'], 52.9, 54.6), (['NEVER SEE', 'MY FACE AGAIN'], 55.4, 57.4), (['MOSES ANSWERED:', 'AS YOU SAY'], 58.0, 59.8)]
STORY = [(l, a, b, REF, sz(l)) for l, a, b in S_]
R_ = [(['PHARAOH WOULD', 'LET SOME GO'], 61.9, 63.3), (['THE MEN,', 'NOT THE CHILDREN'], 63.7, 65.2), (['THE PEOPLE,', 'NOT THE FLOCKS'], 65.3, 66.7),
 (['MOSES', 'REFUSED'], 67.9, 69.1), (['ALL OF US GO,', 'HE SAID'], 69.4, 70.7), (['NOT A HOOF', 'STAYS BEHIND'], 71.1, 72.5),
 (['WE OFFER GOD', 'A CORNER OF LIFE'], 73.7, 75.4), (['AND KEEP', 'THE REST'], 75.6, 76.6),
 (['BRING ALL', 'OF IT'], 78.5, 79.2), (['FAMILY, WORK,', 'PLANS'], 79.4, 80.9)]
REFL = [(l, a, b, min(96, sz(l))) for l, a, b in R_]
def T(l, a, b, size):
    y, size = (270, 80) if len(l) == 3 else (330, size)  # a 3-line title starts higher so its last line clears the TODAY label (y 520)
    return "  { l: %s, a: %s, b: %s, y: %d, size: %d, glow: 1, maxW: 980 }," % (str(list(l)), a, b, y, size)
tl = [T(x[0], x[1], x[2], x[4]) for x in STORY] + [T(r[0], r[1], r[2], r[3]) for r in REFL]
refs = ', '.join("['%s', %s, %s]" % (x[3], round(x[1] + .2, 2), x[2]) for x in STORY)
TITLES = ("// ---------- titles (one block per beat), all inside the 1080 x 1920 mobile-safe area\nconst TITLES = [\n" + '\n'.join(tl) + "\n];\n" + r"""function drawTitles(cx, t) {
  for (const T of TITLES) cineTitle(cx, t, T.l, T.a, T.b, { size: T.size, y: T.y, glow: T.glow, color: T.color, lh: T.lh, stag: T.stag, rule: T.rule, maxW: T.maxW });
  capLine(cx, t, 'THE LIVING WORD FILMS  ·  EPISODE 60', .6, 3.0, 252, { size: 28, track: 7 });
  [""" + refs + r"""].forEach(([tx, a, b]) => capLine(cx, t, tx, a, b, 540, { size: 32, track: 10 }));
  capLine(cx, t, 'EXODUS 10', 61.9, 72.9, 520, { size: 30, track: 12, color: P.cream });
  capLine(cx, t, 'TODAY', 73.8, 84.8, 520, { size: 30, track: 14, color: P.cream });
}
""")
i, j = cut('function seek(t) {')
TAIL = t[i:]
out = head + SHOTS_BLOCK + LANDSHOT + SHOTS_LIST + REST1 + REST2 + TITLES + TAIL
open(SRC + 'main60.js', 'w').write(out)
print('main60.js', len(out), 'shots', NS)
